#!/bin/bash
# E-0027 rollout wrapper: same environment as /SSD/dl_imp_vla/rt_run_plus.sh, but runs the E-0024 copy of rt_eval_exp.py (extra --rtraj logging).
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH; cd /tmp
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0027/code/rt_eval_e27.py "$@"
