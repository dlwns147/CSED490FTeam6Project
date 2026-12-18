#!/bin/bash
# E-0031 round 2: copy the small outputs (json, act.npy, .t, chain_wall, manifests, sim wall) of the round-2 runs from gs09 into a local scratch dir, then run the analyses. Usage: bash code/r2_pull.sh DEST
D=${1:?dest}; mkdir -p $D; S="ssh -o ControlPath=none -o ControlMaster=no gs02-gs09"
$S "docker exec dlimp bash -lc 'cd /SSD/dl_imp_vla/work/E-0031/out && tar cf - before2 par1 gpumulti sim/cpu_sep sim/gpu_sep sim/gpu_multi img/cmp.txt --exclude=*.log 2>/dev/null'" | tar xf - -C $D
# tables (board arms): python3 code/a2_analyze.py $D/before2 $D/par1 results/r2_a2_before2_vs_par1.md ; python3 code/a2_analyze.py $D/par1 $D/gpumulti results/r2_a2_par1_vs_gpumulti.md
# sim: python3 code/a1_compare.py $D/sim/cpu_sep $D/sim/gpu_sep ; python3 code/a1_compare.py $D/sim/gpu_sep $D/sim/gpu_multi
