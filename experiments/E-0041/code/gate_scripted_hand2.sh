#!/bin/bash
# Run 2 of the hand placements only (the script now lowers the bowl before it lets go; stage and physics unchanged), new random draws (--seed_off 1); plus one drop file repeated as a check that the logging change in recv.py changed nothing.
cd "$(dirname "$0")"; O=/SSD/dl_imp_vla/work/E-0041/out/gate2; mkdir -p $O; R=$PWD/../results/ranges.json; i=0
for t in 3 4 5 7 9; do E38_GL=$((1+i%3)) bash run_py.sh scripted.py hand $t $O/hand_t$t.json --n 2 --rmax 0.02 --seed_off 1 --ranges $R > $O/hand_t$t.log 2>&1 & i=$((i+1)); done
E38_GL=3 bash run_py.sh scripted.py drop 3 $O/same_t3.json --inits 31,32 --n 1 --ranges $R > $O/same_t3.log 2>&1 & wait
