#!/bin/bash
# p4 Part 1: usage p4_adapt.sh GPU CK OUT  (rel|bc). E-0043's EGL env, GPU $1 for rendering and the models.
GG=$1; . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2 P4_DEV=cuda:$GG
export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1; cd /tmp
$PY -W ignore /SSD/dl_imp_vla/work/E-0058/code/harness/p4h.py adapt $2 $3
