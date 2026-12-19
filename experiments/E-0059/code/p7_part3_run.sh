#!/bin/bash
# E-0059 p7 part 3 (inside the image, CPU): ours, rival, then hashes. usage: p7_part3_run.sh ours|rival|hash
. /SSD/dl_imp_vla/renv.sh; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1; cd /tmp
case $1 in rival3) exec /SSD/dl_imp_vla/env/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_part3c.py;;
 rival2) exec /SSD/dl_imp_vla/env/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_part3b.py;;
 ours) exec /SSD/dl_imp_vla/env_plus/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_part3_ours.py;;
 rival) exec /SSD/dl_imp_vla/env/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_part3_rival.py;;
 hash) exec python3 /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_part3_hash.py;; esac
