def get_windows_installer_port():
    while True:
        port_input = input("Enter the port for Windows Exporter to listen on (default 9182): ").strip()
        
        if port_input == "":
            return 9182
        
        try:
            port = int(port_input)
            
            if 1 <= port <= 65535:
                return port
            else:
                print(f"Error: {port} is out of range. Please enter a port between 1 and 65535.")
                
        except ValueError:
            print(f"Invalid input: '{port_input}' is not a valid integer. Please try again.")

import tkinter as tk
from tkinter import filedialog
import os

def get_prometheus_config_file_path():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    initial_dir = r"C:\Program Files" if os.name == 'nt' else os.getcwd()

    file_path = filedialog.askopenfilename(
        title="Select prometheus.yml",
        initialdir=initial_dir,
        filetypes=[("YAML files", "*.yml *.yaml"), ("All files", "*.*")]
    )

    root.destroy()
    return file_path