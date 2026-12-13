#!/bin/bash
# inside dlimp: pool_p1.sh JOBS PAR
JOBS=$1; PAR=$2; for o in $(sed 's/.*--out //' $JOBS); do mkdir -p $(dirname $o); done
RP='/SSD/dl_imp_vla/work/E-0046/code/rt_run_p2.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1'
xargs -P $PAR -L 1 sh -c "$RP" _ < $JOBS
