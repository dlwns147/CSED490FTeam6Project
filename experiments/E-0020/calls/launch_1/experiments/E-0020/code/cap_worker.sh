#!/bin/bash
# one capture worker (inside dlimp on gs09): runs the job lines of full/<name>.jobs one after another, then writes its end line + done marker.
# usage: cap_worker.sh <run_id> <jobs file> <gpu index>   (job lines already carry --dev cuda:<gpu>)
RID=$1; JF=$2; GPU=$3
ROOT=/NAS/SJ/POSTECH/dl_imp/project; E=$ROOT/experiments/E-0020
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES
export NAMEPROBE=$E/results/cap; mkdir -p $NAMEPROBE $E/results/logs; cd $ROOT
s=$(date +%s); echo "START $s $(hostname) GPUS=$GPU"; rc=0
while read -r line; do
  /SSD/dl_imp_vla/env/bin/python -W ignore $E/code/rt_eval_probe2.py $line; r=$?; [ $r != 0 ] && rc=$r
done < $JF
e=$(date +%s); echo "EXIT $rc $e"
echo "{\"run_id\": \"$RID\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $E/jobs.jsonl
echo $rc > $E/results/cap/done_$RID
exit $rc
