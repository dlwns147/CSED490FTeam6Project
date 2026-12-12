#!/bin/bash
# Detached in the container: 10-seed L0 pilot for F2's t* (one episode per task 0-9, init 0, arrival-relative F2 as in the first screen; only t_near15 is read).
W=/SSD/dl_imp_vla/work/E-0033; O=$W/out/pilot; mkdir -p $O; s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
: > $W/out/pilot.jobs
for t in 0 1 2 3 4 5 6 7 8 9; do g=$((4+t%4)); k=$((1+(t/4)%2)); echo "W $g $k --policy sp --ckpt t2_ours_dagger3bcall.pt --suite libero_spatial --task $t --eps 1 --seed $((7000+100*t)) --init0 0 --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --f2 8,8 --trace 1 --dev cuda:$g --out $O/F2_pilot_L0_t$t.json" >> $W/out/pilot.jobs; done
bash $W/code/pool2.sh $W/out/pilot.jobs; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; exit $rc
