#!/bin/bash
# g3 near-miss scenes, run 2 (new seeds, units not seen in run 1): drops 2.5-7 cm off centre (8), hand releases 2.5-7 cm off (4), bowl never released (1), open fingers left in place (2)
cd "$(dirname "$0")"; O=/SSD/dl_imp_vla/work/E-0041/out/g3b; mkdir -p $O; R=$PWD/../results/ranges.json; X="--ranges $R --frames $O/fr --seed_off 5"
P() { g=$1; n=$2; shift 2; E38_GL=$g bash run_py.sh scripted.py $1 $2 $O/$n.json ${@:3} $X > $O/$n.log 2>&1; }
(P 1 drop_t4 drop 4 --inits 37,38 --n 2 --rmin 0.025 --rmax 0.07 --steps 100 --nooverlap 1; P 1 held_t5 hand 5 --inits 37 --n 1 --rmax 0.02 --end held) &
(P 2 drop_t9 drop 9 --inits 37,38 --n 2 --rmin 0.025 --rmax 0.07 --steps 100 --nooverlap 1; P 2 stay_t7 hand 7 --inits 38 --n 1 --rmax 0.02 --end stay) &
(P 3 hand_t3 hand 3 --inits 37,38 --n 1 --rmin 0.025 --rmax 0.07 --steps 80; P 3 hand_t7 hand 7 --inits 37,38 --n 1 --rmin 0.025 --rmax 0.07 --steps 80; P 3 stay_t3 hand 3 --inits 38 --n 1 --rmax 0.02 --end stay) & wait
