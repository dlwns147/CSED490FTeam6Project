#!/bin/bash
# Part C: is the A/B split of pi0.5 server starts a compile-cache effect? Fresh inductor + triton cache dirs per start (X1-X4, two at a time), then two starts that load the cache X4 wrote (W1, W2). Mode default, fixed input only.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s"
run() { TORCHINDUCTOR_CACHE_DIR=$W/c/cache_$3 TRITON_CACHE_DIR=$W/c/cache_$3/triton bash $W/code/c_fixed.sh $1 $2 $4 1 default > $W/c/$2.log 2>&1; }
run 0 X1 X1 10660 & run 1 X2 X2 10661 & wait; run 0 X3 X3 10662 & run 1 X4 X4 10663 & wait
run 0 W1 X4 10664 & run 1 W2 X4 10665 & wait; echo "EXIT 0 $(date +%s)"
