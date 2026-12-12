#!/bin/bash
# job list lines "W g k args": one sequential worker per (g,k), GPUs 0-3 x 2, inside dlimp. Skips lines whose --out json exists. Usage: pool.sh JOBS
J=$1
for g in 0 1 2 3; do for k in 1 2; do
  ( grep "^W $g $k " $J | sed "s/^W $g $k //" | while read -r line; do
      o=${line##*--out }; [ -s "$o" ] && continue
      E36_GL=$g bash /SSD/dl_imp_vla/work/E-0036/code/run_job.sh $line > "${o%.json}.log" 2>&1
    done ) &
done; done
wait
