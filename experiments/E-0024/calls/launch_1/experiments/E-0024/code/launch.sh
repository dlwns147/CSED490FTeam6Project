#!/bin/bash
# E-0024 full-panel resume on gs09 (GPUs 0-3; check nvidia-smi free first). Skips every rollout already valid
# (run_panel.py out_ok), so it runs only the missing pairs of the registered 30 cells x 2 arms x 3 draws = 180.
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
E=experiments/E-0024
bash $E/code/sync_gs09.sh
ssh gs02-gs09 'nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | head -4'
REV=$(cd $E && find code -type f ! -path '*/__pycache__/*' | sort | xargs sha256sum | sha256sum | cut -c1-12)
RID=E-0024-panel-gs09
echo "{\"run_id\": \"$RID\", \"exp\": \"E-0024\", \"event\": \"launch\", \"launched\": \"$(date +%Y-%m-%dT%H:%M:%S)\", \"where\": \"ssh:gs09\", \"host\": \"gs09\", \"gpus\": 4, \"gpu_ids\": \"0,1,2,3\", \"gpu_type\": \"RTX3090\", \"log\": \"$E/results/logs/$RID.log\", \"cmd\": \"python3 $E/code/run_panel.py --gpus 0,1,2,3\", \"code_rev\": \"$REV\", \"status\": \"running\"}" >> $E/jobs.jsonl
ssh gs02-gs09 "docker exec dlimp bash -c 'cd /NAS/SJ/POSTECH/dl_imp/project; mkdir -p $E/results/logs; nohup bash -c \"s=\\\$(date +%s); echo START \\\$s \\\$(hostname) GPUS=0,1,2,3; python3 $E/code/run_panel.py --gpus 0,1,2,3; rc=\\\$?; e=\\\$(date +%s); echo EXIT \\\$rc \\\$e; echo {\\\\\\\"run_id\\\\\\\": \\\\\\\"$RID\\\\\\\", \\\\\\\"status\\\\\\\": \\\\\\\"\\\$([ \\\$rc = 0 ] && echo done || echo failed)\\\\\\\", \\\\\\\"rc\\\\\\\": \\\\\\\$rc, \\\\\\\"start\\\\\\\": \\\\\\\$s, \\\\\\\"end\\\\\\\": \\\\\\\$e} >> $E/jobs.jsonl; touch $E/results/panel.done.\\\$rc; exit \\\$rc\" > $E/results/logs/$RID.log 2>&1 & echo \$! > $E/results/logs/$RID.pid'"
sleep 5
PID=$(ssh gs02-gs09 "docker exec dlimp cat /NAS/SJ/POSTECH/dl_imp/project/$E/results/logs/$RID.pid")
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"host\": \"gs09\", \"pid\": $PID}" >> $E/jobs.jsonl
ssh gs02-gs09 "docker exec dlimp tail -3 /NAS/SJ/POSTECH/dl_imp/project/$E/results/logs/$RID.log"
