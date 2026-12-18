#!/bin/bash
# g09.sh script.py args...: run a code/ script in the E-0042 plus environment inside dlimp on gs09 (CUDA_VISIBLE_DEVICES from the caller via G09_GPU, default none)
W=/SSD/dl_imp_vla/work/E-0057; . /SSD/dl_imp_vla/work/E-0042/p4work/cc/env.sh; [ -n "$G09_GPU" ] && export CUDA_VISIBLE_DEVICES=$G09_GPU; export E57=$W; cd $W; exec $PY -W ignore "$@"
