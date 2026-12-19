#!/bin/bash
# E-0059 p8 part 3: harness fixtures (rt_eval_p8.py, stub policy) on the used cell task 15 init 0 (never a listed cell). usage: p8_fx.sh OUTDIR
O=$(realpath -m $1); mkdir -p $O; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059; C=$E/code; export P7_HARNESS=rt_eval_p8.py
python3 - <<PY || exit 3
import json; c=json.load(open('$E/results/cells_d1.json')); assert not any(x['task']==15 for k in ('panel210','half140','dev70') for x in c[k]),'task 15 is a listed cell'; print('task 15 is not in panel210 / half140 / dev70')
PY
CELL="--suite libero_spatial --v 0 --task 15 --eps 1 --seed 5000 --init0 0 --dev cuda:0 --trace 1"
AS="--policy stub --dauto 1 --E 8 --d 2 --mode async --nfe 4"; SY="--policy stub --dauto 1 --E 12 --d 24 --mode sync"
{ for F in 279 280 281; do
  echo "$O/fx_async_t$F.log P8_FORCE_TICK=$F,STUB_MS=60 $AS $CELL --out $O/fx_async_t$F.json"
  echo "$O/fx_sync_t$F.log P8_FORCE_TICK=$F,STUB_MS=1200 $SY $CELL --out $O/fx_sync_t$F.json"
done
  echo "$O/fx_async_none.log STUB_MS=60 $AS $CELL --out $O/fx_async_none.json"
  echo "$O/fx_sync_none.log STUB_MS=1200 $SY $CELL --out $O/fx_sync_none.json"
  echo "$O/fx_sync_hold46.log P8_FORCE_TICK=46,STUB_MS=1200 $SY $CELL --out $O/fx_sync_hold46.json"
  echo "$O/fx_async_late.log P4_FORCE_ACT=279,STUB_MS=60,STUB_LATE=3:1500 $AS $CELL --out $O/fx_async_late.json"
  echo "$O/fx_async_abort.log STUB_MS=60 $AS $CELL --wallcap 40 --out $O/fx_async_abort.json"
} > $O/fx_list.txt
cat $O/fx_list.txt | xargs -P 4 -L 1 bash -c 'bash '$C'/p7_run2.sh $0 $1 "${@:2}"'
echo "fixtures done $(date +%s)"
