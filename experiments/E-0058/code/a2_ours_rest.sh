#!/bin/bash
# Part A step 2, tasks 4 6 7 8 9 of a2_ours.sh (its `wait` also waited for the server, so the second batch of 5 never started). Same arguments; waits for the job pids only.
GP=${1:?gpu}; O=${2:?out}; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E/code; mkdir -p $O; . $C/env.sh; PORT=$((10600+10*GP+5))
export E38_GL=$GP CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /tmp; setsid $PY -W ignore $C/serve_tv43.py rel $PORT cuda:$GP > $O/srv_rel2.log 2>&1 < /dev/null & SP=$!
trap 'kill $SP 2>/dev/null' EXIT
for i in $(seq 120); do grep -q '^ready' $O/srv_rel2.log && break; sleep 5; done; grep -q '^ready' $O/srv_rel2.log || { echo "server not ready"; exit 1; }
P=""; for t in 4 6 7 8 9; do
  bash $C/run_job.sh --policy remote --rport $PORT --rck rel@gpu --d 0 --mode sync --E 12 --arm TV0 --cond plain --suite libero_spatial --task $t --eps 2 --init0 0 --seed $((58000+100*t)) --nfe 4 --v 0 --wallcap 220 --dev cuda:$GP --out $O/TV0_t${t}.json > $O/TV0_t${t}.log 2>&1 < /dev/null & P="$P $!"; done; wait $P; echo done
