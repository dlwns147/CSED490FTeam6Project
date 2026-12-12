#!/bin/bash
# E-0033 one-job wrapper (inside the dlimp container): standard LIBERO env, MuJoCo EGL on GPU $E33_GL (NVIDIA ICD copied from E-0031's gl_nv), runner = E-0033 copy.
# Usage: E33_GL=4 run_e33.sh <rt_eval args...>   (--dev cuda:N is the policy GPU)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
if [ -n "$E33_GL" ]; then G=/SSD/dl_imp_vla/work/E-0033/gl_nv; unset LIBGL_ALWAYS_SOFTWARE MESA_LOADER_DRIVER_OVERRIDE; export __EGL_VENDOR_LIBRARY_DIRS=$G/vendor LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$G/lib MUJOCO_EGL_DEVICE_ID=$E33_GL; fi
cd /tmp
exec /SSD/dl_imp_vla/env/bin/python -W ignore ${E33_RUNNER:-/SSD/dl_imp_vla/work/E-0033/code/rt_eval_e33.py} "$@"
