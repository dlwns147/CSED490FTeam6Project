#!/bin/bash
# E-0059 p8 part 3 (harness v2, tag p8-v2): rerun of the hold fixture, the ones that depend on it, and one tick-boundary run per loop. usage: p8_fx2.sh OUTDIR
O=$(realpath -m $1); mkdir -p $O; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059; C=$E/code; export P7_HARNESS=rt_eval_p8v2.py
CELL="--suite libero_spatial --v 0 --task 15 --eps 1 --seed 5000 --init0 0 --dev cuda:0 --trace 1"
AS="--policy stub --dauto 1 --E 8 --d 2 --mode async --nfe 4"; SY="--policy stub --dauto 1 --E 12 --d 24 --mode sync"
{ echo "$O/fx_sync_hold46.log P8_FORCE_TICK=46,STUB_MS=1200 $SY $CELL --out $O/fx_sync_hold46.json"
  echo "$O/fx_sync_act38.log P8_FORCE_TICK=30,STUB_MS=1200 $SY $CELL --out $O/fx_sync_act30.json"
  echo "$O/fx_async_t280.log P8_FORCE_TICK=280,STUB_MS=60 $AS $CELL --out $O/fx_async_t280.json"
  echo "$O/fx_async_late.log P4_FORCE_ACT=279,STUB_MS=60,STUB_LATE=3:1500 $AS $CELL --out $O/fx_async_late.json"
  echo "$O/fx_async_hold_late.log P8_FORCE_TICK=40,STUB_MS=60,STUB_LATE=3:1500 $AS $CELL --out $O/fx_async_holdlate.json"
} > $O/fx_list.txt
cat $O/fx_list.txt | xargs -P 5 -L 1 bash -c 'bash '$C'/p7_run2.sh $0 $1 "${@:2}"'
echo "fixtures done $(date +%s)"
