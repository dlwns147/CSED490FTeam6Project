#!/bin/bash
# E-0058 p9: one rt_eval_p8.py job (p8 runner unchanged) from the staged tree. Usage: E38_GL=g p9_run_job.sh <args...>
P9=/SSD/dl_imp_vla/work/E-0058/p9/src
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; cd /tmp
E58=$P9/experiments/E-0058/code; C=$P9/experiments/E-0043/code
export PYTHONPATH=$E58:$C:$PYTHONPATH PYTHONDONTWRITEBYTECODE=1 PI_PORT=19912 PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt E31_SEED=1 E31_PROF=1 E40_NOISE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E31_DET=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
exec $PY -W ignore $E58/rt_eval_p8.py "$@"
