#!/bin/bash
# E-0058 p6 Part 1, run 3 = two UNSEEDED default direct starts (empty compile cache of their own, nothing else changed) to see whether the p5 spread between default starts appears on this node; diagnostic, no rule. Output OUTROOT/v3/<tag>.
# (run 2 header:) E-0058 p6 Part 1, run 2 (repaired starts only, cache path fixed). The first run (p6_job.sh) gave every start its own cache directory; the compile options (XLA autotune cache dir) are part of JAX's cache key, so no executable was loaded (0 hits, 20 misses). Here every repaired start uses the REFERENCE's cache path, restored from ref_cache_saved (a pristine copy made after the reference start). Output of the starts: OUTROOT/v2/<tag>.
# (first run:) the five starts, one after another, on the GPU of this Slurm job (inside the actquant image via cluster/job.sbatch). Usage: p6_job.sh OUTROOT
# Order: ref (first official direct start, empty compile cache) -> D1 -> D2 (direct, cache copy of ref) -> S1 -> S2 (served, cache copy of ref). Each start: [smoke] then the two fixed-delay traces (task 8 init 47, task 9 init 10), d = 4 steps, async, E = 5, plate 10 cm/s, stage runner.
# Every start's attempt is appended to attempts.jsonl BEFORE any output is looked at (rule 2).
O=${1:?}; W=/SSD/dl_imp_vla/work/E-0058; PRJ=/NAS/SJ/POSTECH/dl_imp/project; E58=$PRJ/experiments/E-0058; E43=$PRJ/experiments/E-0043; mkdir -p $O; PORT=${PORT:-10931}
echo "node $(hostname) $(date -Is) cuda=$CUDA_VISIBLE_DEVICES"; nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv,noheader
start() {  # start MODE TAG CACHEFROM
  local MODE=$1 TAG=$2 CF=$3; local D=$O/v3/$TAG; mkdir -p $D; local C=$D/cache; mkdir -p $C
  echo "{\"attempt\": \"$TAG\", \"mode\": \"$MODE\", \"cache_from\": \"$CF\", \"at\": \"$(date -Is)\", \"load\": \"$(cut -d' ' -f1-3 /proc/loadavg)\", \"cache_path\": \"$C\", \"cache_files\": $(ls $C | wc -l)}" >> $O/attempts_v3.jsonl
  (cd /tmp; exec $W/openpi_venv/bin/python $E58/code/p6_start.py $MODE $TAG $D $C $PORT > $D/start.log 2>&1) & SP=$!
  for k in $(seq 400); do grep -q "^ready" $D/start.log 2>/dev/null && break; kill -0 $SP 2>/dev/null || break; sleep 2; done
  grep -q "^ready" $D/start.log || { echo "START $TAG FAILED"; tail -5 $D/start.log; echo "{\"attempt_end\": \"$TAG\", \"ok\": false}" >> $O/attempts_v3.jsonl; return 1; }
  [ $MODE = served ] && (cd /tmp; $W/openpi_venv/bin/python $E58/code/p6_client.py $PORT > $D/client.log 2>&1)
  ( . $E43/code/env.sh; export E38_GL=0 PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$E58/code:$E43/code:$PYTHONPATH OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs  # env.sh (renv.sh) replaces it; job.sbatch's --nv libs must stay
    $PY -c 'import torch,sys; sys.exit(0 if torch.cuda.is_available() else 3)' || { echo "torch has no GPU in the trace environment"; exit 3; }
    cd /tmp; for c in 8:47:47 9:10:10; do IFS=: read t lo I <<< "$c"; n=$D/trace_t${t}_i${lo}
      $PY -W ignore $E58/code/rt_eval_p6.py --policy remote --rport $PORT --rck openpi@gpu --d 4 --mode async --E 5 --arm OPENPI --cond mov --suite libero_spatial --task $t --eps 1 --m_inits $I --seed $((43000+100*t+lo)) --init0 $lo --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges $E58/results/probes/p4_data/ranges_p4.json --tau 1 --v 10 --wallcap 1320 --trace 1 --mtrace 1 --dev cuda:0 --out $n.json > $n.log 2>&1 < /dev/null; rcx=$?; echo "trace $TAG t$t i$lo rc $rcx"; [ $rcx = 0 ] || exit $rcx; done ) || { echo "{\"attempt_end\": \"$TAG\", \"ok\": false, \"why\": \"trace failed\"}" >> $O/attempts_v3.jsonl; kill $SP; return 1; }
  $W/openpi_venv/bin/python - <<PY
import socket, struct, pickle
s = socket.create_connection(('127.0.0.1', $PORT)); b = pickle.dumps(dict(quit=1)); s.sendall(struct.pack('!I', len(b)) + b); s.recv(4)
PY
  wait $SP; echo "{\"attempt_end\": \"$TAG\", \"ok\": true, \"at\": \"$(date -Is)\", \"load\": \"$(cut -d' ' -f1-3 /proc/loadavg)\"}" >> $O/attempts_v3.jsonl; echo "done $TAG $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)"
}
for t in "direct U1" "direct U2"; do set -- $t; start $1 $2 ref || echo "start $2 failed"; done
echo ALLDONE
