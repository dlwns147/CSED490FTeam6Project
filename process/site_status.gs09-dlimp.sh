#!/bin/bash
# GPU probe for the PI inside the gs09 dlimp container (watch.py runs it every minute): our lanes are local GPUs 0-7.
# One line per lane or fault; format: templates/site_status.example.sh.
out=$(timeout 20 nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader,nounits 2>&1)
if ! grep -qE '^[0-9]+, ' <<< "$out"; then echo "stall gs09 GPUs not visible in dlimp (${out:0:80}); see process/sites.md"; exit 0; fi
sleep 3; out2=$(timeout 20 nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader,nounits 2>/dev/null)
printf '%s\n%s\n' "$out" "$out2" | awk -F', ' '/^[0-9]+, /{if ($2>u[$1]) u[$1]=$2; m[$1]=$3; n[$1]=1}
  END {for (g in n) if (u[g]>=5) print "busy gs09:" g; else if (m[g]<1000) print "idle gs09:" g " (no job)"; else print "idle gs09:" g " (memory held, 0% use: hung or between jobs?)"}' | sort
d=$(df --output=pcent /SSD/dl_imp_vla | tail -1 | tr -dc 0-9); [ "${d:-0}" -ge 96 ] && echo "stall /SSD ${d}% full"
exit 0
