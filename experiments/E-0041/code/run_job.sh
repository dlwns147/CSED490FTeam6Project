#!/bin/bash
# One rt_eval_e41.py job. Usage: E38_GL=g run_job.sh <rt_eval args...>
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0041/code/env.sh; cd /tmp
exec $PY -W ignore $C/rt_eval_e41.py "$@"
