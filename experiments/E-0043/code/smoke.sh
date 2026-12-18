#!/bin/bash
# E-0043 stage S smoke (p3; p2 wrote the first version), run from the project root in dlimp:  bash experiments/E-0043/code/smoke.sh
# preflight -> dry5 (launch.sh dry5 --dry 1 --tasks 1,6: all 6 arms, 3 GPUs) -> finalize -> trace_check against dry4 (OURS, TV, TV7, TVX must be identical) -> fixtures (finalize.sh + score.py, full-size panels, temporary copy)
#   -> score.py on a copy with a valid lock -> results/smoke/{per_unit.jsonl,metrics.json,smoke.md,manifest.md,fixtures.*} (code/smoke_report.py)
E=experiments/E-0043; S=$E/results/smoke; W=/SSD/dl_imp_vla/work/E-0043/out; N=dry5; P=dry4; PY=/SSD/dl_imp_vla/env/bin/python; mkdir -p $S; exec > >(tee $S/smoke.out) 2>&1
echo "== preflight"; for f in results/units.json results/ranges.json results/config.json results/tv_pi_ms.json results/tv_pi_ms_rel.json results/tv_board_rel.json results/tv_gpu_check.json; do [ -s $E/$f ] || { echo "MISSING $f"; exit 2; }; done
for p in /SSD/dl_imp_vla/work/E-0043/tv/aux_rel.npz /SSD/dl_imp_vla/work/E-0043/tv/aux_bc.npz /SSD/dl_imp_vla/work/E-0043/tv/bc_weights.pt /SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth; do [ -s $p ] || { echo "MISSING $p"; exit 2; }; done
$PY -B -c "import sys;sys.path.insert(0,'$E/code');import torch,rtid;from rtid import identity;print('imports ok: torch',torch.__version__)" || exit 2; [ -d $W/$P ] || { echo "MISSING $W/$P (dry4, reference of the trace check)"; exit 2; }
$PY -B -c "import json;a=json.load(open('$E/results/tv_pi_ms_rel.json'));b=json.load(open('$E/results/tv_pi_ms.json'));print('delay files: rel',len(a['ms']),'decisions, bc',len(b['ms']))" || exit 2
for g in 1 2 3; do bash $E/code/gpu_ok.sh $g || { echo "GPU $g not usable"; exit 4; }; done; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | head -4
rm -rf $W/$N $W/$N.* $E/results/$N; (while true; do date +%s; nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader,nounits | sed -n 2,4p; sleep 10; done > $S/gpu_sample.txt 2>&1 & echo $! > $S/sampler.pid)
echo "== dry4"; bash $E/code/launch.sh $N --dry 1 --tasks 1,6 || { kill $(cat $S/sampler.pid); exit 5; }
for i in $(seq 55); do [ -f $W/$N.end ] && break; sleep 10; done; kill $(cat $S/sampler.pid); rm -f $S/sampler.pid; cat $W/$N.end || { echo "dry4 not finished in 550 s"; exit 6; }
grep -q '^EXIT 0' $W/$N.end || { tail -5 $W/$N.log; exit 6; }
echo "== finalize"; bash $E/code/finalize.sh $N --dry 1 --tasks 1,6 > $S/finalize.out 2>&1 || { tail -20 $S/finalize.out; exit 3; }; tail -3 $S/finalize.out | cut -c1-200
cp $E/results/$N/per_unit.jsonl $S/per_unit.jsonl; cp $E/results/$N/stage.json $S/stage.json; cp $E/results/$N/stage.md $S/stage.md
echo "== trace check dry5 against dry4"; $PY -B $E/code/trace_check.py $W/$P $W/$N $S/trace_check_dry4_dry5.json dry4 dry5 | cut -c1-300
$PY -B -c "
import json,sys;d=json.load(open('$S/trace_check_dry4_dry5.json'))['summary'];bad={a:v for a,v in d.items() if a in ('OURS','TV','TV7','TVX') and v['identical']!=v['episodes']};print('deterministic arms not identical:',bad or 'none');sys.exit(1 if bad else 0)" || { echo "logging changed behaviour: STOP"; exit 8; }
echo "== fixtures (finalize.sh + score.py on full-size panels, temporary copy)"; $PY -B $E/code/fixtures.py $W/fx > $S/fixtures.out 2>&1; tail -1 $S/fixtures.out; cp $W/fx/fixtures.json $S/fixtures.json; grep -q 'ALL ROWS OK' $S/fixtures.out || { echo "fixture row not as expected"; exit 9; }
echo "== score.py on a copy (valid lock) with the dry5 rows"; R=$W/scorecopy; rm -rf $R; mkdir -p $R/experiments/E-0043/results $R/experiments/E-0043/code $R/scripts; cp $E/prereg.md $R/experiments/E-0043/; cp $E/code/analyze.py $R/experiments/E-0043/code/; sha256sum < $E/prereg.md | cut -d' ' -f1 > $R/experiments/E-0043/prereg.lock; cp $E/results/$N/per_unit.jsonl $R/experiments/E-0043/results/per_unit.jsonl; cp scripts/score.py $R/scripts/
A=$PWD; (cd $R && python3 -B scripts/score.py experiments/E-0043 --out $A/$S/score_copy.json --boot 200 > $A/$S/score_copy.out 2>&1; echo "score.py on the copy rc $?"); rm -rf $R
echo "== report"; $PY -B $E/code/smoke_report.py $N || exit 7
cd $E && python3 -B ../../scripts/score.py . --results results/smoke > results/smoke/score.out 2>&1; echo "score.py rc $?"; tail -25 results/smoke/score.out | cut -c1-220
