import os
import sys
from pathlib import Path

var_log = Path("/var/log")
log_dir = Path("/var/log/SysAdmin-Logs")
log_files = [
    "users.log",
    "groups.log",
    "sudo.log",
    "authentication.log",
    "permissions.log",
    "software.log",
    "updates.log",
    "services.log",
    "network.log",
    "config.log",
    "security.log",
    "errors.log"
]

def check_root():
    if os.getuid() != 0:
        print("This script must be run as root", file=sys.stderr)
        sys.exit(1)

def validate_var_log(path):
    if not path.exists():
        print(f"{path} does not exist. Cannot proceed.")
        sys.exit(1)

def main():

    check_root()
    validate_var_log(var_log)

    try:
        log_dir.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"An error has occured in creating {log_dir}: {e}")
        sys.exit(1)

    for i in log_files:
        try:
            log_file = log_dir / i
            log_file.touch(exist_ok=True)
        except Exception as e:
            print(f"An error has occured in creating {i}: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
