#!/bin/bash
# E-0043 stage S smoke (p2), run from the project root in dlimp:  bash experiments/E-0043/code/smoke.sh
# preflight -> dry4 (launch.sh dry4 --dry 1 --tasks 1,6: all 6 arms, 3 GPUs) -> finalize -> score.py -> results/smoke/{per_unit.jsonl,metrics.json,smoke.md,manifest.md} (code/smoke_report.py)
E=experiments/E-0043; S=$E/results/smoke; W=/SSD/dl_imp_vla/work/E-0043/out; N=dry4; PY=/SSD/dl_imp_vla/env/bin/python; mkdir -p $S; exec > >(tee $S/smoke.out) 2>&1
echo "== preflight"; for f in results/units.json results/ranges.json results/config.json results/tv_pi_ms.json results/tv_pi_ms_rel.json results/tv_board_rel.json results/tv_gpu_check.json; do [ -s $E/$f ] || { echo "MISSING $f"; exit 2; }; done
for p in /SSD/dl_imp_vla/work/E-0043/tv/aux_rel.npz /SSD/dl_imp_vla/work/E-0043/tv/aux_bc.npz /SSD/dl_imp_vla/work/E-0043/tv/bc_weights.pt /SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx /SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth; do [ -s $p ] || { echo "MISSING $p"; exit 2; }; done
$PY -B -c "import json;a=json.load(open('$E/results/tv_pi_ms_rel.json'));b=json.load(open('$E/results/tv_pi_ms.json'));print('delay files: rel',len(a['ms']),'decisions, bc',len(b['ms']))" || exit 2
for g in 1 2 3; do bash $E/code/gpu_ok.sh $g || { echo "GPU $g not usable"; exit 4; }; done; nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | head -4
rm -rf $W/$N $W/$N.* $E/results/$N; (while true; do date +%s; nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader,nounits | sed -n 2,4p; sleep 10; done > $S/gpu_sample.txt 2>&1 & echo $! > $S/sampler.pid)
echo "== dry4"; bash $E/code/launch.sh $N --dry 1 --tasks 1,6 || { kill $(cat $S/sampler.pid); exit 5; }
for i in $(seq 55); do [ -f $W/$N.end ] && break; sleep 10; done; kill $(cat $S/sampler.pid); rm -f $S/sampler.pid; cat $W/$N.end || { echo "dry4 not finished in 550 s"; exit 6; }
grep -q '^EXIT 0' $W/$N.end || { tail -5 $W/$N.log; exit 6; }
echo "== finalize"; bash $E/code/finalize.sh $N --dry 1 --tasks 1,6 > $S/finalize.out 2>&1 || { tail -20 $S/finalize.out; exit 3; }; tail -3 $S/finalize.out | cut -c1-200
cp $E/results/$N/per_unit.jsonl $S/per_unit.jsonl; cp $E/results/$N/stage.json $S/stage.json; cp $E/results/$N/stage.md $S/stage.md
echo "== report"; $PY -B $E/code/smoke_report.py $N || exit 7
cd $E && python3 -B ../../scripts/score.py . --results results/smoke > results/smoke/score.out 2>&1; echo "score.py rc $?"; tail -25 results/smoke/score.out | cut -c1-220
