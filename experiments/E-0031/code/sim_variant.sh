#!/bin/bash
# E-0031 sim-mode variant (inside dlimp): the board client against the fake-NPU server on port $E31_SIMPORT. Usage: sim_variant.sh TAG SEED NCELLS PAR "ENV=.. ENV=.."
TAG=$1; SEED=$2; N=$3; PAR=$4; EV=$5; W=/SSD/dl_imp_vla/work/E-0031; OUT=$W/out/sim/$TAG; mkdir -p $OUT
head -n $N $W/code/panel30.jobs | sed -E "s#/SSD/dl_imp_vla/rt/g380/#$OUT/#; s/--seed 5101/--seed $SEED/; s/--trace 1/--trace 1 --dd_mix 0.5/" > $OUT/run.jobs
export PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_dagger3bcall_q39_pi_full.pt PI_PORT=${E31_SIMPORT:-9931}
s0=$(date +%s.%N)
xargs -P $PAR -L 1 env $EV sh -c 'bash /SSD/dl_imp_vla/work/E-0031/code/run_plus31.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1' _ < $OUT/run.jobs
echo "variant_wall $(echo "$(date +%s.%N) - $s0" | bc)" > $OUT/wall.txt; date > $OUT/done
