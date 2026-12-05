import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

hostname_file = Path("/etc/hostname")
log_path = Path("/var/log/SysAdmin-Logs")
log_file = log_path / "config.log"
hostname = "FDSA-DNS01"

def check_root():
    if os.getuid() != 0:
        print("This script must be run as root", file=sys.stderr)
        sys.exit(1)

def validate_hostname_path(path):
    if not path.exists():
        print(f"{path} does not exist. Unable to proceed", file=sys.stderr)
        sys.exit(1)

def validateLogPath(path):
    try:
        path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"An error has occured in creating {path}: {e}")
        sys.exit(1)

def validateLogFile(file):
    try:
        file.parent.mkdir(parents=True, exist_ok=True)
        file.touch(exist_ok=True)
    except Exception as e:
        print(f"An error has occured in creating {file}: {e}")
        sys.exit(1)

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def success():
    command = ["reboot"]
    current_time = timestamp()
    with open(hostname_file, "w") as file:
        file.write(hostname)
    with open(log_file, "a") as f:
        f.write(f"{current_time} - Hostname set to {hostname}\n")
    print(f"Hostname set to {hostname}")
    print("Rebooting machine")
    subprocess.run(command, check=True)

def failure(e):
    current_time = timestamp()
    with open(log_file, "a") as f:
        f.write(f"{current_time} - Hostname failed to update to {hostname}\n")
        print(f"Hostname failed to update to {hostname}: {e}")
    print(f"Hostname failed to update to {hostname}: {e}")


def main():
    check_root()
    validate_hostname_path(hostname_file)
    validateLogPath(log_path)
    validateLogFile(log_file)

    try:
        success()
    except Exception as e:
        failure(e)

if __name__ == "__main__":
    main()


