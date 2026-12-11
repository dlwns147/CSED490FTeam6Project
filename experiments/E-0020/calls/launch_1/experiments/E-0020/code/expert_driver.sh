#!/bin/bash
# waits for the four capture workers (done markers, all rc 0), then runs the ExpertP gate on every sidecar state (GPU 4).
ROOT=/NAS/SJ/POSTECH/dl_imp/project; E=$ROOT/experiments/E-0020; cd $ROOT; mkdir -p $E/results/logs
RID=E-0020-expert; s=$(date +%s); echo "START $s $(hostname) GPUS=4"
for i in $(seq 1 1080); do n=$(ls $E/results/cap/done_E-0020-cap-* 2>/dev/null | wc -l); [ $n -ge 4 ] && break; sleep 10; done
bad=$(cat $E/results/cap/done_E-0020-cap-* 2>/dev/null | grep -vc '^0$'); rc=0
if [ $n -lt 4 ] || [ "$bad" != 0 ]; then echo "capture incomplete: done=$n bad=$bad"; rc=5
else timeout 5400 bash $E/code/expert_run.sh results 4 10321; rc=$?; fi
e=$(date +%s); echo "EXIT $rc $e"
echo "{\"run_id\": \"$RID\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $E/jobs.jsonl
exit $rc
