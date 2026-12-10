import psutil
import time
import csv
from datetime import datetime
import platform
import socket

print("NETWORK MONITORING SYSTEM")
print("-------------------------")

print("Computer:", socket.gethostname())
print("Operating System:", platform.system())

with open("monitoring_log.csv", "a", newline="") as file:

    writer = csv.writer(file)

    if file.tell() == 0:
        writer.writerow([
            "Time", "CPU Usage",
            "RAM Usage", "Disk Usage",
            "Upload MB/s", "Download MB/s"
        ])

    old_net = psutil.net_io_counters()

    try:
        while True:

            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            disk = psutil.disk_usage("C:\\").percent

            new_net = psutil.net_io_counters()

            upload = (new_net.bytes_sent - old_net.bytes_sent) / 1024 / 1024
            download = (new_net.bytes_recv - old_net.bytes_recv) / 1024 / 1024

            old_net = new_net

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print("\nTime:", current_time)
            print("CPU Usage:", cpu, "%")
            print("RAM Usage:", ram, "%")
            print("Disk Usage:", disk, "%")
            print("Upload:", round(upload, 3), "MB")
            print("Download:", round(download, 3), "MB")

            writer.writerow([
                current_time, cpu, ram, disk,
                round(upload, 3), round(download, 3)
            ])

            file.flush()

    except KeyboardInterrupt:
        print("\nMonitoring stopped!")