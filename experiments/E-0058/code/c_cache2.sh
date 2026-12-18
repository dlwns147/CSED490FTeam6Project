#!/bin/bash
# Part C: the production mode (reduce-overhead) with a fresh inductor + triton cache per start (Y1 GPU 0, Y2 GPU 1), fixed input only.
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s"
run() { TORCHINDUCTOR_CACHE_DIR=$W/c/cache_$3 TRITON_CACHE_DIR=$W/c/cache_$3/triton bash $W/code/c_fixed.sh $1 $2 $4 1 reduce-overhead > $W/c/$2.log 2>&1; }
run 0 Y1 Y1 10666 & run 1 Y2 Y2 10667 & wait; echo "EXIT 0 $(date +%s)"
