#!/bin/bash
# Part B/C: one pi0.5 server (E-0043's serve_pi05_43.py, unchanged) on GPU $1, port $2; log $3. Env knobs for Part C are read by the caller. Prints ready.
GP=$1; PORT=$2; L=$3; . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E38_GL=$GP; cd /tmp
PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site exec $PY -W ignore $C/serve_pi05_43.py $PORT cuda:$GP > $L 2>&1 < /dev/null
