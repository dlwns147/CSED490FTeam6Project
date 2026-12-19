#!/bin/bash
# E-0059 p2 part 1 (runs inside the gs09 dlimp container): 10 recorded cells x {adapted TurboVLA via local-ONNX relay at board-measured times, our head in use in simulation}. GPU: $GPU (gs09 index, released by E-0058).
s=$(date +%s); echo "START $s $(hostname) GPUS=$GPU"
O=/SSD/dl_imp_vla/e59p2/out; mkdir -p $O; CELLS="$1"; PORT=9961
cd /tmp; CUDA_VISIBLE_DEVICES= P2_LOG=$O/relay_ms.log setsid /SSD/dl_imp_vla/env/bin/python -W ignore /SSD/dl_imp_vla/e59p2/p2_relay.py $PORT 0 > $O/relay.log 2>&1 &
REL=$!; until grep -q ready $O/relay.log; do sleep 3; done
for t in $CELLS; do
  /SSD/dl_imp_vla/rt_run_plus.sh --policy remote --rport $PORT --suite libero_spatial --v 0 --E 12 --d 24 --dauto 1 --mode sync --task $t --eps 1 --seed 5000 --init0 0 --trace 1 --out $O/tv_t$t.json > $O/tv_t$t.log 2>&1
done
kill $REL
for t in $CELLS; do
  /SSD/dl_imp_vla/rt_run_plus.sh --policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task $t --eps 1 --seed 5000 --init0 0 --dev cuda:$GPU --trace 1 --out $O/ours_t$t.json > $O/ours_t$t.log 2>&1
done
e=$(date +%s); echo "EXIT 0 $e"
