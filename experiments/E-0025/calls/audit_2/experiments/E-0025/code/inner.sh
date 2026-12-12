. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES
export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX=-7.Q16HDRI
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp; W=/SSD/dl_imp_vla/work/E-0025/code
timeout 540 /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/reset_check.py $W/frozen_cells.json $W/rt_eval_exp.py $W/reset_check.txt > $W/reset_check.stdout 2>&1
