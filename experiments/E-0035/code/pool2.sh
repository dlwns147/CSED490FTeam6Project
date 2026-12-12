#!/bin/bash
# job list lines "W g k args": one sequential worker per (g,k), GPUs 4-7 x 2. Inside dlimp. Skips lines whose --out json exists. Usage: pool.sh JOBS
J=$1
for g in 4 5 6 7; do for k in 1 2; do
  ( grep "^W $g $k " $J | sed "s/^W $g $k //" | while read -r line; do
      o=${line##*--out }; [ -s "$o" ] && continue
      E35_GL=$g bash /SSD/dl_imp_vla/work/E-0035/code/run_job2.sh $line > "${o%.json}.log" 2>&1
    done ) &
done; done
wait
