#!/bin/bash
# p5 step 4 (inside the dlimp container): re-run the selected p4 episodes with pictures saved (cc5/run_cell.py = p4's runner + the lines marked p5). 8 clients on GPU 4 (cores 32-39). Same arms / seeds / heads as p4's closed loop.
W=/SSD/dl_imp_vla/work/E-0042/p5work; export P5STEPS=$W/p5/sheets.json; mkdir -p $W/cl5/incumbent $W/cl5/plain; echo "START $(date +%s) gs09 GPUS=4"
python3 - <<'PY' > $W/cl5/jobs.txt
import json; S = json.load(open('/SSD/dl_imp_vla/work/E-0042/p5work/p5/sheets.json'))
for p in S['pairs']:
    for h in ('incumbent', 'plain'): print(h, p['cell'], p['init'], 'PP')
s = S['soup']; print('incumbent', s['cell'], s['init'], 'CC')
PY
n=0; while read h cell init arm; do ck=$([ $h = incumbent ] && echo t2_l10_dagger3bcall.pt || echo t2_l10_p4_plain.pt); c=$((32 + n % 8)); n=$((n+1))
  echo "P4CKPT=$ck taskset -c $c bash $W/p5/cc5/run_py.sh run_cell.py $cell --inits $init --arms $arm --seed 5000 --out-dir $W/cl5/$h --dev cuda:4 > $W/cl5/$h/c${cell}_i${init}_$arm.log 2>&1"; done < $W/cl5/jobs.txt > $W/cl5/cmds.txt
# two waves of 8 and one more: xargs with 8 parallel
cat $W/cl5/cmds.txt | xargs -P 8 -I{} bash -c '{}'; echo "EXIT 0 $(date +%s)"; ls $W/cl5/*/*.json | wc -l
