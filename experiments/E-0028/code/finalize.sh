#!/bin/bash
# E-0028 finalize (login node): pull cells + logs from gs09, build per_unit / outputs / metrics; finalize.done only if all 30 cells are present and >= 20 verified.
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0028
ssh gs02-gs09 "docker exec dlimp test -e /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0028/results/cells.done" || { echo 'full run not finished cleanly (no cells.done)'; exit 1; }
mkdir -p results
ssh gs02-gs09 "docker exec dlimp tar cf - -C /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0028/results cells logs" | tar xf - -C results
python3 code/finalize.py --cells results/cells --out results --synth results/cells/synth_t271.json
cd ../.. && python3 scripts/score.py experiments/E-0028 --out experiments/E-0028/verdict.json > experiments/E-0028/results/score.out
