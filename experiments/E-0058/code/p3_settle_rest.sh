#!/bin/bash
# p3 Part B: unfinished settle tasks side by side, 1 thread each. rel tasks 2-9 in 2 slices of 25 inits; ours tasks 4-9 whole.
W=/SSD/dl_imp_vla/work/E-0058; mkdir -p $W/p2b; export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONNOUSERSITE=1
s=$(date +%s); echo "START $s $(hostname)"
RENV=$W/relenv
rel() { ( export LD_LIBRARY_PATH=$RENV/lib MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa LIBERO_CONFIG_PATH=$W/libero_cfg_rel; $RENV/bin/python $W/code/p2_settle2.py $W/p2b/rel_t$1_s$2.json $1 $2 $3 ) > $W/p2b/rel_t$1_s$2.log 2>&1; }
ours() { ( . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; /SSD/dl_imp_vla/env/bin/python $W/code/p2_settle2.py $W/p2b/ours_t$1.json $1 0 50 ) > $W/p2b/ours_t$1.log 2>&1; }
for t in 2 3 4 5 6 7 8 9; do rel $t 0 25 & rel $t 25 50 & done
for t in 4 5 6 7 8 9; do ours $t & done
wait; e=$(date +%s); echo "EXIT 0 $e"
