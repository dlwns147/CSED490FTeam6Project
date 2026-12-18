#!/bin/bash
# Part B: CPU only, both stacks, all ten tasks. STACK=rel|ours. 2 tasks at a time per stack.
W=/SSD/dl_imp_vla/work/E-0058; mkdir -p $W/p2b; export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONNOUSERSITE=1
s=$(date +%s); echo "START $s $(hostname)"
run() { # stack task
 if [ $1 = rel ]; then RENV=$W/relenv; ( export LD_LIBRARY_PATH=$RENV/lib MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa LIBERO_CONFIG_PATH=$W/libero_cfg_rel; $RENV/bin/python $W/code/p2_settle.py $W/p2b/rel_t$2.json $2 ) > $W/p2b/rel_t$2.log 2>&1
 else ( . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; /SSD/dl_imp_vla/env/bin/python $W/code/p2_settle.py $W/p2b/ours_t$2.json $2 ) > $W/p2b/ours_t$2.log 2>&1; fi; }
for t in 0 1 2 3 4 5 6 7 8 9; do run rel $t & run ours $t & if [ $((t%2)) = 1 ]; then wait; fi; done; wait
e=$(date +%s); echo "EXIT 0 $e"
