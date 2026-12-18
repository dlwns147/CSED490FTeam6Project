#!/bin/bash
# Released TurboVLA evaluator, unchanged, inside the RELEASE environment (py3.9, MuJoCo 2.3.7, OSMesa). Usage: p2_rel_eval.sh GPU TASK_IDS N_TRIALS OUTNAME [precision] [extra evaluate.py args]
# Extra env: XPY=extra PYTHONPATH prefix (e.g. a pose-shim), RENV=env dir.
GG=$1; W=/SSD/dl_imp_vla/work/E-0058; RENV=${RENV:-$W/relenv}; TV=/SSD/dl_imp_vla/baselines/turbovla
export PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2
export LD_LIBRARY_PATH=$RENV/lib OSMESA_LIBRARY=$RENV/lib/libOSMesa.so.8 MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa LIBERO_CONFIG_PATH=$W/libero_cfg_rel HF_HOME=/SSD/huggingface/.hf
mkdir -p $W/rel $W/libero_cfg_rel
SP=$RENV/lib/python3.9/site-packages
[ -f $W/libero_cfg_rel/config.yaml ] || printf 'benchmark_root: %s/libero/libero\ndatasets: %s/libero/datasets\ninit_states: %s/libero/libero/init_files\nassets: /SSD/dl_imp_vla/env/lib/python3.11/site-packages/libero/libero/assets\nbddl_files: %s/libero/libero/bddl_files\n' $SP $SP $SP $SP > $W/libero_cfg_rel/config.yaml
cd $TV; export PYTHONPATH=${XPY:+$XPY:}$TV:$TV/third_party/vla_adapter
$RENV/bin/python $W/code/${RUNPY:-rel_run.py} $GG --ckpt_path /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth \
 --dinov3_path /SSD/huggingface/local/dinov3-vitb16-arch --bert_path /SSD/huggingface/google-bert/bert-base-uncased \
 --stats_path experiments/libero/configs/libero_all4_stats.json --stats_key libero_all4_no_noops --task_suite_name libero_spatial \
 --task_ids $2 --num_trials_per_task $3 --num_steps_wait 10 --env_img_res 256 --chunk_size 12 --num_open_loop_steps 12 --seed 7 \
 --precision ${5:-bf16} ${@:6} --mujoco_gl osmesa --pyopengl_platform osmesa --result_json_path $W/rel/$4.json --log_path $W/rel/$4.log
