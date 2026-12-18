#!/bin/bash
# run_py.sh script.py args...: a cc/ script in the E-0042 environment (p4 copy: the head is chosen by P4CKPT)
. /SSD/dl_imp_vla/work/E-0042/p5work/p5/cc5/env.sh; s=$1; shift; cd /tmp; exec $PY -W ignore $C/$s "$@"
