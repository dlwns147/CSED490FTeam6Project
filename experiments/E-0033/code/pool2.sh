#!/bin/bash
# Runs a call-2 job list ("W g k args"): one sequential worker per (g,k) (8 workers: GPUs 4-7 x 2). Inside the dlimp container. Skips lines whose --out exists. Usage: pool2.sh JOBS
J=$1
for g in 4 5 6 7; do for k in 1 2; do
  ( grep "^W $g $k " $J | sed "s/^W $g $k //" | while read -r line; do
      o=${line##*--out }; [ -s "$o" ] && continue
      E33_RUNNER=/SSD/dl_imp_vla/work/E-0033/code/rt_eval_e33b.py E33_GL=$g bash /SSD/dl_imp_vla/work/E-0033/code/run_e33.sh $line > "${o%.json}.log" 2>&1
    done ) &
done; done
wait
