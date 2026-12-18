#!/bin/bash
# run_py.sh GPU script.py args...: a code/ script in the E-0039 env (absolute paths in args), EGL on that GPU
E39_GL=$1; . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0039/code/env.sh; shift; s=$1; shift; cd /tmp; exec $PY -W ignore $C/$s "$@"
