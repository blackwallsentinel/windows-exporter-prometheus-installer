import os
import sys
import subprocess
import requests
import yaml
import ctypes
from utilitarians import get_windows_installer_port
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def download_windows_exporter():
    latest_version_tag = requests.get("https://api.github.com/repos/prometheus-community/windows_exporter/releases/latest").json()["tag_name"]
    latest_version_number = latest_version_tag.lstrip('v')
    print(f"[*] Latest version: {latest_version_number}")

    msi_url = "https://github.com/prometheus-community/windows_exporter/releases/download/{latest_version_tag}/windows_exporter-{latest_version_number}-amd64.msi".format(
        latest_version_tag=latest_version_tag, 
        latest_version_number=latest_version_number)
    
    print(f"[*] Downloading {msi_url}")
    
    msi_path = "windows_exporter.msi"


    try:
        with requests.get(msi_url, stream=True) as r:
            r.raise_for_status()
            
            with open(msi_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk: 
                        f.write(chunk)
                        
        print(f"Download complete! Saved as: {os.path.abspath(msi_path)}")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error occurred: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")

def install_windows_exporter(port = 9182):
    msi_path = "windows_exporter.msi"
    cmd = [
        "msiexec.exe", 
        "/i",          # Install flag
        msi_path, 
        "/qn", 
        "/norestart",
        f"LISTEN_PORT={port}" # Custom port property
    ]
    
    print(f"Starting installation: {msi_path}")
    
    try:
        # We use subprocess.run to capture the return code without immediately raising an error
        result = subprocess.run(cmd, check=False, shell=False)
        
        # MSI Exit Codes:
        # 0    -> Success
        # 1641 -> Success (Hard reboot initiated)
        # 3010 -> Success (Soft reboot required)
        if result.returncode in [0, 1641, 3010]:
            if result.returncode == 3010:
                print("Installation successful, but a restart is required.")
            else:
                print("Installation completed successfully.")
        else:
            print(f"Installation failed with exit code: {result.returncode}")
            sys.exit(result.returncode)

    except FileNotFoundError:
        print("Error: msiexec.exe or the MSI file was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if not is_admin():
        print("[-] Run this script as an administrator.")
        sys.exit(1)
    try:
        download_windows_exporter()
        port = get_windows_installer_port()
        install_windows_exporter(port = port)



    except Exception as e:
        print(f"[-] An error occurred: {e}")