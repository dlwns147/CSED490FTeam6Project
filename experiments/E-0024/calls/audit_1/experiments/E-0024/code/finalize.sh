#!/bin/bash
# E-0024 finalize: fetch rollouts + logs from gs09, build per_unit / outputs / metrics, legacy comparison, then score.
# Every step is its own command under set -e: a failing finalize.py stops the script BEFORE scripts/score.py runs.
# Overrides (smoke / test): FIN_SKIP_PULL=1, FIN_ROLL, FIN_OUT (relative to the experiment), FIN_ARGS (finalize.py args),
# FIN_SCORE (scorer command, default 'python3 scripts/score.py'), FIN_SCORE_ARGS, FIN_ROOT (project root).
set -euo pipefail
cd "${FIN_ROOT:-/login2-data/leesangjun/SJ/POSTECH/dl_imp/project}"
ROOT=$PWD
E=experiments/E-0024
ROLL=${FIN_ROLL:-results/rollouts}
OUT=${FIN_OUT:-results}
if [ "${FIN_SKIP_PULL:-0}" != 1 ]; then
  ssh gs02-gs09 "docker exec dlimp test -e /NAS/SJ/POSTECH/dl_imp/project/$E/results/panel.done.0" || { echo 'panel not finished cleanly (no panel.done.0)'; exit 1; }
  bash $E/code/pull_gs09.sh rollouts
  bash $E/code/pull_gs09.sh logs
fi
cd $ROOT/$E
python3 code/finalize.py --rollouts $ROLL --out $OUT ${FIN_ARGS:-}
python3 code/legacy_compare.py $ROLL $OUT/legacy_compare.json
cd $ROOT
if [ -n "${FIN_SCORE:-}" ]; then
  $FIN_SCORE $E ${FIN_SCORE_ARGS:-}
else
  python3 scripts/score.py $E --results $OUT --out $E/${FIN_VERDICT:-verdict.json} > $E/$OUT/score.out
fi
