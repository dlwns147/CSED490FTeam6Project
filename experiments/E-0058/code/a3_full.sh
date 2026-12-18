#!/bin/bash
# Part A step 3: released evaluator, paper protocol (20 episodes per task, init states 0-19, seed 7, step cap 220, bf16), one process per task as in the paper's runs.
# Usage: a3_full.sh TAG [mj237]   (mj237 = private MuJoCo 2.3.7 copy in front of the container's 3.8.1)
W=/SSD/dl_imp_vla/work/E-0058; TAG=$1; [ "$2" = mj237 ] && export XP=$W/mj237; s=$(date +%s); echo "START $s $(hostname) $TAG XP=$XP"
for t in 0 1 2 3 4 5 6 7 8 9; do bash $W/code/rel_eval.sh $((t%4)) $t 20 ${TAG}_t$t bf16 > $W/rel/${TAG}_t$t.out 2>&1 & done
wait; e=$(date +%s); echo "EXIT 0 $e"
