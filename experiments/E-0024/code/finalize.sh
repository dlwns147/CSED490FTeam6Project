#!/bin/bash
# E-0024 finalize: fetch rollouts + logs from gs09, then build per_unit / outputs / metrics; finalize.done only if all 180 are valid.
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
E=experiments/E-0024
ssh gs02-gs09 "docker exec dlimp test -e /NAS/SJ/POSTECH/dl_imp/project/$E/results/panel.done.0" || { echo 'panel not finished cleanly (no panel.done.0)'; exit 1; }
bash $E/code/pull_gs09.sh rollouts; bash $E/code/pull_gs09.sh logs
cd $E && python3 code/finalize.py --rollouts results/rollouts --out results && python3 code/legacy_compare.py results/rollouts results/legacy_compare.json
cd ../.. && python3 scripts/score.py $E --out $E/verdict.json > $E/results/score.out
