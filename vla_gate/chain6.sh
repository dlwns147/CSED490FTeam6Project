#!/bin/bash
# Is the action head the limit? Train flow-matching heads on the global and spatial features, then evaluate on spatial tasks.
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; rm -f $S/chain6.done
MODE=flow $S/env/bin/python -W ignore $G/train_sp.py > $S/train_sp_flow.log 2>&1
sed -i "s/^dev='cuda'/dev='cuda'/" /dev/null
CUDA_VISIBLE_DEVICES=1 $S/env/bin/python -W ignore $G/train.py --mode flow > $S/train_flow.log 2>&1
while [ ! -f $S/chain5.done ]; do sleep 30; done
for t in 0 1 2 3 4 5 6 7 8 9; do
  MODE=flow $S/env/bin/python -W ignore $G/eval_sp.py --suite libero_spatial --task $t --out $S/res/spatial_SP_flow_t$t.json > $S/res/spatial_SP_flow_t$t.log 2>&1 &
done; wait
for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval.py --ckpt $S/ckpt/gate_RN50_flow_s0.pt --task $t --eps 10 --out $S/res/spatial_RN50_flow_t$t.json > $S/res/spatial_RN50_flow_t$t.log 2>&1 &
done; wait
date > $S/chain6.done
