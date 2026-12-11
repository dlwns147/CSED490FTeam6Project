#!/bin/bash
# E-0027 full run: 150 new rollouts (30 cells x [pert draws 1,2 + nom draws 0,1,2]) on gs09 GPUs 6 and 7 (two detached jobs, 15 cells each).
# Draw 0 of the perturbed arm = g360 (read from results/ref/g360 by finalize). Run from the project root on the login node.
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
E=experiments/E-0027
bash $E/code/sync_gs09.sh
for k in 0 1; do
  gpu=$((6+k)); port=$((10750+k)); rid=E-0027-full-s$k
  log=$E/results/logs/$rid.log
  echo "{\"run_id\": \"$rid\", \"exp\": \"E-0027\", \"event\": \"launch\", \"launched\": \"$(date -Is)\", \"where\": \"ssh:gs02-gs09\", \"host\": \"gs09\", \"gpus\": 1, \"gpu_ids\": \"$gpu\", \"gpu_type\": \"RTX3090\", \"log\": \"$log\", \"cmd\": \"run_teacher.py --gpu $gpu --port $port --shard $k/2 --par 3\", \"code_rev\": \"$(cd $E && find code -type f | sort | xargs sha256sum | sha256sum | cut -c1-12)\", \"status\": \"running\"}" >> $E/jobs.jsonl
  ssh gs02-gs09 "docker exec dlimp bash -lc 'cd /NAS/SJ/POSTECH/dl_imp/project; mkdir -p $E/results/logs $E/results/rollouts $E/results/serve
nohup bash -c \"s=\\\$(date +%s); echo START \\\$s \\\$(hostname) GPUS=$gpu; python3 $E/code/run_teacher.py --gpu $gpu --port $port --shard $k/2 --par 3 --out \\\$PWD/$E/results/rollouts --logdir \\\$PWD/$E/results/serve/s$k; rc=\\\$?; echo EXIT \\\$rc \\\$(date +%s)\" > $log 2>&1 &
echo \\\$!'" | tail -1 > /dev/null
  sleep 5
  pid=$(ssh gs02-gs09 "docker exec dlimp bash -lc 'pgrep -f \"run_teacher.py --gpu $gpu \" | head -1'")
  echo "{\"run_id\": \"$rid\", \"event\": \"submitted\", \"pid\": ${pid:-null}, \"host\": \"gs09\"}" >> $E/jobs.jsonl
  echo "$rid pid=$pid"
done
