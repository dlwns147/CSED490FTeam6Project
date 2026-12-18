#!/bin/bash
# p5 harness v1: runs.sh script.py args... for a probes_code/p5 script in the STANDARD-LIBERO environment on gs09 (inside the dlimp container); p4's modules (rollenv, campose, policy_std, p4data) are imported from the p4 copy, unchanged.
W=/SSD/dl_imp_vla/work/E-0042/p5work; P4W=/SSD/dl_imp_vla/work/E-0042/p4work; . $P4W/p4/env_std.sh; export P4=$P4W/p4 PYTHONPATH=$W/p5:$P4W/p4; s=$1; shift; cd /tmp; exec $PY -W ignore $W/p5/$s "$@"
