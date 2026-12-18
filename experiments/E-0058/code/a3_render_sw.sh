#!/bin/bash
# Part A step 3b, software-render cells only (the first launch lacked $PY): llvmpipe EGL with MuJoCo 2.3.7 (s237) and 3.8.1 (s381), tasks 0, 5, 8, 20 episodes each.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
n=0; for t in 0 5 8; do GLMODE=sw XP=$W/mj237 bash $W/code/rel_eval.sh $((n%4)) $t 20 s237_t$t bf16 > $W/rel/s237_t$t.out 2>&1 & GLMODE=sw bash $W/code/rel_eval.sh $(((n+1)%4)) $t 20 s381_t$t bf16 > $W/rel/s381_t$t.out 2>&1 & n=$((n+2)); done
wait; e=$(date +%s); echo "EXIT 0 $e"
