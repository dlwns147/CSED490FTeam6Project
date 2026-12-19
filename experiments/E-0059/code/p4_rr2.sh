#!/bin/bash
# the environment lines of rt_run_plus.sh (LIBERO-Plus env, MuJoCo 3.8.1), running the p4 harness (rt_eval_p4v2.py); delays from $DD_REPLAY
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /SSD/dl_imp_vla/work/E-0059/rt_eval_p4v2.py "$@"
