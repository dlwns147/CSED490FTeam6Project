#!/bin/bash
# one job: same as scripts/rt_run_plus.sh but runs the E-0044 logging copy. Inside the dlimp container.
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:/NAS/SJ/POSTECH/dl_imp/project:$PYTHONPATH
exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /SSD/dl_imp_vla/work/E-0044/code/rt_eval_e44.py "$@"
