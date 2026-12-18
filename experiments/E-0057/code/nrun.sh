#!/bin/bash
# nrun.sh GPU args...: run_native.py on gs09 (inside dlimp) in the E-0042 plus environment on GPU $1 (cuda:$1; CUDA_VISIBLE_DEVICES unset as in p4), cores 32-63, 1 thread.
g=$1; shift; . /SSD/dl_imp_vla/work/E-0042/p4work/cc/env.sh; W=/SSD/dl_imp_vla/work/E-0057; cd /tmp; exec taskset -c 32-63 $PY -W ignore $W/code/run_native.py --dev cuda:$g "$@"
