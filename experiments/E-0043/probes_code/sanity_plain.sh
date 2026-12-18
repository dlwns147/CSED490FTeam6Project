#!/bin/bash
# E-0043 probe p1, check 2: 5 plain LIBERO-Spatial episodes (task t = 0..4, init 35+t, nothing moves, benchmark's own success flag) for OURS and TV (released checkpoint), each with its stage-S delay.
# Run inside dlimp from the project root: bash experiments/E-0043/probes_code/sanity_plain.sh GPU OUTDIR. Starts one released-TV server on GPU, runs the 10 jobs one after the other, stops the server.
GP=${1:?gpu}; O=${2:?out}; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E/code; mkdir -p $O; . $C/env.sh; PORT=$((10600+10*GP))
SB=$(python3 -c "import json;print(json.load(open('$E/results/units.json'))['seed_base'])")
export E38_GL=$GP CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /tmp; setsid $PY -W ignore $C/serve_tv43.py rel $PORT cuda:$GP > $O/srv_rel.log 2>&1 < /dev/null & SP=$!
trap 'kill $SP 2>/dev/null' EXIT
for i in $(seq 120); do grep -q '^ready' $O/srv_rel.log && break; sleep 5; done; grep -q '^ready' $O/srv_rel.log || { echo "server not ready"; exit 1; }
for t in 0 1 2 3 4; do i=$((35+t)); for arm in OURS TV; do
  if [ $arm = OURS ]; then A="--policy sp --ckpt t2_ours_para_t.pt --d 2 --mode async --E 8"; else A="--policy remote --rport $PORT --rck rel@gpu --d 24 --dauto 1 --dd_file $E/results/tv_pi_ms.json --mode sync --E 12"; fi
  bash $C/run_job.sh $A --arm $arm --cond plain --suite libero_spatial --task $t --eps 1 --m_inits $i --seed $((SB+100*t+i)) --init0 $i --nfe 4 --v 0 --wallcap 1320 --trace 1 --dev cuda:$GP --out $O/${arm}_plain_t${t}_i$i.json > $O/${arm}_plain_t${t}_i$i.log 2>&1 < /dev/null; echo "$arm t$t i$i rc $?"
done; done
