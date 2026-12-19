#!/bin/bash
# FP32 vs bf16, released and BC checkpoints, tasks 0 and 5, inits 0-9 (20 units), our stack (s381) and the shared candidate (s237 = mj237 + torch 2.3.1 / transformers 4.56 overlay), released evaluator.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"; n=0
REL=/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth; BC=/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth
for st in s381 s237; do XP=""; [ $st = s237 ] && XP="$W/mj237:$W/ovo/tt"
 for ck in rel bc; do C=$REL; [ $ck = bc ] && C=$BC
  for pr in bf16 fp32; do for t in 0 5; do
   bash $W/code/p3_fp.sh $((4+n%4)) $t 10 p3_fp_${st}_${ck}_${pr}_t$t $pr $C "$XP" > $W/rel/p3_fp_${st}_${ck}_${pr}_t$t.out 2>&1 & n=$((n+1)); sleep 2
   [ $(jobs -rp | wc -l) -ge 8 ] && wait -n
  done; done; done; done
wait; echo "EXIT 0 $(date +%s)"
