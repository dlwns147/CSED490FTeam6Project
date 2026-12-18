#!/bin/bash
# Part B: pi0.5 (LeRobot checkpoint through serve_pi05_43.py) on plain Spatial, 5 episodes per task (init states 0-4), step cap 220, our runner unchanged. Usage: b_clean.sh GPU PORT TAG "ARGS" OUTDIR
GP=$1; PORT=$2; TAG=$3; AR=$4; O=$5; mkdir -p $O; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code; export E38_GL=$GP; n=0
for t in 0 1 2 3 4 5 6 7 8 9; do
  bash $C/run_job.sh --policy remote --rport $PORT $AR --arm $TAG --cond plain --suite libero_spatial --task $t --eps 5 --init0 0 --seed $((58500+100*t)) --nfe 4 --v 0 --wallcap 220 --dev cuda:$GP --out $O/${TAG}_t$t.json > $O/${TAG}_t$t.log 2>&1 < /dev/null &
  n=$((n+1)); [ $((n%5)) = 0 ] && wait; done; wait; echo done
