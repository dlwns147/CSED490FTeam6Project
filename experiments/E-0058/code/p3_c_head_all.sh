#!/bin/bash
W=/SSD/dl_imp_vla/work/E-0058; O=$W/ovo; s=$(date +%s); echo "START $s $(hostname)"
bash $W/code/p3_c_head.sh h381 "" 2 & bash $W/code/p3_c_head.sh h237 "$W/mj237:$O/np:$O/cv:$O/scipy:$O/pil:$O/tt" 0 & wait; echo "EXIT 0 $(date +%s)"
