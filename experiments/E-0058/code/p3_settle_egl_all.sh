#!/bin/bash
# p3 Part B, release env settled poses with hardware EGL, all ten tasks, inits 0-49 (replaces the OSMesa slices, which were too slow under load)
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"
for t in 0 1 2 3 4 5 6 7 8 9; do bash $W/code/p3_settle_egl.sh $t 0 50 $((4+t%4)) > $W/p2b/relegl_t$t.log 2>&1 & done; wait; echo "EXIT 0 $(date +%s)"
