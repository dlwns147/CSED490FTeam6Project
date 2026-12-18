#!/bin/bash
# Part B: the official openpi pi05_libero server (scripts/serve_policy.py --env LIBERO, openpi 215abfb, JAX) and the official client examples/libero/main.py, unmodified, run in our LIBERO env:
# libero_spatial, 5 trials per task (init states 0-4), replan 5, 220 steps, seed 7 (its defaults). Usage: b_official_eval.sh GPU PORT OUTDIR
GP=$1; PORT=$2; O=$3; mkdir -p $O; W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s"
cd $W/openpi_repo; export OPENPI_DATA_HOME=$W/openpi_data XLA_PYTHON_CLIENT_MEM_FRACTION=0.35
CUDA_VISIBLE_DEVICES=$GP setsid $W/openpi_venv/bin/python scripts/serve_policy.py --port $PORT --env LIBERO > $O/server.log 2>&1 < /dev/null & SP=$!
trap 'kill $SP 2>/dev/null' EXIT
for i in $(seq 120); do grep -q "server listening\|Creating server" $O/server.log && break; sleep 5; done; sleep 20; tail -2 $O/server.log | cut -c1-200
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$GP MUJOCO_GL=egl PYOPENGL_PLATFORM=egl OMP_NUM_THREADS=2 PYTHONPATH=$W/opc:$W/openpi_repo/third_party/libero:$PYTHONPATH; unset CUDA_VISIBLE_DEVICES
$PY -W ignore $W/openpi_repo/examples/libero/main.py --args.task-suite-name libero_spatial --args.num-trials-per-task 5 --args.host 127.0.0.1 --args.port $PORT --args.video-out-path $O/videos > $O/client.log 2>&1
echo "EXIT $? $(date +%s)"
