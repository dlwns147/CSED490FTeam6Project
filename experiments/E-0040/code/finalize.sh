#!/bin/bash
# After EXIT 0: copy the jsons home and analyse. finalize.sh full | finalize.sh NAME analyze-args (dry run -> results/NAME, jsons stay in the work dir)
E=experiments/E-0040; N=${1:-full}; shift; B=/SSD/dl_imp_vla/work/E-0040/out; grep -q '^EXIT 0' $B/$N.log || { echo "run not finished"; tail -3 $B/$N.log; exit 1; }
S=$B/$N; if [ $N = full ]; then S=$E/results/raw; mkdir -p $S; cp $B/$N/*.json $B/$N/*.log $B/board_manifest.txt $S/ || exit 2; fi
/SSD/dl_imp_vla/env/bin/python $E/code/analyze.py $S $E/results/$N "$@" || exit 3; [ $N = full ] && cp $E/results/full/per_unit.jsonl $E/results/per_unit.jsonl; echo "finalized -> $E/results/$N"
