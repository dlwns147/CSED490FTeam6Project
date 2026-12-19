#!/bin/bash
# E-0059 p4 worker (inside the gs09 container). usage: p4_worker.sh WID GPU PORT ITEMS.txt
# item line: TAG KIND TASK POSE NODRAW   (KIND tv|ours; POSE none|rel|same). Output $O/TAG.json (skipped when it exists and holds rows), log $O/TAG.log.
W=/SSD/dl_imp_vla/work/E-0059; O=$W/out; mkdir -p $O; WID=$1; GPU=$2; PORT=$3; ITEMS=$4
echo "START $(date +%s) $(hostname) GPU=$GPU WID=$WID"
RELAY=""
start_relay(){ cd /tmp; CUDA_VISIBLE_DEVICES=$GPU setsid /SSD/dl_imp_vla/env/bin/python -W ignore $W/p4_relay.py $PORT > $O/relay_w$WID.log 2>&1 & RELAY=$!
  until grep -q ready $O/relay_w$WID.log; do sleep 3; kill -0 $RELAY 2>/dev/null || { cat $O/relay_w$WID.log; exit 1; }; done; grep known $O/relay_w$WID.log; }
while read TAG KIND T POSE ND ZV; do
  [ -z "$TAG" ] && continue; [ -s $O/$TAG.json ] && continue
  PE="P4_NODRAW=$ND P4_ZEROV=${ZV:-1}"; [ "$POSE" != none ] && PE="$PE P4_POSE=$POSE P4_POSE_FILE=$W/pose_rel.json"
  if [ $KIND = tv ]; then
    [ -z "$RELAY" ] && start_relay
    env $PE DD_REPLAY=$W/dd_tv.json bash $W/p4_rr2.sh --policy remote --rport $PORT --suite libero_spatial --v 0 --E 12 --d 24 --dauto 1 --mode sync --task $T --eps 1 --seed 5000 --init0 0 --trace 1 --out $O/$TAG.json > $O/$TAG.log 2>&1
  else
    env $PE DD_REPLAY=$W/dd_ours.json bash $W/p4_rr2.sh --policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --dauto 1 --task $T --eps 1 --seed 5000 --init0 0 --dev cuda:$GPU --trace 1 --out $O/$TAG.json > $O/$TAG.log 2>&1
  fi
  echo "ITEM $TAG rc=$? $(date +%s) load=$(cut -d' ' -f1 /proc/loadavg)"
done < $ITEMS
[ -n "$RELAY" ] && kill $RELAY
echo "EXIT 0 $(date +%s)"
