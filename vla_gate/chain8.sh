#!/bin/bash
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; rm -f $S/chain8.done
$S/env/bin/python -W ignore $G/embed_tiles.py > $S/embed_tiles.log 2>&1
CUDA_VISIBLE_DEVICES=1 $S/env/bin/python -W ignore $G/train.py --mode flow --tiles 1 --tag tiles > $S/train_tiles.log 2>&1
while [ ! -f $S/chain7.done ]; do sleep 30; done
for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval.py --ckpt $S/ckpt/tiles_RN50_flow_s0.pt --task $t --eps 10 --out $S/res/spatial_tiles_flow_t$t.json > $S/res/spatial_tiles_flow_t$t.log 2>&1 &
done; wait
date > $S/chain8.done
