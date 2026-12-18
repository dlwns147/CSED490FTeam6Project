#!/bin/bash
# Released TurboVLA evaluator, unchanged. Usage: rel_eval.sh GPU TASK_IDS N_TRIALS OUTNAME [precision]
. /SSD/dl_imp_vla/work/E-0058/code/env58.sh; mkdir -p $W/rel; cd $TV
export PYTHONPATH=$TV:$TV/third_party/vla_adapter:$PYTHONPATH CUDA_VISIBLE_DEVICES=$1
$PY experiments/libero/evaluate.py --ckpt_path /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth \
 --dinov3_path /SSD/huggingface/local/dinov3-vitb16-arch --bert_path /SSD/huggingface/google-bert/bert-base-uncased \
 --stats_path experiments/libero/configs/libero_all4_stats.json --stats_key libero_all4_no_noops --task_suite_name libero_spatial \
 --task_ids $2 --num_trials_per_task $3 --num_steps_wait 10 --env_img_res 256 --chunk_size 12 --num_open_loop_steps 12 --seed 7 \
 --precision ${5:-bf16} --result_json_path $W/rel/$4.json --log_path $W/rel/$4.log
