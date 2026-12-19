#!/bin/bash
# E-0059 p9 part 3: one GPU lane of the simulation screen, run inside the image (Slurm: cluster/job.sbatch) or the gs09 container. Episodes of this lane run NPAR at a time (workers), each worker with its own rival relay.
# usage: p9_lane.sh JOBS_TXT LANE OUTDIR NPAR DELAYS_OURS DELAYS_RIVAL   (env CODE = code dir; JOBS_TXT lines: "lane arm task init family")
# One fresh process per episode: --eps 1 --seed 5000 --init0 INIT; ours = host replay of the board head (t2_ours_para_t.pt), flow noise by noise_rule.py, delays from the R4 table (DD_REPLAY); rival = recovered TurboVLA through the relay, delays from the R4 table.
# Never run on a panel210 cell: the guard below stops on any cell of panel210 / half140.
JOBS=$(realpath $1); LANE=$2; O=$(realpath -m $3); NPAR=${4:-4}; DO=$(realpath $5); DR=$(realpath $6); C=${CODE:-/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code}; E=$(dirname $C); mkdir -p $O; GPU=${CUDA_VISIBLE_DEVICES:-0}
python3 - "$JOBS" "$LANE" "$E/results/cells_d1.json" <<'PY' || exit 3
import sys,json; c=json.load(open(sys.argv[3])); bad={(x['task'],x['init']) for k in ('panel210','half140') for x in c[k]}
for l in open(sys.argv[1]):
    z=l.split()
    if z[0]==sys.argv[2] and (int(z[2]),int(z[3])) in bad: print('REFUSED: panel cell',l); sys.exit(1)
print('guard ok: lane',sys.argv[2],'has no panel210 / half140 cell')
PY
awk -v L=$LANE '$1==L' $JOBS > $O/lane_jobs.txt; N=$(wc -l < $O/lane_jobs.txt); echo "lane $LANE: $N episodes, NPAR=$NPAR, GPU=$GPU host $(hostname) start $(date +%s)"
PB=$((21000 + (${SLURM_JOB_ID:-0}%900)*20 + LANE*5)); RELAYS=""
worker(){ w=$1; port=$((PB+w)); awk -v n=$NPAR -v w=$w '(NR-1)%n==w' $O/lane_jobs.txt > $O/w$w.txt; [ -s $O/w$w.txt ] || return 0
  if grep -q " rival " $O/w$w.txt; then
    ( . /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; cd /tmp; exec env CUDA_VISIBLE_DEVICES=$GPU /SSD/dl_imp_vla/env/bin/python -W ignore $C/p3_relay.py $port > $O/relay_w$w.log 2>&1 ) & RP=$!
    for i in $(seq 1 200); do grep -q "^ready" $O/relay_w$w.log 2>/dev/null && break; kill -0 $RP 2>/dev/null || { echo "relay w$w died"; return 1; }; sleep 3; done
    grep -q "^ready" $O/relay_w$w.log || { echo "relay w$w not ready"; kill $RP; return 1; }
  fi
  while read -r ln arm task init fam; do
    tag=${arm}_${task}_${init}; s=$(date +%s.%N)
    CELL="--suite libero_spatial --v 0 --task $task --eps 1 --seed 5000 --init0 $init --dev cuda:0 --trace 1 --out $O/$tag.json"
    if [ $arm = ours ]; then DD_REPLAY=$DO CODE=$C bash $C/p9_rr.sh --policy sp --ckpt t2_ours_para_t.pt --p7_noise 1 --dauto 1 --E 8 --d 2 --mode async --nfe 4 $CELL > $O/$tag.log 2>&1; rc=$?
    else DD_REPLAY=$DR CODE=$C bash $C/p9_rr.sh --policy remote --rport $port --dauto 1 --E 12 --d 24 --mode sync $CELL > $O/$tag.log 2>&1; rc=$?; fi
    e=$(date +%s.%N); echo "EPISODE $tag lane=$LANE worker=$w rc=$rc start=$s end=$e wall=$(awk "BEGIN{print $e - $s}")" >> $O/runs.txt
  done < $O/w$w.txt
  [ -n "$RP" ] && kill $RP 2>/dev/null; return 0; }
( while sleep 20; do echo "$(date +%s) $(nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader 2>/dev/null | head -1) load $(cut -d' ' -f1 /proc/loadavg)" >> $O/gpu.txt; done ) & MON=$!
PIDS=""; for w in $(seq 0 $((NPAR-1))); do worker $w & PIDS="$PIDS $!"; done; rc=0; for p in $PIDS; do wait $p || rc=1; done; kill $MON 2>/dev/null
n=$(grep -c "^EPISODE" $O/runs.txt 2>/dev/null); bad=$(grep -c "rc=[1-9]" $O/runs.txt 2>/dev/null); echo "lane $LANE done: $n/$N episodes, nonzero rc: $bad, end $(date +%s)"; [ "$n" = "$N" ] && [ "$bad" = 0 ] && exit $rc || exit 1
