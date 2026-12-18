#!/bin/bash
# Part A step 2: released evaluator, task 5 x 10 episodes (init states 0-9) and every other task x 2 (init states 0-1), bf16 as released. GPUs 0-3 only.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
n=0; for t in 0 1 2 3 4 6 7 8 9; do bash $W/code/rel_eval.sh $((n%4)) $t 2 b2_t$t > $W/rel/b2_t$t.out 2>&1 & n=$((n+1)); done
bash $W/code/rel_eval.sh 1 5 10 b2_t5 > $W/rel/b2_t5.out 2>&1 &
wait; e=$(date +%s); echo "EXIT 0 $e"
