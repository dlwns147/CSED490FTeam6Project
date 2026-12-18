#!/bin/bash
# Revision 1: regenerate the scripted releases of this experiment from their seeds (deterministic) and save the simulator state at each release; plus 80 new near misses (near_*). 4 processes; resumable.
cd "$(dirname "$0")"; O=/SSD/dl_imp_vla/work/E-0041/out/g3c; mkdir -p $O/log $O/scripted; R=$PWD/../results/ranges.json; i=0
J() { n=$1; shift; [ -e $O/log/$n.done ] && return; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 4 ]; do sleep 1; done
  (E38_GL=$((1+i%3)) bash run_py.sh scripted.py $1 $2 $O/log/$n.json --ranges $R --snaps $O/scripted --tag ${n%%-*} --steps 10 ${@:3} > $O/log/$n.log 2>&1 && touch $O/log/$n.done) & }
A=31,32,33,34,35,36,37,38
for t in 3 4 5 7 9; do J gate-drop$t drop $t --n 3; J gate-hand$t hand $t --n 2 --rmax 0.02 --seed_off 1; J near-drop$t drop $t --inits $A --n 1 --rmin 0.03 --rmax 0.075 --nooverlap 1 --seed_off 7; J near-hand$t hand $t --inits $A --n 1 --rmin 0.03 --rmax 0.07 --seed_off 7; done
for t in 3 5; do J g3a-drop$t drop $t --inits 35,36 --n 2 --rmin 0.035 --rmax 0.08 --seed_off 2; done; J g3a-hand4 hand 4 --inits 35,36 --n 1 --rmin 0.035 --rmax 0.07 --seed_off 2; J g3a-stay9 hand 9 --inits 35,36 --n 1 --rmax 0.02 --end stay --seed_off 2
for t in 4 9; do J g3b-drop$t drop $t --inits 37,38 --n 2 --rmin 0.025 --rmax 0.07 --nooverlap 1 --seed_off 5; done
for t in 3 7; do J g3b-hand$t hand $t --inits 37,38 --n 1 --rmin 0.025 --rmax 0.07 --seed_off 5; J g3b-stay$t hand $t --inits 38 --n 1 --rmax 0.02 --end stay --seed_off 5; done; wait; echo "EXIT $(ls $O/log/*.done | wc -l) of 30"
