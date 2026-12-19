#!/bin/bash
# E-0059 p7 part 5, fixtures only (rerun of the fixture half of p7_part5_job.sh whose env tokens were passed wrongly): stub policy on a used cell (task 15, init 0), 4 success points x 2 loops. usage: p7_part5_fx.sh OUTDIR
O=$(realpath -m $1); mkdir -p $O; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059; C=$E/code; export P7_HARNESS=rt_eval_p7v2.py
python3 - <<PY || exit 3
import json; c=json.load(open('$E/results/cells_d1.json')); assert not any(x['task']==15 for k in ('panel210','half140','dev70') for x in c[k]),'task 15 is a listed cell'; print('task 15 is not in panel210 / half140 / dev70')
PY
CELL="--suite libero_spatial --v 0 --task 15 --eps 1 --seed 5000 --init0 0 --dev cuda:0 --trace 1"
{ for F in 279 280 281 0; do
  echo "$O/fx_async_$F.log P4_FORCE_ACT=$F,STUB_MS=60 --policy stub --dauto 1 --E 8 --d 2 --mode async --nfe 4 $CELL --out $O/fx_async_$F.json"
  echo "$O/fx_sync_$F.log P4_FORCE_ACT=$F,STUB_MS=1200 --policy stub --dauto 1 --E 12 --d 24 --mode sync $CELL --out $O/fx_sync_$F.json"
done; } > $O/fx_list.txt
cat $O/fx_list.txt | xargs -P 4 -L 1 bash -c 'bash '$C'/p7_run2.sh $0 $1 "${@:2}"'
echo "fixtures done $(date +%s)"
