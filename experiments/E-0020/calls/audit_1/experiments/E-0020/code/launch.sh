#!/bin/bash
# E-0020 full run (launches exactly the registered capture: 2 layouts x 10 tasks x 5 resets, + the ExpertP gate). Run from anywhere; gs09 GPUs 4,5 only.
# 4 capture workers (2 per GPU: layout s0B on GPU 4, s1A on GPU 5; even / odd tasks) + 1 expert driver that waits for them (GPU 4).
set -e
P=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project; E=experiments/E-0020; cd $P
REV=$(git rev-parse --short HEAD)+uncommitted
[ -e $E/results/cap/done_E-0020-cap-s0B-even ] && { echo "already launched (done marker exists)"; exit 1; }
bash $E/code/sync_gs09.sh
ssh gs02-gs09 "nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | sed -n 5,6p" | tee /dev/stderr | awk -F', ' '{gsub(/ MiB/,"",$2); if ($2+0>500) bad=1} END{exit bad}' || { echo "GPU 4/5 on gs09 not idle"; exit 2; }
ssh gs02-gs09 "docker exec dlimp bash -lc 'cd /NAS/SJ/POSTECH/dl_imp/project/$E; rm -f results/cap/done_* ; mkdir -p results/cap results/logs'"
declare -A GPUOF=( [s0B]=4 [s1A]=5 )
start() { # rid gpu cmd
  rid=$1; gpu=$2; shift 2; log=$E/results/logs/$rid.log
  echo "{\"run_id\": \"$rid\", \"where\": \"gs09 dlimp\", \"gpus\": 1, \"gpu_ids\": [$gpu], \"gpu_type\": \"RTX3090\", \"log\": \"$log\", \"cmd\": \"$*\", \"code_rev\": \"$REV\", \"status\": \"running\", \"host\": \"gs09\"}" >> $E/jobs.jsonl
  ssh gs02-gs09 "docker exec -d dlimp bash -lc 'cd /NAS/SJ/POSTECH/dl_imp/project; echo \$\$ > $E/results/logs/$rid.pid; exec bash $* > $log 2>&1'"
  sleep 3; pid=$(ssh gs02-gs09 "docker exec dlimp cat /NAS/SJ/POSTECH/dl_imp/project/$E/results/logs/$rid.pid")
  echo "{\"run_id\": \"$rid\", \"event\": \"submitted\", \"pid\": $pid, \"host\": \"gs09\"}" >> $E/jobs.jsonl; echo "started $rid pid $pid"
}
for c in s0B s1A; do for par in even odd; do
  start E-0020-cap-$c-$par ${GPUOF[$c]} $E/code/cap_worker.sh E-0020-cap-$c-$par $E/code/full/cap_${c}_$par.jobs ${GPUOF[$c]}
done; done
start E-0020-expert 4 $E/code/expert_driver.sh
