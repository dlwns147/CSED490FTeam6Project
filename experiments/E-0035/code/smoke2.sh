#!/bin/bash
# inside dlimp: smoke 2 (threaded teacher, 8 concurrent clients): servers up, smoke collection 
W=/SSD/dl_imp_vla/work/E-0035; O=$W/out/smoke2; rm -rf $O; mkdir -p $O/collect $O/eval; L=/SSD/dl_imp_vla/turbo_ft
s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
bash $W/code/servers.sh start || { bash $W/code/servers.sh stop; echo "EXIT 3 $(date +%s)"; exit 3; }
nvidia-smi --query-gpu=index,memory.used --format=csv
python3 $W/code/gen_jobs2.py collect $O/collect.jobs --out-dir $O/collect --smoke
bash $W/code/pool2.sh $O/collect.jobs
nvidia-smi --query-gpu=index,memory.used --format=csv
bash $W/code/servers.sh stop; sleep 5
rm -rf $L/dagger_dyn35_smoke; mkdir -p $L/dagger_dyn35_smoke; cp $O/collect/*.npz $L/dagger_dyn35_smoke/
bash $W/code/train_N2.sh t2_E35_smoke.pt cuda:4 30 "$L/dagger_dyn35_smoke/*.npz" > $O/train.log 2>&1; echo "train rc $?"
python3 $W/code/gen_jobs2.py eval $O/eval.jobs --out-dir $O/eval --smoke --ckpts N:t2_E35_smoke.pt; python3 $W/code/gen_jobs2.py reg $O/reg.jobs --out-dir $O/eval --smoke --ckpts N:t2_E35_smoke.pt; cat $O/eval.jobs $O/reg.jobs > $O/evalreg.jobs
bash $W/code/pool2.sh $O/evalreg.jobs; rc=0
echo "EXIT $rc $(date +%s)"; ls $O/collect $O/eval; tail -5 $O/train.log
