#!/bin/bash
# From the project root after the run log shows EXIT 0: copy the per-job jsons home, run analyze.py, write results/finalize.done.
# Refuses on a GPU_LOST marker or any missing json (resume with launch.sh first).
#   finalize.sh                      full run -> results/raw, results/full, results/per_unit.jsonl (read by scripts/score.py); families = those in the job list
#   finalize.sh NAME analyze-args    another launch.sh run -> results/NAME (analysis only, jsons stay in the work dir)
E=experiments/E-0038; N=${1:-full}; shift; B=/SSD/dl_imp_vla/work/E-0038/out
[ -e $B/$N/GPU_LOST ] && { echo "GPU_LOST marker:"; cat $B/$N/GPU_LOST; exit 1; }
L=$(tail -3 $B/$N.log); echo "$L" | grep -q '^EXIT 0' || { echo "run not finished or failed:"; echo "$L"; exit 1; }
while read -r l; do o=${l##*--out }; [ -s "$o" ] || { echo "missing $o"; exit 1; }; done < $B/$N.jobs
if [ $N = full ]; then SRC=$E/results/raw; mkdir -p $SRC; cp $B/$N/*.json $B/$N/*.log $SRC/ || exit 2; else SRC=$B/$N; fi
FM=$(grep -oE '/M[12]_(mov|s0)_' $B/$N.jobs | cut -c2-3 | sort -u | paste -sd,)
mkdir -p $E/results/$N; python3 $E/code/analyze.py $SRC $E/results/$N --fams $FM "$@" > $E/results/$N/analyze.out || exit 3
[ $N = full ] && { cp $E/results/$N/per_unit.jsonl $E/results/per_unit.jsonl; echo "$N $(date +%s)" > $E/results/finalize.done; }; echo "finalized -> $E/results/$N"
