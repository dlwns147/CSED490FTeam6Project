#!/bin/bash
# E-0036 full chain, inside dlimp on gs09 GPUs 0-3 (8 workers), detached. Registered grid only: F3 200 + F2 100 + static 100 cells, both arms.
W=/SSD/dl_imp_vla/work/E-0036; O=$W/out/full; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1,2,3"
python3 $W/code/gen_jobs.py $O/all.jobs --out-dir $O
bash $W/code/pool.sh $O/all.jobs; bash $W/code/pool.sh $O/all.jobs   # second pass re-runs only missing outputs
nj=$(ls $O/*.json 2>/dev/null | wc -l); echo "NJSON $nj of 160"
rc=0; [ $nj -ge 160 ] || rc=1
echo "EXIT $rc $(date +%s)"; exit $rc
