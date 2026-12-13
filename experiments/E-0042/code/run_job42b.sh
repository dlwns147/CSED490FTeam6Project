#!/bin/bash
# one job inside dlimp: EGL on GPU $E42_GL. Usage: E42_GL=4 run_job42.sh <rt_eval_e42 args>
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
G=/SSD/dl_imp_vla/work/E-0034/gl_nv; V=/SSD/dl_imp_vla/work/E-0042/gl_nv/vendor; unset LIBGL_ALWAYS_SOFTWARE MESA_LOADER_DRIVER_OVERRIDE; export __EGL_VENDOR_LIBRARY_DIRS=$V LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$G/lib MUJOCO_EGL_DEVICE_ID=$E42_GL
cd /tmp
exec /SSD/dl_imp_vla/env/bin/python -W ignore /SSD/dl_imp_vla/work/E-0042/code/rt_eval_e42b.py "$@"
