#!/bin/bash
# Part C: three pi0.5 server starts (P1, P2 on GPU 0 one after the other, P3 on GPU 2) and two TurboVLA starts (T1, T2 on GPU 3 one after the other), all side by side.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
(bash $W/code/c_start.sh 0 P1 PI0 10640 > $W/c/P1.log 2>&1; bash $W/code/c_start.sh 0 P2 PI0 10641 > $W/c/P2.log 2>&1) &
bash $W/code/c_start.sh 2 P3 PI0 10642 > $W/c/P3.log 2>&1 &
(bash $W/code/c_start.sh 3 T1 TV 10643 > $W/c/T1.log 2>&1; bash $W/code/c_start.sh 3 T2 TV 10644 > $W/c/T2.log 2>&1) &
wait; echo "EXIT 0 $(date +%s)"
