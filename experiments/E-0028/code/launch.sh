#!/bin/bash
# E-0028 launch (run from the project root on the login node): one detached job on gs09 (GPUs 6 + 7, assigned by the PI).
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
E=experiments/E-0028; RID=E-0028-full
ssh gs02-gs09 'nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | sed -n 7,8p'
(cd $E && tar cf - --exclude=__pycache__ code) | ssh gs02-gs09 'docker exec -i dlimp tar xf - -C /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0028'
REV=$(cd $E && find code -type f ! -path '*/__pycache__/*' | sort | xargs sha256sum | sha256sum | cut -c1-12)
echo "{\"run_id\": \"$RID\", \"exp\": \"E-0028\", \"event\": \"launch\", \"launched\": \"$(date +%Y-%m-%dT%H:%M:%S)\", \"where\": \"ssh:gs09\", \"host\": \"gs09\", \"gpus\": 2, \"gpu_ids\": \"6,7\", \"gpu_type\": \"RTX3090\", \"log\": \"$E/results/logs/$RID.log\", \"cmd\": \"bash $E/code/full.sh\", \"code_rev\": \"$REV\", \"status\": \"running\"}" >> $E/jobs.jsonl
ssh gs02-gs09 "docker exec -i dlimp bash -l" <<EOF
cd /NAS/SJ/POSTECH/dl_imp/project; mkdir -p $E/results/logs
nohup bash -c 's=\$(date +%s); echo START \$s \$(hostname) GPUS=6,7; bash $E/code/full.sh; rc=\$?; e=\$(date +%s); echo EXIT \$rc \$e; echo "{\"run_id\": \"$RID\", \"status\": \"\$([ \$rc = 0 ] && echo done || echo failed)\", \"rc\": \$rc, \"start\": \$s, \"end\": \$e}" >> $E/jobs.jsonl' > $E/results/logs/$RID.log 2>&1 < /dev/null &
echo \$! > $E/results/logs/$RID.pid
EOF
sleep 3
PID=$(ssh gs02-gs09 "docker exec dlimp cat /NAS/SJ/POSTECH/dl_imp/project/$E/results/logs/$RID.pid")
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"host\": \"gs09\", \"pid\": $PID}" >> $E/jobs.jsonl
ssh gs02-gs09 "docker exec dlimp tail -2 /NAS/SJ/POSTECH/dl_imp/project/$E/results/logs/$RID.log"
