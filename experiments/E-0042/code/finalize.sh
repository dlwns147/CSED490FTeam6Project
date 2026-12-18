#!/bin/bash
# From the project root after the run log shows EXIT 0: jsons home (npz stay in the work dir), analyze.py on all 90 units, image probe, results/finalize.done. Refuses on missing episodes.
# E42_OUT, E42_RES: test hooks, other run and result folders (set both).
#   finalize.sh            full run     |  finalize.sh NAME    another launch.sh run, checks only (analyze.py --partial)
E=experiments/E-0042; N=${1:-full}; W=${E42_OUT:-/SSD/dl_imp_vla/work/E-0042/out}; RES=${E42_RES:-$PWD/$E/results}; R=$RES/$N; . $E/code/env.sh
[ -e $W/$N/GPU_LOST ] && { cat $W/$N/GPU_LOST; exit 1; }; [ -e $W/$N/FAILED_JOBS ] && { echo "failed jobs:"; cat $W/$N/FAILED_JOBS; exit 1; }
tail -3 $W/$N.log | grep -q '^EXIT 0' || { echo "run not finished or failed:"; tail -3 $W/$N.log; exit 1; }
mkdir -p $R; if [ $N != full ]; then $PY $C/analyze.py $W/$N $R --partial > $R/analyze.out 2>&1; rc=$?; cat $R/analyze.out; exit $rc; fi
$PY $C/analyze.py $W/full $R > $R/analyze.out 2>&1 || { cat $R/analyze.out; exit 3; }
mkdir -p $R/episodes; cp $W/full/*.json $R/episodes/; cp $R/per_unit.jsonl $RES/per_unit.jsonl
bash $E/code/run_py.sh probe.py image $W/full $R --dev cuda:4 > $R/probe_image.out 2>&1 || { tail -5 $R/probe_image.out; echo "analysis done, image probe failed"; exit 4; }
echo "full $(date +%s)" > $RES/finalize.done; echo "finalized -> $R (stage.md, probe_image.json). Coverage probe, only for STATE or BOTH: servers_pi05.sh start 4 11904; run_py.sh probe.py coverage $W/full $R --port 11904; servers_pi05.sh stop"
