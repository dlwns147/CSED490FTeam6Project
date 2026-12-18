#!/bin/bash
# Probe p1: GPUs 4-7, 5 clients each, CPU threads 32-63. Detached; the same command resumes. End: work/E-0042/p1/run.end
D=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0042; P=$D/probes_code/p1; W=/SSD/dl_imp_vla/work/E-0042/p1; mkdir -p $W/out
python3 $P/jobs_p1.py $W/p1.jobs $W/out || exit 1
A=$(( $(grep -c '"run_id": "E-0042-p1.*"where"' $D/jobs.jsonl) + 1 )); R=E-0042-p1; [ $A -gt 1 ] && R=E-0042-p1-r$A; rm -f $W/run.end
echo "{\"run_id\": \"$R\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"$W/run.log\", \"cmd\": \"probes_code/p1/launch_p1.sh\", \"status\": \"running\", \"start\": $(date +%s)}" >> $D/jobs.jsonl
setsid nohup bash -c "taskset -c 32-63 python3 $P/pool.py $W/p1.jobs 4,5,6,7 5; rc=\$?; echo \"{\\\"run_id\\\": \\\"$R\\\", \\\"event\\\": \\\"end\\\", \\\"rc\\\": \$rc, \\\"end\\\": \$(date +%s), \\\"status\\\": \\\"EXIT \$rc\\\"}\" >> $D/jobs.jsonl; echo EXIT \$rc > $W/run.end" > $W/run.log 2>&1 < /dev/null &
echo launched $R
