#!/bin/bash
# After RN50 features exist: train two action heads, then run closed-loop LIBERO spatial evaluation for each.
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; cd /tmp
while [ ! -f $S/feat/RN50_image2.npy ]; do sleep 20; done; sleep 5
CUDA_VISIBLE_DEVICES=1 $S/env/bin/python -W ignore $G/train.py --mode l1 > $S/train_l1.log 2>&1 &
CUDA_VISIBLE_DEVICES=2 $S/env/bin/python -W ignore $G/train.py --mode flow > $S/train_flow.log 2>&1 &
wait
mkdir -p $S/res
for mode in l1 flow; do
  for t in 0 1 2 3 4 5 6 7 8 9; do
    CUDA_VISIBLE_DEVICES=$((t%2+1)) OMP_NUM_THREADS=2 $S/env/bin/python -W ignore $G/eval.py --ckpt $S/ckpt/gate_RN50_${mode}_s0.pt --task $t --out $S/res/spatial_RN50_${mode}_t$t.json > $S/res/spatial_RN50_${mode}_t$t.log 2>&1 &
  done; wait
done
date > $S/chain1.done
