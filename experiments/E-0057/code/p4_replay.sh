#!/bin/bash
# E-0057 p2 sanity 1: replay stored p4 episodes with the ORIGINAL runner (E-0042 cc copy, original mode: force 1, noise own, P4CKPT head) and compare every array to the stored one.
W=/SSD/dl_imp_vla/work/E-0042/p4work; cc=$W/cc; O=/SSD/dl_imp_vla/work/E-0057/results/p4_replay; mkdir -p $O
i=0
for spec in "plain 685 0 PP t2_l10_p4_plain.pt 4" "plain 744 0 PP t2_l10_p4_plain.pt 5" "incumbent 690 1 PP t2_l10_dagger3bcall.pt 6" "incumbent 1010 0 CC t2_l10_dagger3bcall.pt 7"; do set -- $spec
  ( export P4CKPT=$5; mkdir -p $O/$1; taskset -c 32-63 bash $cc/run_py.sh run_cell.py $2 --inits $3 --arms $4 --seed 5000 --out-dir $O/$1 --dev cuda:$6 --lock-check 0 > $O/$1_$2_$3.log 2>&1 ) &
done; wait
