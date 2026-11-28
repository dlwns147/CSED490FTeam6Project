#!/bin/bash
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; rm -f $S/chain3.done
run_base(){ for t in "$@"; do
  $S/env/bin/lerobot-eval --policy.path=HuggingFaceVLA/smolvla_libero --env.type=libero --env.task=libero_spatial --env.task_ids="[$t]" --env.observation_height=256 --env.observation_width=256 --eval.n_episodes=10 --eval.batch_size=1 --policy.device=cuda:3 --output_dir=$S/base/spatial_t$t --seed=1000 > $S/base/spatial_t$t.log 2>&1
done; }
rm -rf $S/base/spatial_t*
run_base 0 2 4 6 8 & run_base 1 3 5 7 9 &
for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval.py --ckpt $S/ckpt/gate_RN50_l1_s0.pt --suite libero_object --task $t --eps 10 --out $S/res/object_RN50_l1_t$t.json > $S/res/object_RN50_l1_t$t.log 2>&1 &
done
wait; date > $S/chain3.done
