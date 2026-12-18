#!/bin/bash
# E-0031 round 2: like run_plus31.sh, plus E31_GLGPU=<id> (MuJoCo EGL on that GPU through the NVIDIA EGL ICD copied to work/E-0031/gl_nv) and E31_MULTI=1 (first arg = a jobs file; all its lines run in this one process by rt_multi31.py)
export E31_T0=$(date +%s.%N)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
if [ -n "$E31_GLGPU" ]; then
  G=/SSD/dl_imp_vla/work/E-0031/gl_nv
  unset LIBGL_ALWAYS_SOFTWARE MESA_LOADER_DRIVER_OVERRIDE
  export __EGL_VENDOR_LIBRARY_DIRS=$G/vendor LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$G/lib MUJOCO_EGL_DEVICE_ID=$E31_GLGPU
fi
if [ -n "$E31_MULTI" ]; then exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /SSD/dl_imp_vla/work/E-0031/code/rt_multi31.py "$@"; fi
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore ${E31_CPROF:+-m cProfile -o $E31_CPROF} ${E31_RUNNER:-/SSD/dl_imp_vla/work/E-0031/code/rt_eval_exp31.py} "$@"
