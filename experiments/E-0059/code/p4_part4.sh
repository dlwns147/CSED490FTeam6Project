#!/bin/bash
# E-0059 p4 part 4 (gs09 container, CPU only): force the env's success predicate true on the step that executes action N, with a scripted policy (zero chunk), in each runner's loop settings.
# usage: p4_part4.sh MODE(rival|ours) PORT N...   rival = the board run's settings of the adapted TurboVLA (sync, E 12, d 24 delays 25); ours = (async, E 8, d 2, delays 1-2). N=0: predicate never true (control).
W=/SSD/dl_imp_vla/work/E-0059; O=$W/out4; mkdir -p $O; MODE=$1; PORT=$2; shift 2
echo "START $(date +%s) $(hostname) $MODE"
python3 - <<EOF
import json; json.dump({"797":[25]*60},open("$W/dd_stub_rival.json","w")); json.dump({"797":[1,2]*30},open("$W/dd_stub_ours.json","w"))
EOF
if [ $MODE = rival ]; then NR=12; ARGS="--E 12 --d 24 --mode sync"; DD=$W/dd_stub_rival.json; else NR=16; ARGS="--E 8 --d 2 --mode async --nfe 4"; DD=$W/dd_stub_ours.json; fi
cd /tmp; setsid /SSD/dl_imp_vla/env/bin/python -W ignore $W/p4_stub_relay.py $PORT $NR > $O/stub_$MODE.log 2>&1 & RELAY=$!
until grep -q ready $O/stub_$MODE.log; do sleep 1; done
for N in "$@"; do
  P4_FORCE_ACT=$N DD_REPLAY=$DD bash $W/p4_rr.sh --policy remote --rport $PORT --suite libero_spatial --v 0 $ARGS --dauto 1 --task 797 --eps 1 --seed 5000 --init0 0 --trace 0 --out $O/${MODE}_N$N.json > $O/${MODE}_N$N.log 2>&1; echo "ITEM $MODE N=$N rc=$? $(date +%s)"
done
kill $RELAY; echo "EXIT 0 $(date +%s)"
