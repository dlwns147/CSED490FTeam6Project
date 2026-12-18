#!/bin/bash
# dev_job.sh MANIFEST OUTDIR TAG HEADS [ONLY]: all shards (K=5 per GPU on GPUs 4-7 = 20 processes, cores 32-63) of run_native.py inside the dlimp container on gs09; stamps START / EXIT at the ends of its log.
M=$1; O=$2; TAG=$3; HEADS=$4; ONLY=$5; W=/SSD/dl_imp_vla/work/E-0057; mkdir -p $O; s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
rc=0; i=0; N=20; pids=()
for k in 0 1 2 3 4; do for g in 4 5 6 7; do bash $W/code/nrun.sh $g --manifest $M --out-dir $O --tag $TAG --heads $HEADS --shard $i --nshards $N ${ONLY:+--only $ONLY} > $O/shard$i.log 2>&1 & pids+=($!); i=$((i+1)); done; done
for p in "${pids[@]}"; do wait $p || rc=1; done
e=$(date +%s); echo "EXIT $rc $e"; exit $rc
