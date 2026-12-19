#!/bin/bash
# p3: settled poses in the release env with hardware EGL (renderer does not enter the physics state; checked against the OSMesa slices when they end). Usage: p3_settle_egl.sh TASK A B GPU
W=/SSD/dl_imp_vla/work/E-0058; RENV=$W/relenv; G=/SSD/dl_imp_vla/work/E-0043/gl_nv
export PYTHONNOUSERSITE=1 LP_NUM_THREADS=1 OMP_NUM_THREADS=1 LD_LIBRARY_PATH=$RENV/lib:$G/lib:/SSD/dl_imp_vla/gl/lib MUJOCO_GL=egl PYOPENGL_PLATFORM=egl EGL_PLATFORM=surfaceless __EGL_VENDOR_LIBRARY_DIRS=$G/vendor MUJOCO_EGL_DEVICE_ID=$4 LIBERO_CONFIG_PATH=$W/libero_cfg_rel
cd /tmp; $RENV/bin/python $W/code/p2_settle2.py $W/p2b/relegl_t$1.json $1 $2 $3
