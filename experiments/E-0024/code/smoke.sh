#!/bin/bash
# E-0024 smoke on gs09 (run inside the dlimp container, GPUs 0,1,2): one pair (task 270, draw 0) + a no-op replay of pert.
cd /NAS/SJ/POSTECH/dl_imp/project
O=experiments/E-0024/results/smoke
mkdir -p $O/rollouts $O/replay $O/logs
python3 experiments/E-0024/code/run_panel.py --gpus 0,1 --tasks 270 --ns 0 --outdir $PWD/$O/rollouts --logdir $PWD/$O/logs &
bash /SSD/dl_imp_vla/rt_run_plus.sh --policy sp --ckpt t2_ours_dagger3bcall.pt --suite libero_spatial --task 270 --eps 1 \
  --seed 5000 --init0 0 --E 8 --d 2 --mode async --nfe 4 --noise_seed 0 --trace 1 --rtraj 1 --dev cuda:2 \
  --out $PWD/$O/replay/pert_t270_n0.json > $O/logs/replay_pert_t270_n0.log 2>&1 &
wait
