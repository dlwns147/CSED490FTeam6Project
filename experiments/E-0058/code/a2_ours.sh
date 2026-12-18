#!/bin/bash
# Part A step 2: our runner (E-0043's rt_eval_e43.py, unchanged) with the released TurboVLA at zero delay, plain Spatial, the same units as the released run: task 5 inits 0-9, other tasks inits 0-1; step cap 220.
# Usage: a2_ours.sh GPU OUTDIR   (one TV server on GPU, jobs 5 at a time)
GP=${1:?gpu}; O=${2:?out}; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E/code; mkdir -p $O; . $C/env.sh; PORT=$((10600+10*GP))
export E38_GL=$GP CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /tmp; setsid $PY -W ignore $C/serve_tv43.py rel $PORT cuda:$GP > $O/srv_rel.log 2>&1 < /dev/null & SP=$!
trap 'kill $SP 2>/dev/null' EXIT
for i in $(seq 120); do grep -q '^ready' $O/srv_rel.log && break; sleep 5; done; grep -q '^ready' $O/srv_rel.log || { echo "server not ready"; exit 1; }
n=0; for t in 5 0 1 2 3 4 6 7 8 9; do eps=2; [ $t = 5 ] && eps=10
  bash $C/run_job.sh --policy remote --rport $PORT --rck rel@gpu --d 0 --mode sync --E 12 --arm TV0 --cond plain --suite libero_spatial --task $t --eps $eps --init0 0 --seed $((58000+100*t)) --nfe 4 --v 0 --wallcap 220 --dev cuda:$GP --out $O/TV0_t${t}.json > $O/TV0_t${t}.log 2>&1 < /dev/null &
  n=$((n+1)); [ $((n%5)) = 0 ] && wait; done; wait; echo done
