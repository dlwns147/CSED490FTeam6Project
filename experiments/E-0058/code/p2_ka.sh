#!/bin/bash
# known-answer: tasks 0 and 8, inits 0-4, release env, GPU 0 and 1
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
bash $W/code/p2_rel_eval.sh 0 0 5 p2_ka_t0 > $W/rel/p2_ka_t0.out 2>&1 &
bash $W/code/p2_rel_eval.sh 1 8 5 p2_ka_t8 > $W/rel/p2_ka_t8.out 2>&1 &
wait; e=$(date +%s); echo "EXIT 0 $e"
