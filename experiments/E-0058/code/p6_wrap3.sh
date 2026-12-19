#!/bin/bash
# E-0058 p6 Part 1 wrapper inside the image (rule 7 stamps). Waits (<= 25 min) for the copy check "CHECKSUMS EQUAL" in logs/p6-copyfix.log (a chain stage waits for its end marker), then runs the five starts.
RID=${1:-E-0058-p6-starts}; PRJ=/NAS/SJ/POSTECH/dl_imp/project; E=$PRJ/experiments/E-0058; s=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"
nvidia-smi -L; echo "host load at start: $(cat /proc/loadavg)"; nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv,noheader
timeout 1500 bash -c "until grep -q 'CHECKSUMS EQUAL' $E/logs/p6-copyfix.log; do sleep 10; done" || { echo "copy not verified"; rc=3; }
[ -z "$rc" ] && { bash $E/code/p6_job3.sh /SSD/dl_imp_vla/work/E-0058/p6; rc=$?; }
e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"$RID\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $E/jobs.jsonl; exit $rc
