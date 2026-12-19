#!/bin/bash
# p3 Part C: E-0041's scripted gates (scripted.py, 5 tasks x inits 31-34 x {drop 3, hand 2, press 1} = 120 trials per arm), E-0041's code unchanged, run in two stacks:
#   g381 = our stack as E-0041 ran it; g237 = same + MuJoCo 2.3.7 overlay ($W/mj237) [+ extra overlays given as XP2]. Output work/E-0058/c41/<arm>. Usage: p3_gate.sh ARM "XP prefix" gpu0
W=/SSD/dl_imp_vla/work/E-0058; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0041; arm=$1; XP=$2; g0=$3; O=$W/c41/$arm; mkdir -p $O; R=$E/results/ranges.json; i=0
job() { [ -s $O/$1_t$2.done ] || { ( . $E/code/env.sh; export E38_GL=$4 PYTHONNOUSERSITE=1 ${XP:+PYTHONPATH=$XP:$PYTHONPATH}; cd /tmp; $PY -W ignore $C/scripted.py $1 $2 $O/$1_t$2.json --n $3 --ranges $R $5 > $O/$1_t$2.log 2>&1 ) && echo ok > $O/$1_t$2.done; }; }
for t in 3 4 5 7 9; do for m in "drop 3" "hand 2 --rmax=0.02" "press 1"; do set -- $m; job $1 $t $2 $((g0+i%3)) "${3:-}" & i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 3 ]; do sleep 1; done; done; done; wait
python3 $E/code/gates.py $O $O/gates.json > $O/gates.txt 2>&1
