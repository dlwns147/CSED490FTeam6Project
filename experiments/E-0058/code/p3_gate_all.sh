#!/bin/bash
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
bash $W/code/p3_gate.sh g381 "" 0 & bash $W/code/p3_gate.sh g237 "$W/mj237" 1 & wait; echo "EXIT 0 $(date +%s)"
