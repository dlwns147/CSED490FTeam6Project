#!/bin/bash
# E-0031: one rt_eval job in the LIBERO-Plus env (as rt_run_plus.sh) with the E-0031 runner; stamps process start for the per-job start-up cost.
export E31_T0=$(date +%s.%N)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore ${E31_CPROF:+-m cProfile -o $E31_CPROF} ${E31_RUNNER:-/SSD/dl_imp_vla/work/E-0031/code/rt_eval_exp31.py} "$@"
