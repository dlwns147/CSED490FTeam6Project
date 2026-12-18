# the standard-LIBERO environment of the training rollouts (rt_eval_*.py: /SSD/dl_imp_vla/env, libero_cfg, lerobot LiberoEnv wrapper, software EGL)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1; PY=/SSD/dl_imp_vla/env/bin/python
export LP_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
