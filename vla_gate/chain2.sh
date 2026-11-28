#!/bin/bash
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; mkdir -p $S/res $S/base; rm -f $S/chain2.done
# global CLIP + small action head, closed loop on CPU
for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval.py --ckpt $S/ckpt/gate_RN50_l1_s0.pt --task $t --eps 10 --out $S/res/spatial_RN50_l1_t$t.json > $S/res/spatial_RN50_l1_t$t.log 2>&1 &
done
# trained SmolVLA baseline on the same suite and episode count
run_base(){ for t in "$@"; do
  $S/env/bin/lerobot-eval --policy.path=$S/smolvla_libero --env.type=libero --env.task=libero_spatial --env.task_ids="[$t]" --env.observation_height=256 --env.observation_width=256 --eval.n_episodes=10 --eval.batch_size=1 --policy.device=cuda:3 --output_dir=$S/base/spatial_t$t --seed=1000 > $S/base/spatial_t$t.log 2>&1
done; }
run_base 0 1 2 3 4 & run_base 5 6 7 8 9 &
wait; date > $S/chain2.done
