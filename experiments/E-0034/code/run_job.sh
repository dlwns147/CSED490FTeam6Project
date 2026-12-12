#!/bin/bash
# one-job wrapper inside the dlimp container: EGL on GPU $E34_GL, runner = E-0034 copy. Usage: E34_GL=4 run_job.sh <rt_eval args...>
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
if [ -n "$E34_GL" ]; then G=/SSD/dl_imp_vla/work/E-0034/gl_nv; unset LIBGL_ALWAYS_SOFTWARE MESA_LOADER_DRIVER_OVERRIDE; export __EGL_VENDOR_LIBRARY_DIRS=$G/vendor LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$G/lib MUJOCO_EGL_DEVICE_ID=$E34_GL; fi
cd /tmp
exec /SSD/dl_imp_vla/env/bin/python -W ignore /SSD/dl_imp_vla/work/E-0034/code/rt_eval_e34.py "$@"
