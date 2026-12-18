#!/bin/bash
# One rt_eval_e40.py job (board or sim policy). Usage: E38_GL=g run_job.sh <rt_eval args...>
# PI_PORT here is the LOCAL tunnel port read by the runner's board client, not the ssh port (pi.env is never sourced in this shell).
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0040/code/env.sh; cd /tmp
export PI_PORT=19912 PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt E31_SEED=1 E31_PROF=1 E31_ACTS=1 E40_NOISE=${E40_NOISE:-1}
exec $PY -W ignore $C/rt_eval_e40.py "$@"
