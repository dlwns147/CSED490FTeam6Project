#!/bin/bash
# usage: run_py58.sh GPU script args... ; E-0043's env (EGL on GPU), our runner's libraries
G=$1; shift; . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$G CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2
export PYTHONPATH=/SSD/dl_imp_vla/baselines/turbovla:$PYTHONPATH; cd /tmp; exec $PY -W ignore "$@"
