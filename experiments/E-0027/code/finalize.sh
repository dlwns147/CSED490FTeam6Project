#!/bin/bash
# E-0027 finalize: pull rollouts from gs09, build results/per_unit.jsonl etc., write results/finalize.done when complete. Run from the project root.
# usage: bash experiments/E-0027/code/finalize.sh [smoke]
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
E=experiments/E-0027
if [ "$1" = smoke ]; then
  python3 $E/code/finalize.py --rollouts $E/results/smoke/rollouts --out $E/results/smoke --tasks 412,270 && python3 scripts/score.py $E --results results/smoke
else
  bash $E/code/pull_gs09.sh rollouts
  python3 $E/code/finalize.py --rollouts $E/results/rollouts --out $E/results
fi
