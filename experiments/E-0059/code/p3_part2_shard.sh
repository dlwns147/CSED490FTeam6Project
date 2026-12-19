#!/bin/bash
# E-0059 p3 part 2, one shard in the gs09 container: usage p3_part2_shard.sh KIND PORT "cells" [DDFILE]; KIND tv (relay on cuda of the recovered checkpoint on PORT, harness as in g359 with delays from DDFILE) or ours (sp head, as g379 but simulation)
KIND=$1; PORT=$2; CELLS="$3"; O=/SSD/dl_imp_vla/e59p3/out2; mkdir -p $O; GPU=$CUDA_VISIBLE_DEVICES; unset CUDA_VISIBLE_DEVICES; echo "START $(date +%s) $(hostname) GPUS=$GPU"
if [ $KIND = tv ]; then
  cd /tmp; CUDA_VISIBLE_DEVICES=$GPU setsid /SSD/dl_imp_vla/env/bin/python -W ignore /SSD/dl_imp_vla/e59p3/p3_relay.py $PORT > $O/relay_$PORT.log 2>&1 &
  REL=$!; until grep -q ready $O/relay_$PORT.log; do sleep 3; kill -0 $REL 2>/dev/null || { cat $O/relay_$PORT.log; exit 1; }; done; cat $O/relay_$PORT.log
  for t in $CELLS; do [ -s $O/tv_t$t.json ] && continue
    DD_REPLAY=/SSD/dl_imp_vla/e59p3/dd_tv.json bash /SSD/dl_imp_vla/e59p3/p3_rr.sh --policy remote --rport $PORT --suite libero_spatial --v 0 --E 12 --d 24 --dauto 1 --mode sync --task $t --eps 1 --seed 5000 --init0 0 --trace 1 --out $O/tv_t$t.json > $O/tv_t$t.log 2>&1
  done; kill $REL
else
  for t in $CELLS; do [ -s $O/ours_t$t.json ] && continue
    DD_REPLAY=/SSD/dl_imp_vla/e59p3/dd_ours.json bash /SSD/dl_imp_vla/e59p3/p3_rr.sh --policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --dauto 1 --task $t --eps 1 --seed 5000 --init0 0 --dev cuda:$GPU --trace 1 --out $O/ours_t$t.json > $O/ours_t$t.log 2>&1
  done
fi
echo "DONE $(date +%s)"
