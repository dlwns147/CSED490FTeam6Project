#!/bin/bash
# E-0027 smoke on gs09 GPU 7 (run inside dlimp): cells 412 (board failure, teacher failed it in g360) and 270 (board success),
# all 5 new rollouts per cell (pert n1,n2; nom n0,n1,n2) through the production runner.
cd /NAS/SJ/POSTECH/dl_imp/project
O=experiments/E-0027/results/smoke
mkdir -p $O/rollouts $O/logs
python3 experiments/E-0027/code/run_teacher.py --gpu 7 --port 10737 --tasks 412,270 --par 3 --out $PWD/$O/rollouts --logdir $PWD/$O/logs
