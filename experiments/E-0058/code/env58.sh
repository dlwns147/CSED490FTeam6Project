# E-0058 env inside dlimp (EGL software renderer as in renv.sh; released evaluator unchanged except renderer env)
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1
export PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
W=/SSD/dl_imp_vla/work/E-0058; PY=/SSD/dl_imp_vla/env/bin/python; TV=/SSD/dl_imp_vla/baselines/turbovla
