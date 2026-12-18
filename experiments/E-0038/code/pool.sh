#!/bin/bash
# Runs a job list ("W g k args"): one sequential worker per (g,k) present in the list. Skips lines whose --out exists. Usage: pool.sh JOBS
J=$1; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code
for gk in $(awk '{print $2"_"$3}' $J | sort -u); do g=${gk%_*}; k=${gk#*_}
  ( grep "^W $g $k " $J | sed "s/^W $g $k //" | while read -r line; do
      o=${line##*--out }; [ -s "$o" ] && continue
      E38_GL=$g bash $C/run_job.sh $line > "${o%.json}.log" 2>&1
    done ) &
done
wait
