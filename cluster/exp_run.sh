#!/bin/bash
# Container half of exp.sbatch: runs one experiment's job list on the GPUs of this Slurm job.   exp_run.sh <E> <NAME> [gen_jobs.py arguments]
# The experiment's launch.sh is not used (it names GPUs, CPU numbers and the host); its checks are repeated here, then its own gen_jobs.py and
# pool.py (E-0042) or run_stage.sh (E-0043) run unchanged. Same command = resume. Another experiment needs a block in "adapters" below.
# Exit: 0 all done · 2 bad call or refused · 3 GPU mapping, GPU not free or no CUDA · 4 GPU lost · 5 jobs failed twice · 6 outputs missing · 75 stopped before the
# time limit, run again. Start and end lines go to the experiment's jobs.jsonl: host = submitting host (what scripts/watch.py compares), node = compute node.
# EXP_K clients per GPU (default: chosen below); EXP_FORCE=1 accepts changed code or a run still open elsewhere.
# Tests only: EXP_DIR experiment folder, EXP_WORK output root, EXP_JSONL records file, EXP_PY python for the CUDA check.
E=$1; N=$2; shift 2; [ -n "$E" ] && [[ "$N" =~ ^[A-Za-z0-9_.]+$ ]] || { echo "usage: exp_run.sh <E> <NAME> [gen_jobs arguments]; NAME: letters, digits, _ ."; exit 2; }
cd "$(dirname "$0")/.." || exit 2; X=${EXP_DIR:-$PWD/experiments/$E}; W=${EXP_WORK:-/SSD/dl_imp_vla/work/$E}/out; O=$W/$N; R=${EXP_JSONL:-$X/jobs.jsonl}
J=${SLURM_JOB_ID:?not inside a Slurm job}; NODE=${EXP_NODE:-$(hostname -s)}; STOP=${EXP_STOP:-/SSD/dl_imp_vla/work/.stop-$J}; export PYTHONDONTWRITEBYTECODE=1
die() { echo "EXIT $1: $2"; exit $1; }
[ -d "$X/code" ] || die 2 "no $X/code"

# --- adapters: guard (the checks of launch.sh), rev (its code hash), gen (writes $W/$N.jobs), run (starts the workers; GPUs "0,1", K), done/total counts
locked() { [ -s $X/prereg.lock ] && grep -q "$(sha256sum < $X/prereg.md | cut -d' ' -f1)" $X/prereg.lock || die 2 "full: no prereg.lock that matches prereg.md"; }
case $E in
E-0042) RATE=125 MEMC=6 MEMG=2 KMAX=5 LOCK=$N       # RATE: CPUs x100 a client; MEMC: GB a client; MEMG: GB a GPU besides; KMAX: the value used on gs09
  guard() { if [ $N = full ]; then [ $# = 0 ] || die 2 "the full run takes no arguments"; locked; [ ! -e $X/results/finalize.done ] || die 2 "already finalized"
    else [[ "$*" == *--inits* && "$*" == *--seed* ]] || die 2 "a run other than full needs --inits and --seed"
      [[ "$*" =~ --inits[=\ ]([0-9]+,)*[01](,|\ |$) || "$*" =~ --seed[=\ ]500[01]($|\ ) ]] && die 2 "inits 0, 1 and seeds 5000, 5001 are registered: full run only"; fi; return 0; }
  rev() { (cd $X/code && sha256sum env.sh run_py.sh run_cell.py scene.py policy.py phases.py panel.json gen_jobs.py; echo "$@") | sha256sum | cut -c1-16; }
  gen() { python3 $X/code/gen_jobs.py $W/$N.jobs --out-dir $O "$@"; }
  run() { exec python3 $X/code/pool.py $W/$N.jobs $1 $2; }
  total() { python3 -c "
import sys; f=lambda w,k: len(w[w.index(k)+1].split(',')); print(sum(f(l.split(),'--inits')*f(l.split(),'--arms') for l in open(sys.argv[1]) if l.strip()))" $W/$N.jobs; }
  have() { ls $O/*.json 2>/dev/null | wc -l; }; UNIT=episodes;;
E-0043) RATE=115 MEMC=4 MEMG=20 LOCK=_stageS         # one server set and one pid file per experiment: never two runs at once
  KMAX=$(python3 -c "import json;print(json.load(open('$X/results/config.json'))['clients_per_gpu'])") || die 2 "no results/config.json"
  guard() { if [ $N = full ]; then [ $# = 0 ] || die 2 "the full run takes no arguments"; locked; [ ! -e $X/results/per_unit.jsonl ] || die 2 "already finalized"
    else [[ "$*" == *"--dry 1"* || "$*" == *"--pilot 1"* ]] || die 2 "only full may use the registered units; add --dry 1"; fi; return 0; }
  rev() { (cd $X/../.. && e=${X#$PWD/} && { find $e/code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum; sha256sum $e/results/{units,ranges,config,tv_pi_ms}.json; echo "$@"; }) | sha256sum | cut -c1-16; }
  gen() { python3 $X/code/gen_jobs.py $O "$@"; }
  run() { exec bash $X/code/run_stage.sh $N $1 $2; }
  total() { grep -c . $W/$N.jobs; }
  have() { while read -r l; do o=${l##*--out }; [ -s "$o" ] && echo x; done < $W/$N.jobs | wc -l; }; UNIT=jobs;;
*) die 2 "no adapter for $E in cluster/exp_run.sh";;
esac

# --- GPUs: the experiments unset CUDA_VISIBLE_DEVICES and address GPUs by number, so the numbers must be right in a process that sees every GPU it may open.
# Slurm hides the other GPUs (device cgroup): numbers 0..n-1. It does not: the numbers Slurm gave. Order as in nvidia-smi.
export CUDA_DEVICE_ORDER=PCI_BUS_ID; CV=${CUDA_VISIBLE_DEVICES:-$SLURM_JOB_GPUS}; n=$(echo "$CV" | tr ',' '\n' | grep -c .); seen=$(nvidia-smi --query-gpu=index --format=csv,noheader | grep -c .)
[ "$n" -ge 1 ] && [ "$n" -le 4 ] || die 3 "$n GPUs granted (CUDA_VISIBLE_DEVICES='$CV')"
if [ "$seen" = "$n" ]; then G=$(seq -s, 0 $((n-1))); elif [[ "$CV" =~ ^[0-9]+(,[0-9]+)*$ ]]; then G=$CV; else G=$(for u in ${CV//,/ }; do nvidia-smi -i "$u" --query-gpu=index --format=csv,noheader; done | paste -sd,); fi
[ "$(echo "$G" | tr ',' '\n' | grep -c '^[0-9][0-9]*$')" = "$n" ] || die 3 "cannot map GPUs '$CV' ($seen visible)"
for g in ${G//,/ }; do u=$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits); [[ "$u" =~ ^[0-9]+$ ]] || die 3 "GPU $g does not answer"; [ "$u" -lt 1500 ] || die 3 "GPU $g already holds $u MiB: not ours, or a leftover"; done
GT=$(nvidia-smi -i ${G%%,*} --query-gpu=name --format=csv,noheader | sed 's/NVIDIA //;s/GeForce //')

# --- clients per GPU: what the granted CPUs and memory carry, at most what was used on gs09
c=$(python3 -c 'import os;print(len(os.sched_getaffinity(0)))'); s=${SLURM_CPUS_PER_TASK:-${SLURM_CPUS_ON_NODE:-$c}}; [ "$s" -lt "$c" ] && c=$s
K=$((c*100/(n*RATE))); m=${SLURM_MEM_PER_NODE:-0}; if [ "$m" -gt 0 ]; then k=$(( (m/1024/n-MEMG)/MEMC )); [ $k -lt $K ] && K=$k; fi; [ $K -gt $KMAX ] && K=$KMAX; [ $K -lt 1 ] && K=1; K=${EXP_K:-$K}
echo "plan: $E $N job $J node $NODE gpus $G ($GT, $seen visible) cpus $c mem ${m} MB clients/gpu $K"
guard "$@"
[ "$EXP_DRY" = 1 ] && exit 0   # print the plan only

# --- E-0043-type NVIDIA EGL folder (work/<E>/gl_nv): on gs09 a copy of that host's driver 535.309.01; here links to this node's own driver libraries
if [ -d /.singularity.d/libs ] && grep -q gl_nv $X/code/env.sh; then D=/SSD/dl_imp_vla/work/$E/gl_nv; mkdir -p $D/lib $D/vendor
  for f in /.singularity.d/libs/lib{EGL_nvidia,GLESv2_nvidia,GLX_nvidia,nvidia-}*; do [ -e "$f" ] && ln -sfn "$f" $D/lib/; done
  echo "{\"file_format_version\":\"1.0.0\",\"ICD\":{\"library_path\":\"$D/lib/libEGL_nvidia.so.0\"}}" > $D/vendor/10_nvidia.json
  [ -e $D/lib/libEGL_nvidia.so.0 ] || die 3 "no libEGL_nvidia.so.0 in /.singularity.d/libs on $NODE: NVIDIA rendering is not possible here"; fi
bash -c ". /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; exec ${EXP_PY:-/SSD/dl_imp_vla/env/bin/python} -c 'import torch,sys; sys.exit(not (torch.cuda.is_available() and torch.cuda.device_count()==$seen))'" || die 3 "torch does not see the $seen GPUs in the experiment's environment"

# --- one run at a time on this output folder, across nodes: a lock with a heartbeat; a dead job's lock is taken over after 3 minutes (at once by the same job id)
mkdir -p $O; L=$W/.lock-$LOCK; i=0
until mkdir $L 2>/dev/null; do read -r lj ln lp lt < $L/owner 2>/dev/null; [ "$lj" = "$J" ] && break; [ $(( $(date +%s) - ${lt:-0} )) -gt 180 ] && [ $i -gt 0 ] && break
  i=$((i+1)); [ $i -gt 20 ] && die 2 "job $lj on $ln is running this ($L)"; echo "waiting for the lock of job $lj on $ln"; sleep 15; lt=; done
beat() { echo "$J $NODE $$ $(date +%s)" > $L/.o.$J && mv -f $L/.o.$J $L/owner; }; beat
(while sleep 30; do kill -0 $$ 2>/dev/null || exit; beat; done) & HB=$!
quit() { kill $HB 2>/dev/null; rm -rf $L; exit $1; }

H=$(rev "$@"); if [ -f $O/CODE_REV ] && [ "$(cat $O/CODE_REV)" != "$H" ] && [ "$EXP_FORCE" != 1 ]; then echo "EXIT 2: code or arguments changed since the first start ($(cat $O/CODE_REV) -> $H): use another NAME"; quit 2; fi
gen "$@" || { echo "EXIT 2: gen_jobs.py failed"; quit 2; }

# --- records: closes this run's earlier Slurm lines that have no end (killed job), refuses a run open on another machine, adds the start line
RID=$(python3 - "$R" "$E-$N" "$J" "$NODE" "$G" "$GT" "$K" "$c" "$H" "cluster/exp.sbatch $E $N $*" "$W/$N.log" "${EXP_FORCE:-0}" <<'P'
import sys, json, os, re, time
R, base, J, node, G, gt, K, cpus, rev, cmd, log, force = sys.argv[1:]; now = int(time.time()); L = []
if os.path.exists(R):
    for l in open(R):
        try: L.append(json.loads(l))
        except ValueError: pass
mine = lambda x: re.fullmatch(re.escape(base) + r'(-r?\d+)?', x.get('run_id', '')); S = [x for x in L if mine(x) and 'where' in x]; ended = {x['run_id'] for x in L if x.get('event') == 'end'}; new = []
for x in S:
    if x['run_id'] in ended: continue
    if x.get('job_id'): new.append(dict(run_id=x['run_id'], event='end', rc=137, end=now, status='killed without an end line; closed by the next start', job_id=x['job_id'], host=x.get('host'), node=x.get('node')))
    elif force != '1': sys.exit(f"{x['run_id']} has no end line and ran on {x['where']}: check it there (EXP_FORCE=1 to go on)")
rid = base + (f'-r{len(S) + 1}' if S else '')
new.append(dict(run_id=rid, where='slurm ' + os.environ.get('SLURM_JOB_PARTITION', ''), job_id=J, host=os.environ.get('SLURM_SUBMIT_HOST') or node, node=node, restart=int(os.environ.get('SLURM_RESTART_COUNT') or 0), gpus=len(G.split(',')), gpu_ids=G, gpu_type=gt, clients_per_gpu=int(K), cpus=int(cpus), log=os.environ.get('EXP_LOG', log), cmd=cmd, code_rev=rev, status='running', start=now))
open(R, 'a').write(''.join(json.dumps(x) + '\n' for x in new)); print(rid)
P
) || { echo "EXIT 2: not started"; quit 2; }
[ -f $O/CODE_REV ] && [ "$EXP_FORCE" != 1 ] || echo $H > $O/CODE_REV
[ -f $W/$N.log ] && mv $W/$N.log $W/$N.log.$(date +%s); T=$(total); echo "start $RID: $(have) of $T $UNIT present, log $W/$N.log"

fin() { h=$(have); echo "EXIT $1 $(date +%s)" >> $W/$N.log
  python3 -c "import json,sys; a=sys.argv; open(a[1],'a').write(json.dumps(dict(run_id=a[2],event='end',rc=int(a[3]),end=int(a[4]),status=a[5],job_id=a[6],host=a[7],node=a[8]))+'\n')" "$R" $RID $1 $(date +%s) "EXIT $1, $h of $T $UNIT$2" $J "${SLURM_SUBMIT_HOST:-$NODE}" $NODE
  echo "EXIT $1: $h of $T $UNIT$2"; quit $1; }
(run $G $K) > $W/$N.log 2>&1 & P=$!; why=; trap 'why="; terminated"' TERM INT
while kill -0 $P 2>/dev/null; do [ -e "$STOP" ] && why="; stopped before the time limit"; [ -n "$why" ] && break; sleep 3 & wait $!; done
if [ -n "$why" ]; then kill -TERM $P 2>/dev/null; for i in $(seq 60); do kill -0 $P 2>/dev/null || break; sleep 1; done; kill -KILL $P 2>/dev/null
  wait $P; [ "$why" = "; terminated" ] && fin 143 "$why"; fin 75 "$why"; fi
wait $P; rc=$?; [ $rc = 0 ] && [ $(have) -lt $T ] && rc=6; tail -n 3 $W/$N.log; fin $rc
