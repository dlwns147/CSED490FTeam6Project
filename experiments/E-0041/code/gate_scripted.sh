#!/bin/bash
# Scripted gate runs: 5 tasks x inits 31-34 x {drop 3, hand 2, press 1} = 120 trials; 4 processes at a time (<= 8 threads) on GPUs 1-3. Resumable: finished files are skipped.
cd "$(dirname "$0")"; O=/SSD/dl_imp_vla/work/E-0041/out/${1:-gate}; mkdir -p $O; R=$PWD/../results/ranges.json; i=0
job() { [ -s $O/$1_t$2.done ] || { E38_GL=$4 bash run_py.sh scripted.py $1 $2 $O/$1_t$2.json --n $3 --ranges $R $5 > $O/$1_t$2.log 2>&1 && echo ok > $O/$1_t$2.done; }; }
for t in 3 4 5 7 9; do for m in "drop 3" "hand 2 --rmax=0.02" "press 1"; do set -- $m; job $1 $t $2 $((1+i%3)) "${3:-}" & i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 4 ]; do sleep 1; done; done; done; wait
