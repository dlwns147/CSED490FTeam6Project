#!/bin/bash
# E-0059 S2 call 1: read-only reachability check of the Pi from a Slurm node (inside the image; key dir bound read-only). usage: s2c1_pi_reach.sh OUTFILE
# Only reads on the Pi (uptime, process list, df, vcgencmd, governor); writes nothing there. Pi address/user/port/key are never printed: all output passes the filter RED.
O=$1; . ${PIENV:-/NAS/SJ/POSTECH/dl_imp/project/pi.env}
RED(){ sed -E "s#[A-Za-z0-9_.-]+@[0-9A-Za-z.:-]+#PI#g; s#${PI_HOST//./\\.}#PIHOST#g; s#${PI_KEY//./\\.}#KEY#g; s#${PI_USER}#PIUSER#g; s#/home/[^/ ]*#~#g"; }
{ echo "node $(hostname) $(date -Is) key_readable=$([ -r "$PI_KEY" ] && echo yes || echo no) key_dir_writable=$([ -w "$(dirname "$PI_KEY")" ] && echo yes || echo no)"
  ssh -o BatchMode=yes -o ConnectTimeout=20 -o LogLevel=ERROR -o UserKnownHostsFile=/dev/null -o StrictHostKeyChecking=accept-new -i "$PI_KEY" -p "$PI_PORT" "$PI_USER@$PI_HOST" 'echo UPTIME; uptime; echo PROCS_NOT_KERNEL; ps -eo pid,etime,pcpu,comm,args --sort=-pcpu | grep -v "\[" | head -40; echo HAILO_OR_PY; pgrep -fa "hailo|python|pi_policy|pi_turbovla|npu_server" | cut -c1-150; echo DF; df -h / | tail -1; echo THERM; vcgencmd measure_temp; vcgencmd get_throttled; echo GOV; cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor' < /dev/null 2>&1
  echo "SSH_RC $?"; } 2>&1 | RED > "$O"
