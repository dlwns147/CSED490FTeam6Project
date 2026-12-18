#!/bin/bash
# Released TurboVLA evaluator, unchanged. Usage: rel_eval.sh GPU TASK_IDS N_TRIALS OUTNAME [precision]. EGL on GPU $1 as in E-0043's env (CUDA_VISIBLE_DEVICES breaks robosuite's EGL check).
GG=$1; . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2
W=/SSD/dl_imp_vla/work/E-0058; TV=/SSD/dl_imp_vla/baselines/turbovla; mkdir -p $W/rel; cd $TV
export PYTHONPATH=${XP:+$XP:}$TV:$TV/third_party/vla_adapter:$PYTHONPATH
$PY $W/code/rel_run.py $GG --ckpt_path /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth \
 --dinov3_path /SSD/huggingface/local/dinov3-vitb16-arch --bert_path /SSD/huggingface/google-bert/bert-base-uncased \
 --stats_path experiments/libero/configs/libero_all4_stats.json --stats_key libero_all4_no_noops --task_suite_name libero_spatial \
 --task_ids $2 --num_trials_per_task $3 --num_steps_wait 10 --env_img_res 256 --chunk_size 12 --num_open_loop_steps 12 --seed 7 \
 --precision ${5:-bf16} ${@:6} --mujoco_gl egl --pyopengl_platform egl --result_json_path $W/rel/$4.json --log_path $W/rel/$4.log
