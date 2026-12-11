#!/bin/bash
# Runs one rt_eval_exp job against the official LIBERO-Plus benchmark (env_plus: the LIBERO-plus fork replaces libero; own config + private ImageMagick)
# skip a job whose output already exists (P-APP collection split over two launchers, 2026-11-28)
case " $* " in *" --rec "*) o_="${@: -1}"; [ -s "$o_" ] && exit 0;; esac
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0028/code/rt_eval_fc.py "$@"
