#!/bin/bash
# run.sh script.py args...: a probes_code/p4 script in the E-0042 environment on gs09 (code copied to W by sync.sh); GPU and CPU cores given by the caller
W=/SSD/dl_imp_vla/work/E-0042/p4work; . $W/code/env.sh; export E42CODE=$W/code; s=$1; shift; cd /tmp; exec $PY -W ignore $W/p4/$s "$@"
