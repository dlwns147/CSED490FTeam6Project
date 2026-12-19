#!/bin/bash
# p4 Part 2: object poses inside the moving runner (rt_eval_e58p4.py, stage mode as D2's runs, plate 10 cm/s) at the first control step: tasks 2, 6, 8, 9, all 50 inits. Synthetic ranges (pose only). Usage: p4_pose.sh GPU OUTDIR
GG=$1; O=$2; W=/SSD/dl_imp_vla/work/E-0058; E43=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code; mkdir -p $O; . $E43/env.sh
export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$W/code:$E43:$PYTHONPATH
PORT=$((10760+GG)); cd /tmp; $PY -W ignore $E43/serve_tv43.py rel $PORT cuda:$GG > $O/srv.log 2>&1 & SP=$!
for k in $(seq 120); do grep -q ready $O/srv.log && break; sleep 2; done
for t in 2 6 8 9; do rm -f $O/poses_t$t.jsonl
  P4_POSES=$O/poses_t$t.jsonl $PY -W ignore $W/code/rt_eval_e58p4.py --policy remote --rport $PORT --rck rel@gpu --d 3 --mode async --E 8 --arm TV --cond mov --suite libero_spatial --task $t --eps 50 --init0 0 --seed $((43000+100*t)) --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges $W/ranges_pose_only.json --tau 1 --v 10 --wallcap 100 --dev cuda:$GG --out $O/pose_t$t.json > $O/pose_t$t.log 2>&1 < /dev/null; done
kill $SP
