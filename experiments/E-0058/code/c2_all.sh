#!/bin/bash
# Part C: two more pi0.5 starts, as P1-P3 (reduce-overhead): P4 on GPU 0 and P5 on GPU 1, side by side.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s"
bash $W/code/c_start2.sh 0 P4 PI0 10645 > $W/c/P4.log 2>&1 &
bash $W/code/c_start2.sh 1 P5 PI0 10646 > $W/c/P5.log 2>&1 &
wait; echo "EXIT 0 $(date +%s)"
