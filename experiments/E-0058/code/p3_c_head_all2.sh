#!/bin/bash
# the h237 arm of p3_c_head_all.sh failed at import (pandas built for numpy 2 under the numpy 1.26 overlay); rerun with mj237 + torch/transformers overlay only (= A.3 arm r3)
W=/SSD/dl_imp_vla/work/E-0058; O=$W/ovo; s=$(date +%s); echo "START $s $(hostname)"; rm -rf $W/c41/head_h237
bash $W/code/p3_c_head.sh h237 "$W/mj237:$O/tt" 0; echo "EXIT 0 $(date +%s)"
