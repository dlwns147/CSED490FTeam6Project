#!/bin/bash
# inside dlimp on gs09 (GPUs 0-3 x2 workers)
W=/SSD/dl_imp_vla/work/E-0036; O=$W/out/p1; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1,2,3"
python3 $W/code/gen_probe_p1.py $W/out/p1.jobs --out-dir $O
bash $W/code/pool.sh $W/out/p1.jobs
rc=0; echo "EXIT $rc $(date +%s)"
