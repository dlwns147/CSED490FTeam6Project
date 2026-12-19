#!/bin/bash
# p3 A.3 reverse arms: overlays for OUR py3.11 stack, release versions (pip --target), placed in front on PYTHONPATH together with work/E-0058/mj237 (mujoco 2.3.7).
W=/SSD/dl_imp_vla/work/E-0058; P=/SSD/dl_imp_vla/env/bin/python; O=$W/ovo; mkdir -p $O; export PIP_CACHE_DIR=$W/pipcache PYTHONNOUSERSITE=1
I() { d=$1; shift; $P -m pip install -q --no-deps --target $O/$d "$@" 2>&1 | grep -v "root' user" | tail -2; }
I np numpy==1.26.4
I pil pillow==11.3.0
I scipy scipy==1.13.1
I cv opencv-python-headless==4.6.0.66
I tt torch==2.3.1 torchvision==0.18.1 transformers==4.56.0 tokenizers==0.22.2 timm==1.0.25 nvidia-cudnn-cu12==8.9.2.26 nvidia-cublas-cu12==12.1.3.1 nvidia-cuda-runtime-cu12==12.1.105 nvidia-cuda-nvrtc-cu12==12.1.105 nvidia-cufft-cu12==11.0.2.54 nvidia-curand-cu12==10.3.2.106 nvidia-cusolver-cu12==11.4.5.107 nvidia-cusparse-cu12==12.1.0.106 nvidia-nccl-cu12==2.20.5 nvidia-nvtx-cu12==12.1.105 nvidia-nvjitlink-cu12==12.1.105 nvidia-cuda-cupti-cu12==12.1.105 triton==2.3.1 --extra-index-url https://download.pytorch.org/whl/cu121
du -sh $O/*; echo OVDONE
