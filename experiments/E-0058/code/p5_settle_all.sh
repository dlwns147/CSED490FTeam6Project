#!/bin/bash
# p5 Part 2: CPU only, both stacks, tasks 2 6 8 9, all 50 inits with the unit's own reset seed. Usage: p5_settle_all.sh
W=/SSD/dl_imp_vla/work/E-0058; mkdir -p $W/p5/settle; export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONNOUSERSITE=1
run() {
 if [ $1 = rel ]; then RENV=$W/relenv; ( export LD_LIBRARY_PATH=$RENV/lib MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa LIBERO_CONFIG_PATH=$W/libero_cfg_rel; $RENV/bin/python $W/code/p5_settle.py $W/p5/settle/rel_t$2.json $2 0 50 ) > $W/p5/settle/rel_t$2.log 2>&1
 else ( . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; /SSD/dl_imp_vla/env/bin/python $W/code/p5_settle.py $W/p5/settle/ours_t$2.json $2 0 50 ) > $W/p5/settle/ours_t$2.log 2>&1; fi; }
for t in 2 6 8 9; do run rel $t & run ours $t & done; wait
