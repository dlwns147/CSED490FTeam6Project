#!/bin/bash
# p3 A.3 forward arms with hardware EGL (the OSMesa versions of the same arms are still running): release env + MuJoCo 3.3.7 (mj337), + torch 2.7.1 / transformers 4.57.6 (torch271). Tasks 0, 5, 8; inits 0-9.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"; n=0
for v in mj337 torch271; do for t in 0 5 8; do
  GL=egl OV=$v bash $W/code/p3_rel_eval.sh $((4+n%4)) $t 10 p3_a3e_${v}_t$t bf16 > $W/rel/p3_a3e_${v}_t$t.out 2>&1 & n=$((n+1)); sleep 2
done; done; wait; echo "EXIT 0 $(date +%s)"
