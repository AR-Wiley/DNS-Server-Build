import os
import sys
import subprocess
import shutil
from pathlib import Path
from datetime import datetime

log_path = Path("/var/log/SysAdmin-Logs")
files = [log_path / "updates.log", log_path / "software.log"]

updates = ["dnf update -y","dnf upgrade -y","dnf dist-upgrade -y","dnf clean all","dnf autoremove -y"]
network_tools = ["nmap", "mtr", "tcpdump", "bind-utils", "traceroute", "iproute"]
sys_admin_tools = ["rsync", "git", "vim-enhanced", "tmux", "bash-completion", "lsof"]
monitoring_tools = ["htop", "sysstat", "iotop", "nc", "wget"]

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

def validateLogFiles(files):
    for file in files:
        try:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.touch(exist_ok=True)
        except Exception as e:
            print(f"An error has occurred in creating {file}: {e}")
            sys.exit(1)

def update(lst):
    for update in lst:
        log = log_path / "updates.log"
        command = ["bash", "-c", update]
        try:
            subprocess.run(command, check=True)
            current_time = timestamp()
            with open(log, "a") as f:
                f.write(f"{current_time} - Success: {update}\n")
            print(f"Success: {update}")
        except subprocess.CalledProcessError as e:
            current_time = timestamp()
            with open(log, "a") as f:
                f.write(f"{current_time} - Failed: {update}: {e}\n")
            print(f"Failed: {update}: {e}")
            sys.exit(1)

def install_tools(tools):
    for tool in tools:
        log = log_path / "software.log"
        command = ["dnf", "install", "-y", tool]
        if shutil.which(tool) is not None:
            print(f"{tool} is already installed.")
        try:
            subprocess.run(command, check=True)
            current_time = timestamp()
            with open(log, "a") as f:
                f.write(f"{current_time} - Success: dnf install -y {tool}\n")
            print(f"Success: {tool} installed")
        except subprocess.CalledProcessError as e:
            current_time = timestamp()
            with open(log, "a") as f:
                f.write(f"{current_time} - Failed: dnf install -y {tool}: {e}\n")
            print(f"Failed: {tool} installation: {e}")

def main():
    check_root()
    validateLogPath(log_path)
    validateLogFiles(files)
    update(updates)
    install_tools(network_tools)
    install_tools(sys_admin_tools)
    install_tools(monitoring_tools)


if __name__ == "__main__":
    main()
