#!/bin/bash
# After EXIT 0: analyse, and for the full run copy the jsons (gzip) home. finalize.sh full | finalize.sh dry --dry 1 --tasks 1,6 (jsons stay in the work dir, analysis to results/<name>)
E=experiments/E-0043; N=${1:-full}; shift; B=/SSD/dl_imp_vla/work/E-0043/out; PY=${PY:-/SSD/dl_imp_vla/env/bin/python}; tail -n 1 $B/$N.log | grep -q '^EXIT 0' || { echo "run not finished"; tail -n 3 $B/$N.log; exit 1; }
$PY -B $E/code/analyze.py $B/$N $E/results/$N --cont $B/$N/cont "$@" || exit 3; cp $B/$N.log $E/results/$N/run.log
if [ $N = full ]; then mkdir -p $E/results/raw; for f in $B/full/*.json; do gzip -c $f > $E/results/raw/$(basename $f).gz || exit 2; done; cp -r $B/full/cont $E/results/raw/; cp $E/results/full/per_unit.jsonl $E/results/per_unit.jsonl; fi; echo "finalized -> $E/results/$N"
