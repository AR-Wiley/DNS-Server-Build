import os
import sys
import subprocess
import shutil
from datetime import datetime

admin_tools = ["bind", "bind-utils", "firewalld", "policycoreutils-python-utils"]
updates = ["dnf upgrade -y", "dnf clean all", "dnf autoremove -y"]

log_path = "/var/log/SysAdmin-Logs"
update_file = "updates.log"
update_path = os.path.join(log_path,update_file)
software_file = "software.log"
software_path = os.path.join(log_path,software_file)
file_paths = [software_path, update_path]

def check_root():
    if os.getuid() != 0:
        print("This script must be run as root", file=sys.stderr)
        sys.exit(1)

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def validateLogPath(path):
    if not os.path.exists(path):
        try:
            os.makedirs(path)
        except Exception as e:
            print(f"An error has occured in creating log path: {e}")

def validateLogFile(path_lst):
    for i in path_lst:
        if not os.path.isfile(i):
            try:
                with open(i, "w") as f:
                    pass
            except Exception as e:
                print(f"An error has occurred in creating log file: {e}")

def update(lst):
    for i in lst:
        command = ["bash", "-c", i]
        try:
            subprocess.run(command, check=True)
            current_time = timestamp()
            with open(update_path, "a") as f:
                f.write(f"{current_time} - Success: {i}\n")
            print(f"Success: {i}")
        except subprocess.CalledProcessError:
            current_time = timestamp()
            with open(software_path, "a") as f:
                f.write(f"{current_time} - Failed: dnf install -y {i}\n")
            print(f"Failed: {i} installation")

def main():

    check_root()
    validateLogPath(log_path)
    validateLogFile(file_paths)
    update(updates)

    for i in admin_tools:
        command = ["dnf", "install", "-y", i]
        if shutil.which(i) is not None:
            print(f"{i} is already installed.")
            continue
        try:
            subprocess.run(command, check=True)
            current_time = timestamp()
            with open(software_path, "a") as f:
                f.write(f"{current_time} - Success: dnf install -y {i}\n")
            print(f"Success: {i} installed")
        except subprocess.CalledProcessError:
            current_time = timestamp()
            with open(software_path, "a") as f:
                f.write(f"{current_time} - Failed: dnf install -y {i}\n")
            print(f"Failed: {i} installation")


if __name__ == "__main__":
    main()

