#!/bin/bash
# Part A step 3b: which of simulator version x renderer reproduces the paper? Released evaluator, 20 episodes (init states 0-19) per cell.
# f381: MuJoCo 3.8.1 (container), hardware EGL, all 10 tasks; s237 / s381: software EGL (llvmpipe, like the paper's OSMesa) with 2.3.7 / 3.8.1, tasks 0, 5, 8.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
for t in 0 1 2 3 4 5 6 7 8 9; do bash $W/code/rel_eval.sh $((t%4)) $t 20 f381_t$t bf16 > $W/rel/f381_t$t.out 2>&1 & done
n=0; for t in 0 5 8; do GLMODE=sw XP=$W/mj237 bash $W/code/rel_eval.sh $((n%4)) $t 20 s237_t$t bf16 > $W/rel/s237_t$t.out 2>&1 & GLMODE=sw bash $W/code/rel_eval.sh $(((n+1)%4)) $t 20 s381_t$t bf16 > $W/rel/s381_t$t.out 2>&1 & n=$((n+2)); done
wait; e=$(date +%s); echo "EXIT 0 $e"
