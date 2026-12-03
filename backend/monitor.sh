#!/bin/bash
LOG="${HOME}/monitor.log"
{
 echo "===== $(date '+%Y-%m-%d %H:%M:%S') ====="
 echo "Hostname : $(hostname)"
 echo "Uptime   : $(uptime -p)"
 echo "CPU Load : $(cut -d' ' -f1-3 /proc/loadavg)"
 echo "Memory   : $(free -m | awk 'NR==2{printf "%s/%s MB (%.1f%%)", $3,$2,$3*100/$2}')"
 echo "Disk     : $(df -h / | awk 'NR==2{print $3"/"$2" ("$5")"}')"
 echo ""
} >> "$LOG"
