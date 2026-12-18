#!/bin/bash
# E-0043 stage S smoke (p4; p3 wrote the previous version), run from the project root in dlimp:   bash experiments/E-0043/code/smoke.sh [--from-dry]
# full: preflight -> dry5 (launch.sh dry5 --dry 1 --tasks 1,6: all 6 arms, 3 GPUs) -> finalize -> trace check against dry4 -> rescore.sh (fixtures + score.py on the dry5 rows, temporary copy with a valid lock) -> smoke_report.py -> score.py on results/smoke
# --from-dry: the same, without the simulation: the existing dry5 run in the work dir is finalized and checked (no GPU is used, no GPU check, no model call)
# Gate: the checks that establish the registered computation: inputs and runtime identity (analyze.py refuses a missing / non-CUDA identity), pairing, trace equality for the arms that repeat exactly (TV, TV7, TVX), fixtures (verdict, score, claim wording, hashes), score.py of the dry rows.
# OURS, TV0 and PI0 trace / outcome / success-time differences are REPORTED under the prereg's "Known repeatability" clause; they never fail the smoke and are never called a logging effect.
# The last printed line is "SMOKE STATUS: PASS" (exit 0) or "SMOKE STATUS: FAILED at <step>" (exit != 0).
E=experiments/E-0043; S=$E/results/smoke; W=/SSD/dl_imp_vla/work/E-0043/out; N=dry5; P=dry4; PY=/SSD/dl_imp_vla/env/bin/python; export PY; FROM=0; [ "$1" = --from-dry ] && FROM=1; mkdir -p $S; exec > >(tee $S/smoke.out) 2>&1
STEP=preflight; trap 'rc=$?; [ -f $S/sampler.pid ] && kill $(cat $S/sampler.pid) 2>/dev/null; rm -f $S/sampler.pid; if [ $rc = 0 ]; then echo "SMOKE STATUS: PASS (exit 0)"; else echo "SMOKE STATUS: FAILED at $STEP (exit $rc)"; fi' EXIT
echo "== preflight (from-dry=$FROM)"; for f in results/units.json results/ranges.json results/config.json results/tv_pi_ms.json results/tv_pi_ms_rel.json results/tv_board_rel.json results/tv_gpu_check.json; do [ -s $E/$f ] || { echo "MISSING $f"; exit 2; }; done
for p in /SSD/dl_imp_vla/work/E-0043/tv/aux_rel.npz /SSD/dl_imp_vla/work/E-0043/tv/aux_bc.npz /SSD/dl_imp_vla/work/E-0043/tv/bc_weights.pt /SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth; do [ -s $p ] || { echo "MISSING $p"; exit 2; }; done
$PY -B -c "import sys;sys.path.insert(0,'$E/code');import torch,rtid;from rtid import identity;print('imports ok: torch',torch.__version__)" || exit 2; [ -d $W/$P ] || { echo "MISSING $W/$P (dry4, reference of the trace check)"; exit 2; }
$PY -B -c "import json;a=json.load(open('$E/results/tv_pi_ms_rel.json'));b=json.load(open('$E/results/tv_pi_ms.json'));print('delay files: rel',len(a['ms']),'decisions, bc',len(b['ms']))" || exit 2
STEP=dry5
if [ $FROM = 0 ]; then
  for g in 1 2 3; do bash $E/code/gpu_ok.sh $g || { echo "GPU $g not usable"; exit 4; }; done; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | head -4
  rm -rf $W/$N $W/$N.* $E/results/$N; (while true; do date +%s; nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader,nounits | sed -n 2,4p; sleep 10; done > $S/gpu_sample.txt 2>&1 & echo $! > $S/sampler.pid)
  echo "== $N"; bash $E/code/launch.sh $N --dry 1 --tasks 1,6 || exit 5
  for i in $(seq 55); do [ -f $W/$N.end ] && break; sleep 10; done; kill $(cat $S/sampler.pid); rm -f $S/sampler.pid; cat $W/$N.end || { echo "$N not finished in 550 s"; exit 6; }
else
  echo "== $N: existing run, simulation skipped"; [ -f $W/$N.end ] && [ -d $W/$N ] || { echo "MISSING $W/$N (--from-dry needs the finished dry run)"; exit 6; }; cat $W/$N.end; [ -s $S/gpu_sample.txt ] || { echo "MISSING $S/gpu_sample.txt"; exit 6; }
fi
grep -q '^EXIT 0' $W/$N.end || { tail -5 $W/$N.log; exit 6; }
STEP=finalize; echo "== finalize"; rm -rf $E/results/$N; bash $E/code/finalize.sh $N --dry 1 --tasks 1,6 > $S/finalize.out 2>&1 || { tail -20 $S/finalize.out; exit 3; }; tail -3 $S/finalize.out | cut -c1-200
cp $E/results/$N/per_unit.jsonl $S/per_unit.jsonl; cp $E/results/$N/stage.json $S/stage.json; cp $E/results/$N/stage.md $S/stage.md
STEP=trace; echo "== trace check $N against $P (state traces, step by step)"; $PY -B $E/code/trace_check.py $W/$P $W/$N $S/trace_check_dry4_dry5.json dry4 dry5 | cut -c1-300
$PY -B -c "
import json,sys;d=json.load(open('$S/trace_check_dry4_dry5.json'))['summary']
rep={a:v for a,v in d.items() if a in ('OURS','TV0','PI0')}; print('reported under the prereg repeatability clause (not a gate):',{a:'trace identical %d/%d, outcome equal %d/%d'%(v['identical'],v['episodes'],v['same_outcome'],v['episodes']) for a,v in rep.items()})
bad={a:v for a,v in d.items() if a in ('TV','TV7','TVX') and v['identical']!=v['episodes']}; print('exact arms (TV, TV7, TVX) not identical:',bad or 'none'); sys.exit(1 if bad else 0)" || { echo "an arm that repeats exactly (TV, TV7, TVX) differs between the two runs"; exit 8; }
STEP=pairing; $PY -B -c "
import json,sys;p=json.load(open('$S/stage.json'))['pairing'];print('pairing:',p);sys.exit(0 if p['units']>0 and p['start_differs']==0 and p['path_differs']==0 else 1)" || { echo "pairing check failed (start or commanded plate path differs between arms)"; exit 10; }
STEP=rescore; echo "== rescore.sh: fixtures (finalize.sh + score.py, full-size panels) and score.py on the $N rows, temporary copy with a valid lock"; bash $E/code/rescore.sh || exit 9
STEP=report; echo "== report"; $PY -B $E/code/smoke_report.py $N || exit 7
STEP="score.py on results/smoke"; (cd $E && python3 -B ../../scripts/score.py . --results results/smoke > results/smoke/score.out 2>&1; echo "score.py rc $?"); tail -25 $S/score.out | cut -c1-220
$PY -B -c "
import json,re,sys,os;t=open('$S/score.out').read();m=re.search(r'problems[^\n]*',t);print('score.py problems line:',m and m[0][:200])
d=json.load(open('$S/rescore.json')); sys.exit(0 if not d['refused'] else 1)" || exit 11
$PY -B - <<PY || exit 11
import json,os,sys; t=open('$S/score.out').read(); lock=os.path.exists('$E/prereg.lock'); d=json.loads(t[t.index('{'):t.rindex('}')+1]); pr=d['problems']
bad=[x for x in pr if not (not lock and 'prereg.lock' in x)]
print('score.py on results/smoke: verdict',d['verdict'],'| lock present' if lock else '| no lock: only the lock problem is allowed','| problems:',pr or 'none','| lock_ok',d['lock_ok']); sys.exit(1 if bad or (lock and not d['lock_ok']) else 0)
PY
STEP=done
