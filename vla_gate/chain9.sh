#!/bin/bash
# Closed-loop LIBERO with the real Hailo-8L in the loop. The simulator pauses during inference, so this tests embedding quality, not latency.
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; rm -f $S/chain9.done
for su in spatial object; do
  for t in 0 1 2 3 4 5 6 7 8 9; do
    $S/env/bin/python -W ignore $G/eval.py --npu 1 --ckpt $S/ckpt/gate_RN50_flow_s0.pt --suite libero_$su --task $t --eps 10 --out $S/res/${su}_NPU_flow_t$t.json > $S/res/${su}_NPU_flow_t$t.log 2>&1 &
  done; wait
done
date > $S/chain9.done
