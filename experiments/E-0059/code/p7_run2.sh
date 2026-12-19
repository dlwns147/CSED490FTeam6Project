#!/bin/bash
# E-0059 p7 part 5: one harness run with its own XDG dir (parallel runs). usage: p7_run1.sh LOGFILE "ENV=VAL ..." harness args...
LOG=$1; EV=$2; shift 2; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-p7-XXXXXX); s=$(date +%s.%N)
env $(echo $EV | tr , " ") bash /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_rr.sh "$@" > $LOG 2>&1; rc=$?; echo "RUN $(basename $LOG .log) rc=$rc wall $(echo "$(date +%s.%N) - $s" | bc)" >> $(dirname $LOG)/runs.txt; rm -rf $XDG_RUNTIME_DIR
