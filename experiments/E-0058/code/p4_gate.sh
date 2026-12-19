#!/bin/bash
# p4 Part 2: E-0043's scripted gates g1, g2 and g3c (its gate_scripted.sh, code unchanged, MuJoCo 3.8.1 = our stack) on tasks 2, 6, 8, 9. Output work/E-0058/p4/gate. 5 processes at a time, GPUs 4-7.
E43=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; cd $E43/code; O=/SSD/dl_imp_vla/work/E-0058/p4/gate; mkdir -p $O/gate $O/g3c/log $O/g3c/scripted $O/g3c/cont; R=$E43/results/ranges.json; i=0
J() { d=$1; n=$2; shift 2; [ -e $O/$d/$n.done ] && return; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 5 ]; do sleep 1; done; (E38_GL=$((4+i%4)) bash run_py.sh $1 $2 $3 $O/$d/$n.json --ranges $R ${@:4} > $O/$d/$n.log 2>&1 && touch $O/$d/$n.done) & }
I="--inits 35,36,37,38"; A="--inits 34,35,36,37,38,39,40,41"; S="--snaps $O/g3c/scripted --steps 10"
for t in 2 6 8 9; do
  J gate drop_t$t scripted.py drop $t $I --n 3; J gate hand_t$t scripted.py hand $t $I --n 2 --rmax 0.02; J gate press_t$t scripted.py press $t $I --n 1
  J g3c/log gate-drop$t scripted.py drop $t $I --n 3 $S --tag gate; J g3c/log gate-hand$t scripted.py hand $t $I --n 2 --rmax 0.02 $S --tag gate
  J g3c/log near-drop$t scripted.py drop $t $A --n 1 --rmin 0.03 --rmax 0.075 --nooverlap 1 --seed_off 7 $S --tag near; J g3c/log near-hand$t scripted.py hand $t $A --n 1 --rmin 0.03 --rmax 0.07 --seed_off 7 $S --tag near
done; wait; echo "scripted done $(ls $O/gate/*.done $O/g3c/log/*.done | wc -l) of 28"
for t in 2 6 8 9; do for h in 0 1; do o=$O/g3c/cont/t${t}_$h; [ -s $o.json ] && continue; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 5 ]; do sleep 1; done
  (E41_SHARD=$h E38_GL=$((4+i%4)) bash run_py.sh continue.py $t $o.part $O/g3c/scripted > $o.log 2>&1 && mv $o.part $o.json) & done; done; wait
n=$(ls $O/g3c/cont/*.json | wc -l); echo "continuations $n of 8"
cd $E43/code; . ./env.sh; $PY gates.py $O/gate $O/gates.json > $O/gates.txt 2>&1; $PY g3c.py $O/g3c/cont $O/g3c.json > $O/g3c.txt 2>&1; [ $n = 8 ] && [ $(ls $O/gate/*.done $O/g3c/log/*.done | wc -l) = 28 ]
