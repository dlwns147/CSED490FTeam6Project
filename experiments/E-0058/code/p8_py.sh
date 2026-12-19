#!/bin/bash
# E-0058 p8: run one python script of the staged tree in the E-0043 environment. Usage: B=<staged root> E38_GL=<gpu> p8_py.sh SCRIPT.py args...  (SCRIPT is looked up in staged E-0058/code, then E-0043/code)
. $B/experiments/E-0043/code/env.sh; C=$B/experiments/E-0043/code; E58=$B/experiments/E-0058/code
export PYTHONPATH=$E58:$C:$PYTHONPATH PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1; cd /tmp; s=$1; shift; [ -f $E58/$s ] && s=$E58/$s || s=$C/$s; exec $PY -W ignore $s "$@"
