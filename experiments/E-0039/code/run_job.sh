#!/bin/bash
# one rt_eval_e39.py job inside the dlimp container. Usage: E39_GL=g run_job.sh <rt_eval args...>
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0039/code/env.sh; cd /tmp
exec $PY -W ignore $C/rt_eval_e39.py "$@"
