#!/bin/bash
# E-0046 p2: as scripts/rt_run_plus.sh, but runs the instrumented copy (inside the dlimp container on gs09)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /SSD/dl_imp_vla/work/E-0046/code/rt_eval_p2.py "$@"
