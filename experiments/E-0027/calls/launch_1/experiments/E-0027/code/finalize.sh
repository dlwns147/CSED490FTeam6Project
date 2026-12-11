#!/bin/bash
# E-0027 finalize: pull rollouts from gs09, build results/per_unit.jsonl etc., write results/finalize.done when complete. Run from the project root.
# usage: bash experiments/E-0027/code/finalize.sh [smoke]
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
E=experiments/E-0027
# T01 / E-0024 BCall nominal-start panel ({cell: nominal success rate}): forwarded when present (BCALL_NOM env, else results/bcall_nom.json)
BN=${BCALL_NOM:-$E/results/bcall_nom.json}; BNARG=""; [ -f "$BN" ] && BNARG="--bcall-nom $BN"
if [ "$1" = smoke ]; then
  python3 $E/code/finalize.py --rollouts $E/results/smoke/rollouts --out $E/results/smoke --tasks 412,270 $BNARG && python3 scripts/score.py $E --results results/smoke
else
  bash $E/code/pull_gs09.sh rollouts
  python3 $E/code/finalize.py --rollouts $E/results/rollouts --out $E/results $BNARG
fi
