#!/bin/bash
# reference path: the UNMODIFIED E-0035 evaluator (rt_eval_e35.py) on one cell, N arm, same flags; inside dlimp on GPU $1. Usage: ref_run.sh GPU TASK INIT0 EPS (E-0035 stream: seed 8000+100*task, ep = init)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
G=/SSD/dl_imp_vla/work/E-0034/gl_nv; unset LIBGL_ALWAYS_SOFTWARE MESA_LOADER_DRIVER_OVERRIDE; export __EGL_VENDOR_LIBRARY_DIRS=$G/vendor LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$G/lib MUJOCO_EGL_DEVICE_ID=$1
cd /tmp; g=$1; t=$2; i=$3
exec /SSD/dl_imp_vla/env/bin/python -W ignore /SSD/dl_imp_vla/work/E-0041/ref/rt_eval_e35.py --policy sp --suite libero_spatial --ckpt t2_ours_E35_N.pt --task $t --eps $4 --seed $((8000+100*t)) --init0 $i --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03 --wallcap 1200 --trace 1 --dev cuda:$g --out /SSD/dl_imp_vla/work/E-0041/ref/ref_t${t}.json
