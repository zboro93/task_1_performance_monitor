## perfromance_monitor
task1 - simple CPU, memory, disk performance monitoring script for Linux
---

**About**

My path to DevOps role.
As preparation and learning to be a DevOps Engineer, I began to perform practical tasks that will help and document my development.  
This task is a monitoring script that collects system performance data and saves it for analysis.

---

**Build with**
 - python
 - psutil - system monitoring
 - datetime - timestamp handling
 - json - export log
 - cron - scheduling job

---

**How it works**

Python script uses psutil module to get perfromance information about CPU, memory and disk usage on Linux machine.
Records the exact time of data collection.
Exports to json log file located in /var/log/monitoring.
Script is scheduled to run every 1 minute using Linux corn job.

---

**Usage**

1. Install dependecies
    - pip install psutil
2. Run manully
    - python3 main.py
3. Schedule wiht corn job
    - */1 * * * * /usr/bin/python3 /path/to/main.py

---

**Logs**

The script generates log files with a timestamped filename inside:
/var/log/monitoring/

example filename:
 - metric-202509082239.log

 - new content
