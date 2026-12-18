#!/bin/bash
# Part C: one pi0.5 server start (serve_pi05_58.py, knobs PI05_COMPILE / PI05_MODE) + the fixed-input repeat test only (c_repeat.py), then the server is stopped by its pid.
# Usage: c_fixed.sh GPU TAG PORT COMPILE MODE
GP=$1; TAG=$2; PORT=$3; export PI05_COMPILE=$4 PI05_MODE=$5; W=/SSD/dl_imp_vla/work/E-0058; O=$W/c/$TAG; mkdir -p $O; s=$(date +%s); echo "START $s $TAG compile=$4 mode=$5"
E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E/code; . $C/env.sh; export CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E38_GL=$GP; cd /tmp
PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site:$C setsid $PY -W ignore $W/code/serve_pi05_58.py $PORT cuda:$GP > $O/srv.log 2>&1 < /dev/null & SP=$!
trap 'kill $SP 2>/dev/null' EXIT
for i in $(seq 160); do grep -q '^ready' $O/srv.log && break; sleep 5; done; grep -q '^ready' $O/srv.log || { echo "server not ready"; exit 1; }; echo "ready $(( $(date +%s) - s )) s"
$PY -W ignore $W/code/c_repeat.py $PORT $W/b/timing_a_obs20.npz $O/repeat.npz; echo "EXIT 0 $(date +%s)"
