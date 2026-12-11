#!/bin/bash
# E-0020 smoke chain (inside dlimp on gs09, GPUs 4, 5): capture (smoke_cap.sh) then the ExpertP gate on the smoke sidecars. Each step records its own end (rule 6).
ROOT=/NAS/SJ/POSTECH/dl_imp/project; E=$ROOT/experiments/E-0020; cd $ROOT; mkdir -p $E/results/smoke/logs
step() { rid=$1; shift; s=$(date +%s); echo "START $s $(hostname) GPUS=4,5"; "$@"; rc=$?; e=$(date +%s); echo "EXIT $rc $e"
  echo "{\"run_id\": \"$rid\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $E/jobs.jsonl; return $rc; }
step E-0020-smoke5 bash $E/code/smoke_cap.sh > $E/results/smoke/logs/smoke_cap.log 2>&1 && step E-0020-smoke5-expert bash $E/code/expert_run.sh results/smoke 4 10321 > $E/results/smoke/logs/expert_run.log 2>&1
