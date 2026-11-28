#!/bin/bash
# Runs one rt_eval_exp job against the official LIBERO-Plus benchmark (env_pro: the LIBERO-plus fork replaces libero; own config + private ImageMagick)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_pro MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
exec /SSD/dl_imp_vla/env_pro/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py "$@"
