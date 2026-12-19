#!/bin/bash
# E-0059 p4 part 2b, one shard in the gs09 container. usage: p4_settle_run.sh ours|rel SHARD NSHARD [EGL_DEVICE]
# ours = env_plus (MuJoCo 3.8.1, software EGL as the runs); rel = E-0058's release env (relenv, MuJoCo 2.3.7) with the LIBERO-Plus package in front (ovp) and hardware EGL (the renderer does not enter the state: E-0058 p3 B.1), read-only use of E-0058's folders.
W=/SSD/dl_imp_vla/work/E-0059; E8=/SSD/dl_imp_vla/work/E-0058; K=$1; SH=$2; NS=$3; DEV=${4:-0}
export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONNOUSERSITE=1 LP_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "START $(date +%s) $(hostname) $K $SH/$NS"
if [ $K = ours ]; then . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
  /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/p4_settle.py $W/settle_ours_$SH.json $W/cells280.json $SH $NS
else R=$E8/relenv; G=/SSD/dl_imp_vla/work/E-0043/gl_nv; export LD_LIBRARY_PATH=$R/lib:$G/lib:/SSD/dl_imp_vla/gl/lib:/SSD/dl_imp_vla/magick/lib MUJOCO_GL=egl PYOPENGL_PLATFORM=egl EGL_PLATFORM=surfaceless __EGL_VENDOR_LIBRARY_DIRS=$G/vendor MUJOCO_EGL_DEVICE_ID=$DEV LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" PYTHONPATH=$E8/ovp; cd /tmp
  $R/bin/python -W ignore $W/p4_settle.py $W/settle_rel_$SH.json $W/cells280.json $SH $NS
fi
echo "EXIT $? $(date +%s)"
