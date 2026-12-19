#!/bin/bash
# p5 Part 2 cached text: usage p5_text.sh GPU. Both checkpoints one after the other.
GG=$1; . /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2 P4_DEV=cuda:$GG TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 CUDA_VISIBLE_DEVICES=; unset CUDA_VISIBLE_DEVICES; cd /tmp
for ck in rel bc; do $PY -W ignore /SSD/dl_imp_vla/work/E-0058/code/harness/p5_text.py $ck /SSD/dl_imp_vla/work/E-0058/p5/text_$ck.json > /SSD/dl_imp_vla/work/E-0058/p5/text_$ck.log 2>&1; done
