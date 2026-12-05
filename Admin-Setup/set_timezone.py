import os
import sys
import subprocess
from datetime import datetime

localtime_file = "/etc/localtime"
log_path = "/var/log/SysAdmin-Logs"
log_file = "config.log"
log_file_path = os.path.join(log_path,log_file)
target_timezone = "America/Chicago"

def check_root():
    if os.getuid() != 0:
        print("This script must be run as root", file=sys.stderr)
        sys.exit(1)

def validate_localtime_file(path):
    if not os.path.exists(path):
        print(f"{path} does not exist. Unable to proceed", file=sys.stderr)
        sys.exit(1)

def get_current_timezone(path):
    if os.path.islink(path):
        return os.readlink(path).split("zoneinfo/")[-1]
    result = subprocess.run(
        ["timedatectl", "show", "-p", "Timezone", "--value"],
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip()

def validateLogPath(path):
    if not os.path.exists(path):
        try:
            os.makedirs(path)
        except Exception as e:
            print(f"An error has occured in creating log path: {e}")

def validateLogFile(path):
    if not os.path.isfile(path):
        try:
            with open(path, "w") as f:
                pass
        except Exception as e:
            print(f"An error has occured in creating log file: {e}")

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def main():
    check_root()
    validate_localtime_file(localtime_file)
    validateLogPath(log_path)
    validateLogFile(log_file_path)

    command = ["timedatectl", "set-timezone", target_timezone]
    current_timezone = get_current_timezone(localtime_file)

    if current_timezone != target_timezone:
        current_time = timestamp()
        try:
            subprocess.run(command, check=True, capture_output=True, text=True)
            with open(log_file_path, "a") as f:
                f.write(f"{current_time} - Timezone set to {target_timezone}\n")
            print(f"Timezone set to {target_timezone}")
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr.strip() or str(e)
            with open(log_file_path, "a") as f:
                f.write(f"{current_time} - Timezone failed to update to {target_timezone}: {error_msg}\n")
            print(f"Timezone failed to update to {target_timezone}: {error_msg}")
    else:
        print(f"Timezone is set to target time zone: {target_timezone}")


if __name__ == "__main__":
    main()
