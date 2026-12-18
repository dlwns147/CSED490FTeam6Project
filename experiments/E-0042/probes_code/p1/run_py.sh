#!/bin/bash
# run_py.sh script.py args...: a code/ script in the E-0042 environment
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0042/probes_code/p1/env.sh; s=$1; shift; cd /tmp; exec $PY -W ignore $C/$s "$@"
