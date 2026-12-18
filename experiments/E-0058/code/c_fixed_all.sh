#!/bin/bash
# Part C: default compile mode on two GPUs side by side (D1 GPU 2, D2 GPU 3), eager (E1, GPU 2 afterwards).
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s"
bash $W/code/c_fixed.sh 2 D1 10650 1 default > $W/c/D1.log 2>&1 &
bash $W/code/c_fixed.sh 3 D2 10651 1 default > $W/c/D2.log 2>&1 &
wait; bash $W/code/c_fixed.sh 2 E1 10652 0 default > $W/c/E1.log 2>&1; echo "EXIT 0 $(date +%s)"
