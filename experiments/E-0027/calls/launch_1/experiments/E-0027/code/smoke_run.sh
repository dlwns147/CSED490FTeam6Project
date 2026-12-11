#!/bin/bash
# E-0027 smoke (run inside dlimp on gs09): one cell, all 6 rollouts (pert draws 0,1,2 + nom draws 0,1,2, --rtraj scene0) through the production runner.
# usage: smoke_run.sh GPU PORT CELL
cd /NAS/SJ/POSTECH/dl_imp/project
O=experiments/E-0027/results/smoke
mkdir -p $O/rollouts $O/logs
python3 experiments/E-0027/code/run_teacher.py --gpu $1 --port $2 --tasks $3 --par 6 --out $PWD/$O/rollouts --logdir $PWD/$O/logs/c$3
