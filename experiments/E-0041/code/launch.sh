#!/bin/bash
# Launch the registered 200 cells (20 jobs = 10 tasks x init 20-29 / 34-43; arms a, then b and c from the same snapshot) as ONE detached pool on gs09 GPUs 4-7
# (4 lanes, one per GPU; pi0.5 servers E-0041-servers must be up: bash code/servers.sh start inside dlimp). Run from the project root on the login node.
# At its end the job stops the pi0.5 servers and writes /SSD/dl_imp_vla/work/E-0041/out/full.done; gs09 cannot write this jobs.jsonl: the end line is added by finalize.sh / the PI.
set -e
R=experiments/E-0041; H=$(git rev-parse --short HEAD); D=/SSD/dl_imp_vla/work/E-0041
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'for p in \$(cat $D/out/servers.pids); do kill -0 \$p || exit 3; done; ls $D/out/*.json 2>/dev/null | head -1'" && echo "servers alive"
tar c -C $R code | ssh -o ControlPath=none gs02-gs09 "docker exec -i dlimp tar x -C $D"
echo "{\"run_id\": \"E-0041-full\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"4,5,6,7\", \"gpu_type\": \"gs09\", \"log\": \"$D/out/*.log, $D/out/full.log\", \"cmd\": \"bash code/pool.sh jobs_full.txt\", \"code_rev\": \"$H\", \"status\": \"running\", \"host\": \"gs09\"}" >> $R/jobs.jsonl
PID=$(ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'cd $D; nohup bash -c \"s=\\\$(date +%s); echo START \\\$s; bash code/pool.sh jobs_full.txt; rc=\\\$?; bash code/servers.sh stop; e=\\\$(date +%s); echo EXIT \\\$rc \\\$e; echo \\\"\\\$rc \\\$s \\\$e\\\" > out/full.done\" > out/full.log 2>&1 < /dev/null & echo \$!'")
echo "{\"run_id\": \"E-0041-full\", \"event\": \"submitted\", \"pid\": $PID, \"host\": \"gs09\"}" >> $R/jobs.jsonl; echo "launched pid $PID"
