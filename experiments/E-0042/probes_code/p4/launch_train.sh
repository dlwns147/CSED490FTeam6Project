#!/bin/bash
# launch_train.sh ARM GPU CORES: one training arm (fixed schedule: 4000 updates, batch 256, lr 1e-4, lambda 0.10, seed 0) in the dlimp container on gs09. Log with START / EXIT stamps.
ARM=$1; G=$2; CORES=$3; W=/SSD/dl_imp_vla/work/E-0042/p4work
echo "START $(date +%s) gs09 GPUS=$G"
P4DEV=cuda:$G taskset -c $CORES bash $W/p4/runs.sh train_p4.py $ARM t2_l10_p4_$ARM.pt --iters 4000 --bs 256 --lr 1e-4 --lam 0.10 --seed 0 2>&1 | grep -av "WARNING\|MESA"; rc=${PIPESTATUS[0]}
echo "EXIT $rc $(date +%s)"
