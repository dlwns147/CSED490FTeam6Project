#!/bin/bash
# Frozen run: ten tasks, inits 0-19, seed 7, bf16, 220 steps (evaluator default cap). 40 processes (task x 5 consecutive inits) over GPUs 0-3, released evaluator + INIT_OFF shim.
W=/SSD/dl_imp_vla/work/E-0058; n=0
for t in 0 1 2 3 4 5 6 7 8 9; do for o in 0 5 10 15; do
  INIT_OFF=$o RUNPY=p2_rel_run.py LP_NUM_THREADS=1 bash $W/code/p2_rel_eval.sh $((n%4)) $t 5 p2_f_t${t}_o$o bf16 > $W/rel/p2_f_t${t}_o$o.out 2>&1 &
  n=$((n+1)); sleep 2; done; done
wait
