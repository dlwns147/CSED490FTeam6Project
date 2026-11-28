#!/bin/bash
# The SmolVLA checkpoint replans every control step, so repeat the small policies with the same replanning for a fair comparison.
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; rm -f $S/chain5.done
while [ ! -f $S/chain4.done ] || [ ! -f $S/chain3.done ]; do sleep 30; done
for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval_sp.py --suite libero_spatial --task $t --exec 1 --out $S/res/spatial_SPx1_l1_t$t.json > $S/res/spatial_SPx1_l1_t$t.log 2>&1 &
done; wait
for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval.py --ckpt $S/ckpt/gate_RN50_l1_s0.pt --suite libero_spatial --task $t --eps 10 --exec 1 --out $S/res/spatial_RN50x1_l1_t$t.json > $S/res/spatial_RN50x1_l1_t$t.log 2>&1 &
done; wait
date > $S/chain5.done
