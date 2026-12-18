#!/bin/bash
# One rt_eval_e43.py job. Usage: E38_GL=g run_job.sh <args...>. PI_PORT is the LOCAL tunnel port of our board server, not the ssh port (pi.env is never sourced here).
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; cd /tmp
export PYTHONDONTWRITEBYTECODE=1 PI_PORT=19912 PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt E31_SEED=1 E31_PROF=1 E40_NOISE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E31_DET=1 CUBLAS_WORKSPACE_CONFIG=:4096:8  # deterministic GPU kernels: without them our head differed between two runs on one GPU
exec $PY -W ignore $C/rt_eval_e43.py "$@"
