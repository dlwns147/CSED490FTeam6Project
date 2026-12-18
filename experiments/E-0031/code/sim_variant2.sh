#!/bin/bash
# E-0031 round 2 sim variant: like sim_variant.sh but with run_plus31b.sh. Usage: sim_variant2.sh TAG SEED NCELLS PAR "ENV=.." [multi]   (multi: all cells in ONE process via rt_multi31.py)
TAG=$1; SEED=$2; N=$3; PAR=$4; EV=$5; MULTI=$6; W=/SSD/dl_imp_vla/work/E-0031; OUT=$W/out/sim/$TAG; mkdir -p $OUT
head -n $N $W/code/panel30.jobs | sed -E "s#/SSD/dl_imp_vla/rt/g380/#$OUT/#; s/--seed 5101/--seed $SEED/; s/--trace 1/--trace 1 --dd_mix 0.5/" > $OUT/run.jobs
export PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_dagger3bcall_q39_pi_full.pt PI_PORT=${E31_SIMPORT:-9932}
s0=$(date +%s.%N)
if [ -n "$MULTI" ]; then env $EV E31_MULTI=1 bash $W/code/run_plus31b.sh $OUT/run.jobs > $OUT/multi.log 2>&1
else xargs -P $PAR -L 1 env $EV sh -c 'L="$(echo "$@" | sed "s/.*--out //;s/json$/log/")"; s=$(date +%s.%N); bash /SSD/dl_imp_vla/work/E-0031/code/run_plus31b.sh "$@" > "$L" 2>&1; echo "$s $(date +%s.%N) $?" > "$L.t"' _ < $OUT/run.jobs; fi
echo "variant_wall $(echo "$(date +%s.%N) - $s0" | bc)" > $OUT/wall.txt; date > $OUT/done
