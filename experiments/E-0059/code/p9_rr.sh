#!/bin/bash
# E-0059 p9: one harness episode (LIBERO-Plus env, MuJoCo 3.8.1), version rt_eval_p8v2.py, own XDG dir. Keeps CUDA_VISIBLE_DEVICES (cuda:0 = the lane's GPU). usage: CODE=<code dir> p9_rr.sh harness args...
. /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib LP_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONNOUSERSITE=1
export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-p9-XXXXXX); trap 'rm -rf $XDG_RUNTIME_DIR' EXIT
cd /tmp; /SSD/dl_imp_vla/env_plus/bin/python -W ignore ${CODE:-/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code}/rt_eval_p8v2.py "$@"
