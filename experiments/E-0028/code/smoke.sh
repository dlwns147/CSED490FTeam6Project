#!/bin/bash
# E-0028 smoke on gs09 (inside dlimp; teacher server on 10460 must be up): cells 270, 291 + synthetic offset on held-out task 271.
cd /NAS/SJ/POSTECH/dl_imp/project
O=experiments/E-0028/results/smoke; mkdir -p $O/cells $O/logs
python3 experiments/E-0028/code/run_cells.py --dev cuda:7 --tasks 270,291 --par 2 --outdir $PWD/$O/cells --logdir $PWD/$O/logs
python3 experiments/E-0028/code/run_cells.py --dev cuda:7 --tasks 271 --par 1 --synth 1 --outdir $PWD/$O/cells --logdir $PWD/$O/logs
