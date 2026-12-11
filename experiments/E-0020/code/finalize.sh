#!/bin/bash
# E-0020 finalize (login node, light CPU): pull capture + expert outputs from gs09, then finalize.py -> per_unit.jsonl, metrics.json, outputs.jsonl, decision; writes results/finalize.done only when
# all 4 capture workers and the expert gate ended rc 0 and the 2 x 10 x 5 panel is complete. Then scripts/score.py.
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project; E=experiments/E-0020
for r in cap logs expert_gate.json expert_gate_last.json; do bash $E/code/pull_gs09.sh results/$r; done
RUNS=$(ls $E/results/cap/done_E-0020-cap-* | sed 's#.*/done_##' | tr '\n' ',')E-0020-expert
bad=$(cat $E/results/cap/done_E-0020-cap-* | grep -vc '^0$' || true)
[ "$bad" = 0 ] || { echo "a capture worker failed"; exit 3; }
rm -f $E/results/finalize.done
python3 $E/code/finalize.py --cap $E/results/cap --out $E/results --expert $E/results/expert_gate.json --expert_last $E/results/expert_gate_last.json --tasks 10 --eps 5 --require_expert 1 --done $E/results/finalize.done --runs "$RUNS" > $E/results/finalize.out || { cat $E/results/finalize.out | tail -5; exit 2; }
python3 scripts/score.py $E --out $E/verdict.json > $E/results/score.out
