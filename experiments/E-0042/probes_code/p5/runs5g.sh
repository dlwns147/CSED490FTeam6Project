#!/bin/bash
# p5 harness v1: like runs5.sh but in the E-0042 environment (as p4/run.sh): for head scoring on cached features. GPU set by the caller (P4DEV).
W=/SSD/dl_imp_vla/work/E-0042/p5work; P4W=/SSD/dl_imp_vla/work/E-0042/p4work; . $P4W/code/env.sh; export E42CODE=$P4W/code PYTHONPATH=$W/p5:$P4W/p4; s=$1; shift; cd /tmp; exec $PY -W ignore $W/p5/$s "$@"
