# E-0042 environment (env_plus: LIBERO-Plus fork, software EGL renderer), the same settings as scripts/rt_run_plus.sh used by E-0032. Source it.
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib
PY=/SSD/dl_imp_vla/env_plus/bin/python; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0042/probes_code/p1
export LP_NUM_THREADS=${E42_THREADS:-1} OMP_NUM_THREADS=${E42_THREADS:-1} MKL_NUM_THREADS=${E42_THREADS:-1}  # renderer and CPU threads a client
