#!/bin/bash
# Runs a jobs file with one worker per GPU id (GPUS="4 5 6 7"), PER workers per GPU. Each line's --dev cuda:N is also its EGL device. Skips lines whose --out exists. Inside the dlimp container.
# Usage: pool.sh JOBS "4 5 6 7" PER
J=$1; GPUS=$2; PER=${3:-2}
for g in $GPUS; do for k in $(seq 1 $PER); do
  ( grep -- "--dev cuda:$g " $J | awk -v n=$PER -v k=$k '(NR%n)==(k%n)' | while read -r line; do
      o=${line##*--out }; [ -s "$o" ] && continue
      E33_GL=$g bash /SSD/dl_imp_vla/work/E-0033/code/run_e33.sh $line > "${o%.json}.log" 2>&1
    done ) &
done; done
wait
