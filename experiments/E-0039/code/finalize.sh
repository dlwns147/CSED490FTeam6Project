#!/bin/bash
# E-0039 finalize. Run from the project root: bash experiments/E-0039/code/finalize.sh [smoke]
# Pulls the chain output folders from gs09 (dlimp work dir), builds executions / outputs / per_unit / metrics / verdict_record, runs scripts/score.py, writes results/finalize.done (full mode, only when a verdict was issued).
set -u; E=experiments/E-0039; MODE=${1:-full}; W=/SSD/dl_imp_vla/work/E-0039; G="ssh -o ControlPath=none gs02-gs09"
if [ "$MODE" = smoke ]; then TAGS=s_hef_r1,s_float_r2,s_hef_r2,s_float_r1; ALL="s_hef_r1 s_float_r1 s_hef_r2 s_float_r2 ref_hef_r1 ref_float_r1"; RAW=$E/results/smoke/raw; RES=$E/results/smoke; PANEL=$E/results/smoke/panel_smoke.json
elif [ "$MODE" = case ]; then TAGS=$(cut -d' ' -f1 $E/code/jobs/full.chains | paste -sd,); ALL=$(cut -d' ' -f1 $E/code/jobs/full.chains); RAW=$2/raw; RES=$2; PANEL=$E/manifest/panel.json   # synthetic decision case (smoke): chain folders already in place
else TAGS=$(cut -d' ' -f1 $E/code/jobs/full.chains | paste -sd,); ALL=$(cut -d' ' -f1 $E/code/jobs/full.chains); RAW=$E/results/raw/full; RES=$E/results; PANEL=$E/manifest/panel.json; fi
mkdir -p $RAW
for t in $ALL; do
  [ -d $RAW/$t ] && [ -f $RAW/$t/done ] && continue
  $G "docker exec dlimp tar c -C $W/out $t" | tar x -C $RAW || echo "pull of $t failed"
done
# the per-execution logs are bulky: one archive per chain
for t in $ALL; do [ -d $RAW/$t ] && ls $RAW/$t/*.log >/dev/null 2>&1 && tar czf $RAW/$t.logs.tgz -C $RAW/$t $(cd $RAW/$t; ls *.log) && rm -f $RAW/$t/*.log; done
python3 $E/code/collect39.py --raw $RAW --tags $TAGS --panel $PANEL --res $RES; rc=$?
python3 scripts/score.py $E --results ${RES#$E/} --out $RES/score_py.json > $RES/score_py.out 2>&1
if [ "$MODE" = full ] && [ $rc = 0 ]; then
  python3 scripts/score.py $E --out $E/verdict.json > /dev/null 2>&1
  { echo "finalize $(date +%s)"; echo "run ids: E-0039-full ($ALL)"; python3 -c "import json;print(json.load(open('$RES/verdict_record.json'))['decision'])"; } > $E/results/finalize.done
fi
exit $rc
