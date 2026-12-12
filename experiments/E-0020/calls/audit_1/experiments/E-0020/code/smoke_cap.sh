#!/bin/bash
# E-0020 smoke capture (inside dlimp on gs09): layout s0B task 0 (2 episodes, resets 60,61, GPU 4) and layout s1A task 0 (1 episode, reset 60, GPU 5), same flags as the full capture.
set -e
ROOT=/NAS/SJ/POSTECH/dl_imp/project
. /SSD/dl_imp_vla/renv.sh
unset CUDA_VISIBLE_DEVICES
O=$ROOT/experiments/E-0020/results/smoke; export NAMEPROBE=$O/cap; mkdir -p $NAMEPROBE $O/logs
cd $ROOT
/SSD/dl_imp_vla/env/bin/python -W ignore experiments/E-0020/code/rt_eval_probe2.py --policy sp --ckpt t2_obj_hmix_unp.pt --suite libero_object --v 0 --E 8 --d 2 --mode async --nfe 4 --task 0 --eps 2 --seed 9500 --init0 60 --dev cuda:4 --xinst 0,B --trace 1 --out $NAMEPROBE/hmu_s0B_t0.json & p1=$!
/SSD/dl_imp_vla/env/bin/python -W ignore experiments/E-0020/code/rt_eval_probe2.py --policy sp --ckpt t2_obj_hmix_unp.pt --suite libero_object --v 0 --E 8 --d 2 --mode async --nfe 4 --task 0 --eps 1 --seed 9500 --init0 60 --dev cuda:5 --xinst 1,A --trace 1 --out $NAMEPROBE/hmu_s1A_t0.json & p2=$!
wait $p1; r1=$?; wait $p2; r2=$?; exit $((r1+r2))
