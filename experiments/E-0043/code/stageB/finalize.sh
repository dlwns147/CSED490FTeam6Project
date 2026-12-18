#!/bin/bash
# STAGE B (board run), UNTESTED: written before Revision 2, never run end to end; its paths assume it sits in code/. Its chunks must be changed to those of code/gen_jobs.py before use.
# After EXIT 0: copy the jsons (gzip) and the board's own logs home and analyse. finalize.sh full | finalize.sh dry --dry 1 --tasks 1,6 (jsons stay in the work dir, analysis to results/<name>)
E=experiments/E-0043; N=${1:-full}; shift; B=/SSD/dl_imp_vla/work/E-0043/out; tail -n 1 $B/$N.log | grep -q '^EXIT 0' || { echo "run not finished"; tail -n 3 $B/$N.log; exit 1; }
L=$(sed -n 's/^logs -> \([^ ]*\) .*/\1/p' $B/$N.log $B/$N.log.[0-9]* 2>/dev/null | sort -u); mkdir -p $B/$N/boardlogs; for d in $L; do cp -r $d $B/$N/boardlogs/; done; [ -n "$L" ] || { echo "no board logs"; exit 2; }
/SSD/dl_imp_vla/env/bin/python -B $E/code/analyze.py $B/$N $E/results/$N --boardlogs $B/$N/boardlogs --cont $B/$N/cont "$@" || exit 3
mkdir -p $E/results/$N/boardlogs && cp -r $B/$N/boardlogs/. $E/results/$N/boardlogs/ && cp $B/board_manifest.txt $E/results/$N/
if [ $N = full ]; then mkdir -p $E/results/raw; for f in $B/full/*.json; do gzip -c $f > $E/results/raw/$(basename $f).gz || exit 2; done; cp -r $B/full/cont $E/results/raw/; cp $B/full.log $E/results/full/; cp $E/results/full/per_unit.jsonl $E/results/per_unit.jsonl; fi; echo "finalized -> $E/results/$N"
