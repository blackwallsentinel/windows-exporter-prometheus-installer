### windows-exporter-prometheus-installer
1. Downloads Windows Exporter, [always latest version](https://github.com/prometheus-community/windows_exporter/releases/)
2. Asks user for port which service will listen to (if input is blank, defaults to 9182)
3. Installs the Windows Exporter
4. Asks user for path of prometheus config file `prometheus.yml`
5. Updates prometheus config file with new windows exporter target
   
