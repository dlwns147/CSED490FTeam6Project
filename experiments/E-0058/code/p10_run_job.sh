#!/bin/bash
# E-0058 p10: one rt_eval_p10.py job (copy of E-0043/code/run_job.sh with the E-0058 code first on PYTHONPATH). Usage: E38_GL=g p7_run_job.sh <args...>
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; [ -d /.singularity.d/libs ] && export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; cd /tmp
E58=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0058/code
export PYTHONPATH=$E58:$C:$PYTHONPATH PYTHONDONTWRITEBYTECODE=1 PI_PORT=19912 PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt E31_SEED=1 E31_PROF=1 E40_NOISE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E31_DET=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
exec $PY -W ignore $E58/rt_eval_p10.py "$@"
