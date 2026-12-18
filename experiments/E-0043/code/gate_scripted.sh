#!/bin/bash
# Scripted gates on the tasks E-0041 did not cover (0 1 2 6 8), no policy, off-panel inits. 5 processes at a time, GPUs 2 and 3; finished files are skipped.
# gate/: g1, g2 as E-0041's final version (drop 3, hand 2, press 1 per init 35-38). g3c/: the same releases and 16 near misses per task (inits 34-41) with the state saved at release, then 21 s continuations with the arm withdrawn.
cd "$(dirname "$0")"; O=/SSD/dl_imp_vla/work/E-0043/out; mkdir -p $O/gate $O/g3c/log $O/g3c/scripted $O/g3c/cont; R=$PWD/../results/ranges.json; i=0
J() { d=$1; n=$2; shift 2; [ -e $O/$d/$n.done ] && return; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 5 ]; do sleep 1; done; (E38_GL=$((2+i%2)) bash run_py.sh $1 $2 $3 $O/$d/$n.json --ranges $R ${@:4} > $O/$d/$n.log 2>&1 && touch $O/$d/$n.done) & }
I="--inits 35,36,37,38"; A="--inits 34,35,36,37,38,39,40,41"; S="--snaps $O/g3c/scripted --steps 10"
for t in 0 1 2 6 8; do
  J gate drop_t$t scripted.py drop $t $I --n 3; J gate hand_t$t scripted.py hand $t $I --n 2 --rmax 0.02; J gate press_t$t scripted.py press $t $I --n 1
  J g3c/log gate-drop$t scripted.py drop $t $I --n 3 $S --tag gate; J g3c/log gate-hand$t scripted.py hand $t $I --n 2 --rmax 0.02 $S --tag gate
  J g3c/log near-drop$t scripted.py drop $t $A --n 1 --rmin 0.03 --rmax 0.075 --nooverlap 1 --seed_off 7 $S --tag near; J g3c/log near-hand$t scripted.py hand $t $A --n 1 --rmin 0.03 --rmax 0.07 --seed_off 7 $S --tag near
done; wait; echo "scripted done $(ls $O/gate/*.done $O/g3c/log/*.done | wc -l) of 35"
for t in 0 1 2 6 8; do for h in 0 1; do o=$O/g3c/cont/t${t}_$h; [ -s $o.json ] && continue; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 6 ]; do sleep 1; done
  (E41_SHARD=$h E38_GL=$((2+i%2)) bash run_py.sh continue.py $t $o.part $O/g3c/scripted > $o.log 2>&1 && mv $o.part $o.json) & done; done; wait
n=$(ls $O/g3c/cont/*.json | wc -l); echo "continuations $n of 10"; [ $n = 10 ] && [ $(ls $O/gate/*.done $O/g3c/log/*.done | wc -l) = 35 ]
