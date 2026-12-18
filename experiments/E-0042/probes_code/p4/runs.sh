#!/bin/bash
# runs.sh script.py args...: a probes_code/p4 script in the STANDARD-LIBERO environment of the rollouts on gs09 (GPU / cores set by the caller)
W=/SSD/dl_imp_vla/work/E-0042/p4work; . $W/p4/env_std.sh; export P4=$W/p4 PYTHONPATH=$W/p4; s=$1; shift; cd /tmp; exec $PY -W ignore $W/p4/$s "$@"
