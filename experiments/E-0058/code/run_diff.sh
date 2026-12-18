#!/bin/bash
# usage: run_diff.sh GPU OUT UNITS ; E-0043's env (EGL on GPU), our runner's libraries
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2
export PYTHONPATH=/SSD/dl_imp_vla/baselines/turbovla:$PYTHONPATH; cd /tmp
$PY -W ignore /SSD/dl_imp_vla/work/E-0058/code/a2_diff_inputs.py $2 $1 $3
