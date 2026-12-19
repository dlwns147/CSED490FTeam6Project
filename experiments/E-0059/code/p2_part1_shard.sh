#!/bin/bash
# E-0059 p2 part 1, one shard (in the gs09 container): usage p2_part1_shard.sh NAME PORT "tv cells" ; relay on PORT, then each cell through the g359 path; skips a cell whose output exists. GPU only for ours (shard name ours*): usage p2_part1_shard.sh oursN 0 "cells"
s=$(date +%s); echo "START $s $(hostname) GPUS=$GPU"; N=$1; PORT=$2; CELLS="$3"; O=/SSD/dl_imp_vla/e59p2/out; mkdir -p $O
if [ "${N#ours}" = "$N" ]; then
  cd /tmp; CUDA_VISIBLE_DEVICES= P2_LOG=$O/relay_ms_$N.log setsid /SSD/dl_imp_vla/env/bin/python -W ignore /SSD/dl_imp_vla/e59p2/p2_relay.py $PORT 0 > $O/relay_$N.log 2>&1 &
  REL=$!; until grep -q ready $O/relay_$N.log; do sleep 3; done
  for t in $CELLS; do [ -s $O/tv_t$t.json ] && continue
    /SSD/dl_imp_vla/rt_run_plus.sh --policy remote --rport $PORT --suite libero_spatial --v 0 --E 12 --d 24 --dauto 1 --mode sync --task $t --eps 1 --seed 5000 --init0 0 --trace 1 --out $O/tv_t$t.json > $O/tv_t$t.log 2>&1
  done; kill $REL
else
  for t in $CELLS; do [ -s $O/ours_t$t.json ] && continue
    /SSD/dl_imp_vla/rt_run_plus.sh --policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task $t --eps 1 --seed 5000 --init0 0 --dev cuda:$GPU --trace 1 --out $O/ours_t$t.json > $O/ours_t$t.log 2>&1
  done
fi
e=$(date +%s); echo "EXIT 0 $e"
