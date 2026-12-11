#!/bin/bash
# E-0027 smoke rerun: same as smoke_run.sh but a separate output dir (reproducibility check of one cell). usage: smoke_run_r.sh GPU PORT CELL
cd /NAS/SJ/POSTECH/dl_imp/project
O=experiments/E-0027/results/smoke/rerun
mkdir -p $O/rollouts $O/logs
python3 experiments/E-0027/code/run_teacher.py --gpu $1 --port $2 --tasks $3 --par 6 --out $PWD/$O/rollouts --logdir $PWD/$O/logs/c$3
