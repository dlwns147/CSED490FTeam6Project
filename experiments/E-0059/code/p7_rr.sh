#!/bin/bash
# E-0059 p7: the environment lines of rt_run_plus.sh (LIBERO-Plus env, MuJoCo 3.8.1) running the p7 harness (${P7_HARNESS:-rt_eval_p7.py}) inside the actquant image (paths as /SSD, /NAS/SJ/POSTECH/dl_imp/project).
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib LP_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONNOUSERSITE=1
cd /tmp
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/${P7_HARNESS:-rt_eval_p7.py} "$@"
