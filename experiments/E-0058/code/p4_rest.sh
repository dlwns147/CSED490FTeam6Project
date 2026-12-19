#!/bin/bash
# p4 Part 1: the ten cells with the plate at rest through (a) the released evaluator's path (p2_rel_run.py = evaluate.py unchanged + INIT_OFF shim, FP32 as released) and (b) our moving runner's path with the plate at rest
# (rt_eval_e58.py, --policy remote, sync, d 0, E 12, no belt: the env's own success check, as the evaluator). Usage: p4_rest.sh GPU CK(rel|bc) PATH(ev|run) OUTDIR
GG=$1; CK=$2; PT=$3; O=$4; W=/SSD/dl_imp_vla/work/E-0058; E43=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code; mkdir -p $O
. $E43/env.sh; export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
TV=/SSD/dl_imp_vla/baselines/turbovla; CELLS="2:27 2:10 2:11 8:4 8:47 8:10 6:10 6:11 9:10 9:11"
if [ $PT = ev ]; then
  CKP=/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth; [ $CK = bc ] && CKP=/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth
  cd $TV; export PYTHONPATH=$TV:$TV/third_party/vla_adapter:$PYTHONPATH
  for c in $CELLS; do IFS=: read t i <<< "$c"; n=$O/${CK}_ev_t${t}_i${i}
    INIT_OFF=$i $PY $W/code/p2_rel_run.py $GG --ckpt_path $CKP --dinov3_path /SSD/huggingface/local/dinov3-vitb16-arch --bert_path /SSD/huggingface/google-bert/bert-base-uncased \
     --stats_path experiments/libero/configs/libero_all4_stats.json --stats_key libero_all4_no_noops --task_suite_name libero_spatial --task_ids $t --num_trials_per_task 1 --num_steps_wait 10 --env_img_res 256 --chunk_size 12 --num_open_loop_steps 12 --seed 7 \
     --precision fp32 --mujoco_gl egl --pyopengl_platform egl --result_json_path $n.json --log_path $n.log > $n.out 2>&1; done
else
  BCN=0; [ $CK = bc ] && BCN=1; PORT=$((10700+GG*2+BCN)); cd /tmp; export PYTHONPATH=$W/code:$E43:$PYTHONPATH
  $PY -W ignore $E43/serve_tv43.py $CK $PORT cuda:$GG > $O/srv_${CK}.log 2>&1 & SP=$!
  for k in $(seq 120); do grep -q ready $O/srv_${CK}.log && break; sleep 2; done
  for c in $CELLS; do IFS=: read t i <<< "$c"; n=$O/${CK}_run_t${t}_i${i}
    $PY -W ignore $W/code/rt_eval_e58.py --policy remote --rport $PORT --rck $CK@gpu --d 0 --mode sync --E 12 --arm TV0 --cond s0 --suite libero_spatial --task $t --eps 1 --init0 $i --seed $((43000+100*t+i)) --nfe 4 --wallcap 220 --trace 1 --dev cuda:$GG --out $n.json > $n.log 2>&1 < /dev/null; done
  kill $SP
fi
