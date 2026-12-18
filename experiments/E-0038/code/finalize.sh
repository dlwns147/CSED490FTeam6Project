#!/bin/bash
# From the project root after the full-run log shows EXIT 0: copy the per-job jsons home, run analyze.py, write results/finalize.done.
E=experiments/E-0038; N=full; B=/SSD/dl_imp_vla/work/E-0038/out
L=$(tail -3 $B/$N.log); echo "$L" | grep -q '^EXIT 0' || { echo "run not finished or failed:"; echo "$L"; exit 1; }
mkdir -p $E/results/raw; cp $B/$N/*.json $B/$N/*.log $E/results/raw/ || exit 2
python3 $E/code/analyze.py $E/results/raw $E/results/full > $E/results/full.analyze.out || exit 3
echo "$N $(date +%s)" > $E/results/finalize.done; echo finalized
