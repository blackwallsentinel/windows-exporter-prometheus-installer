import os
import sys
import subprocess
import requests
import yaml
import ctypes

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def install_windows_exporter():
    latest_version_tag = requests.get("https://api.github.com/repos/prometheus-community/windows_exporter/releases/latest").json()["tag_name"]
    latest_version_number = latest_version_tag.lstrip('v')
    print(f"[*] Latest version: {latest_version_number}")

    msi_url = "https://github.com/prometheus-community/windows_exporter/releases/download/{latest_version_tag}/windows_exporter-{latest_version_number}-amd64.msi".format(
        latest_version_tag=latest_version_tag, 
        latest_version_number=latest_version_number)
    
    print(f"[*] Downloading {msi_url}")
    
    msi_path = "windows_exporter.msi"
    try:
        # Use stream=True to handle large files efficiently
        with requests.get(msi_url, stream=True) as r:
            r.raise_for_status()  # Check for HTTP errors
            
            with open(msi_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk: 
                        f.write(chunk)
                        
        print(f"Download complete! Saved as: {os.path.abspath(msi_path)}")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error occurred: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    
    try:
        install_windows_exporter()
    except Exception as e:
        print(f"[-] An error occurred: {e}")