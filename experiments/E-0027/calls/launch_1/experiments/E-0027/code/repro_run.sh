#!/bin/bash
# smoke known-answer: pert draw 0 for cells 412, 270 on gs09 GPU 7 (run inside dlimp), compare with g360 by results/smoke/repro_compare.py
cd /NAS/SJ/POSTECH/dl_imp/project
O=experiments/E-0027/results/smoke/repro
mkdir -p $O/rollouts $O/logs
python3 experiments/E-0027/code/repro_check.py --gpu 7 --port 10738 --tasks 412,270 --par 2 --out $PWD/$O/rollouts --logdir $PWD/$O/logs
