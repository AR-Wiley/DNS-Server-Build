import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

updates = ["dnf update -y","dnf upgrade -y","dnf dist-upgrade -y","dnf clean all","dnf autoremove -y"]

log_path = Path("/var/log/SysAdmin-Logs")
update_log = log_path / "updates.log"

def check_root():
    if os.getuid() != 0:
        print("This script must be run as root", file=sys.stderr)
        sys.exit(1)

def timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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

def write_success(x):
    current_time = timestamp()
    with open(update_log, "a") as f:
        f.write(f"{current_time} - Success: {x}\n")
    print(f"Success: {x}")

def write_failure(x):
    current_time = timestamp()
    with open(update_log, "a") as f:
        f.write(f"{current_time} - Failed: {x}\n")
    print(f"Failed: {x}")

def main():
    check_root()
    validateLogPath(log_path)
    validateLogFile(update_log)
    
    for i in updates:
        command = ["bash", "-c", i]
        try:
            subprocess.run(command, check=True)
            write_success(i)
        except subprocess.CalledProcessError:
            write_failure(i)

if __name__ == "__main__":
    main()



