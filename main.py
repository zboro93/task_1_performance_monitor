import psutil
import datetime as dt
import json

check_time = dt.datetime.now().strftime("%Y%m%d%H%M")
mertics = {}
disk_partitions_output = []

log_name = f"metric-{check_time}.log"
log_path = f"/var/log/monitoring/{log_name}"

cpu_percent = psutil.cpu_percent(interval=1)
cpu_count = psutil.cpu_count()
cpu_freq = psutil.cpu_freq()
memory_virtual = psutil.virtual_memory()
disk_partitions = psutil.disk_partitions()

for partition in psutil.disk_partitions():
    disk_partitions_output.append(f"'{partition.mountpoint}' used: {psutil.disk_usage(partition.mountpoint).percent}%")


metrics = {
    "datetime": check_time,
    "CPU count": cpu_count,
    "CPU percent": cpu_percent,
    "CPU frequency": cpu_freq.current,
    "Memory": memory_virtual.percent,
    "Disk Partitions": disk_partitions_output,
}


with open(f"{log_path}", "w") as log:
    json.dump(metrics, log, indent=4)