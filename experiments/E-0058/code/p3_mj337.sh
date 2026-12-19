#!/bin/bash
# p3: MuJoCo 3.3.7 (newest version for which the release env passed on tasks 0, 5, 8) in OUR py3.11 stack, as one overlay ($W/ovo/mj337): (a) settled poses all ten tasks, inits 0-49, hardware EGL; (b) E-0041 scripted gates;
# (c) released evaluator, tasks 0, 5, 8, inits 0-9, bf16; (d) our head on clean Spatial (E-0043 s0 inits 10-14, ten tasks).
W=/SSD/dl_imp_vla/work/E-0058; M=$W/ovo/mj337; s=$(date +%s); echo "START $s $(hostname)"; mkdir -p $W/p2b
for t in 0 1 2 3 4 5 6 7 8 9; do ( . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$((4+t%4)) PYTHONNOUSERSITE=1 PYTHONPATH=$M:$PYTHONPATH LP_NUM_THREADS=1; cd /tmp; $PY -W ignore $W/code/p2_settle2.py $W/p2b/ours337_t$t.json $t 0 50 > $W/p2b/ours337_t$t.log 2>&1 ) & done; wait
for t in 0 5 8; do XP="$M" bash $W/code/rel_eval.sh $((4+t%4)) $t 10 p3_m337_t$t bf16 > $W/rel/p3_m337_t$t.out 2>&1 & done
bash $W/code/p3_gate.sh g337 "$M" 0 & bash $W/code/p3_c_head.sh h337 "$M" 2 & wait
echo "EXIT 0 $(date +%s)"
