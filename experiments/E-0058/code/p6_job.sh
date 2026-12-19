#!/bin/bash
# E-0058 p6 Part 1: the five starts, one after another, on the GPU of this Slurm job (inside the actquant image via cluster/job.sbatch). Usage: p6_job.sh OUTROOT
# Order: ref (first official direct start, empty compile cache) -> D1 -> D2 (direct, cache copy of ref) -> S1 -> S2 (served, cache copy of ref). Each start: [smoke] then the two fixed-delay traces (task 8 init 47, task 9 init 10), d = 4 steps, async, E = 5, plate 10 cm/s, stage runner.
# Every start's attempt is appended to attempts.jsonl BEFORE any output is looked at (rule 2).
O=${1:?}; W=/SSD/dl_imp_vla/work/E-0058; PRJ=/NAS/SJ/POSTECH/dl_imp/project; E58=$PRJ/experiments/E-0058; E43=$PRJ/experiments/E-0043; mkdir -p $O; PORT=${PORT:-10931}
echo "node $(hostname) $(date -Is) cuda=$CUDA_VISIBLE_DEVICES"; nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv,noheader
start() {  # start MODE TAG CACHEFROM
  local MODE=$1 TAG=$2 CF=$3; local D=$O/$TAG; mkdir -p $D
  [ -n "$CF" ] && { rm -rf $D/cache; cp -a $O/$CF/cache $D/cache; } || mkdir -p $D/cache
  echo "{\"attempt\": \"$TAG\", \"mode\": \"$MODE\", \"cache_from\": \"$CF\", \"at\": \"$(date -Is)\", \"load\": \"$(cut -d' ' -f1-3 /proc/loadavg)\", \"cache_files\": $(ls $D/cache | wc -l)}" >> $O/attempts.jsonl
  (cd /tmp; exec $W/openpi_venv/bin/python $E58/code/p6_start.py $MODE $TAG $D $D/cache $PORT > $D/start.log 2>&1) & SP=$!
  for k in $(seq 400); do grep -q "^ready" $D/start.log 2>/dev/null && break; kill -0 $SP 2>/dev/null || break; sleep 2; done
  grep -q "^ready" $D/start.log || { echo "START $TAG FAILED"; tail -5 $D/start.log; echo "{\"attempt_end\": \"$TAG\", \"ok\": false}" >> $O/attempts.jsonl; return 1; }
  [ $MODE = served ] && (cd /tmp; $W/openpi_venv/bin/python $E58/code/p6_client.py $PORT > $D/client.log 2>&1)
  ( . $E43/code/env.sh; export E38_GL=0 PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$E58/code:$E43/code:$PYTHONPATH OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs  # env.sh (renv.sh) replaces it; job.sbatch's --nv libs must stay
    $PY -c 'import torch,sys; sys.exit(0 if torch.cuda.is_available() else 3)' || { echo "torch has no GPU in the trace environment"; exit 3; }
    cd /tmp; for c in 8:47:47 9:10:10; do IFS=: read t lo I <<< "$c"; n=$D/trace_t${t}_i${lo}
      $PY -W ignore $E58/code/rt_eval_p6.py --policy remote --rport $PORT --rck openpi@gpu --d 4 --mode async --E 5 --arm OPENPI --cond mov --suite libero_spatial --task $t --eps 1 --m_inits $I --seed $((43000+100*t+lo)) --init0 $lo --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges $E58/results/probes/p4_data/ranges_p4.json --tau 1 --v 10 --wallcap 1320 --trace 1 --mtrace 1 --dev cuda:0 --out $n.json > $n.log 2>&1 < /dev/null; rcx=$?; echo "trace $TAG t$t i$lo rc $rcx"; [ $rcx = 0 ] || exit $rcx; done ) || { echo "{\"attempt_end\": \"$TAG\", \"ok\": false, \"why\": \"trace failed\"}" >> $O/attempts.jsonl; kill $SP; return 1; }
  $W/openpi_venv/bin/python - <<PY
import socket, struct, pickle
s = socket.create_connection(('127.0.0.1', $PORT)); b = pickle.dumps(dict(quit=1)); s.sendall(struct.pack('!I', len(b)) + b); s.recv(4)
PY
  wait $SP; echo "{\"attempt_end\": \"$TAG\", \"ok\": true, \"at\": \"$(date -Is)\", \"load\": \"$(cut -d' ' -f1-3 /proc/loadavg)\"}" >> $O/attempts.jsonl; echo "done $TAG $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)"
}
start direct ref "" || exit 1
for t in "direct D1" "direct D2" "served S1" "served S2"; do set -- $t; start $1 $2 ref || echo "start $2 failed"; done
echo ALLDONE
