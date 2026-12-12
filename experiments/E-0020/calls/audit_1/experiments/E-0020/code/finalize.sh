#!/bin/bash
# E-0020 finalize (login node, light CPU): pull capture + expert outputs from gs09, then finalize.py -> per_unit.jsonl, metrics.json, outputs.jsonl, decision; writes <SUB>/finalize.done only when
# all 4 capture workers and the expert gate ended rc 0, the expert gates ran on exactly the restored decisions, every record check passed and the exact 2 x 10 x 5 (layout, task, reset, seed) key set is present. Then scripts/score.py.
# Full run: bash experiments/E-0020/code/finalize.sh      Smoke (same code path, no launch): SUB=results/smoke TASKS=1 EPS=2 bash experiments/E-0020/code/finalize.sh
set -e
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project; E=experiments/E-0020
SUB=${SUB:-results}; TASKS=${TASKS:-10}; EPS=${EPS:-5}
for r in $SUB/cap $SUB/logs $SUB/expert_gate.json $SUB/expert_gate_last.json; do bash $E/code/pull_gs09.sh $r; done
if [ "$SUB" = results ]; then
  RUNS=$(ls $E/results/cap/done_E-0020-cap-* | sed 's#.*/done_##' | tr '\n' ',')E-0020-expert
  bad=$(cat $E/results/cap/done_E-0020-cap-* | grep -vc '^0$' || true)
  [ "$bad" = 0 ] || { echo "a capture worker failed"; exit 3; }
else RUNS=E-0020-smoke5,E-0020-smoke5-expert; fi
rm -f $E/$SUB/finalize.done
python3 $E/code/finalize.py --cap $E/$SUB/cap --out $E/$SUB --expert $E/$SUB/expert_gate.json --expert_last $E/$SUB/expert_gate_last.json --tasks $TASKS --eps $EPS --require_expert 1 --done $E/$SUB/finalize.done --runs "$RUNS" > $E/$SUB/finalize.out || { tail -5 $E/$SUB/finalize.out; exit 2; }
if [ "$SUB" = results ]; then python3 scripts/score.py $E --out $E/verdict.json > $E/results/score.out
else python3 scripts/score.py $E --results $SUB > $E/$SUB/score.out; fi
