#!/bin/bash
. /SSD/dl_imp_vla/renv.sh; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus; cd /tmp; exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_part4.py
