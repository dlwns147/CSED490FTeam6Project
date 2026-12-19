#!/bin/bash
# v2 (RUNPY selectable; p3_rel_eval.sh is the version the running A.3 job reads) p3: released TurboVLA evaluator, unchanged, in the release env with ONE change at a time. Usage: [GL=osmesa|egl] [OV=overlay dir under work/E-0058/ov] [INIT_OFF=n] p3_rel_eval.sh GPU TASK_IDS N_TRIALS OUTNAME [precision]
GG=$1; W=/SSD/dl_imp_vla/work/E-0058; RENV=$W/relenv; TV=/SSD/dl_imp_vla/baselines/turbovla; GL=${GL:-osmesa}
export PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2 LP_NUM_THREADS=1 HF_HOME=/SSD/huggingface/.hf LIBERO_CONFIG_PATH=$W/libero_cfg_rel
if [ $GL = egl ]; then G=/SSD/dl_imp_vla/work/E-0043/gl_nv
  export LD_LIBRARY_PATH=$RENV/lib:$G/lib:/SSD/dl_imp_vla/gl/lib MUJOCO_GL=egl PYOPENGL_PLATFORM=egl EGL_PLATFORM=surfaceless __EGL_VENDOR_LIBRARY_DIRS=$G/vendor MUJOCO_EGL_DEVICE_ID=$GG
else export LD_LIBRARY_PATH=$RENV/lib OSMESA_LIBRARY=$RENV/lib/libOSMesa.so.8 MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa; fi
mkdir -p $W/rel; cd $TV; export PYTHONPATH=${OV:+$W/ov/$OV:}$TV:$TV/third_party/vla_adapter
export RUNPY_OFF=${INIT_OFF:-0} INIT_OFF=${INIT_OFF:-0}
$RENV/bin/python $W/code/${RUNPY:-p2_rel_run.py} $GG --ckpt_path /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth \
 --dinov3_path /SSD/huggingface/local/dinov3-vitb16-arch --bert_path /SSD/huggingface/google-bert/bert-base-uncased \
 --stats_path experiments/libero/configs/libero_all4_stats.json --stats_key libero_all4_no_noops --task_suite_name libero_spatial \
 --task_ids $2 --num_trials_per_task $3 --num_steps_wait 10 --env_img_res 256 --chunk_size 12 --num_open_loop_steps 12 --seed 7 \
 --precision ${5:-bf16} --mujoco_gl $GL --pyopengl_platform $GL --result_json_path $W/rel/$4.json --log_path $W/rel/$4.log
