#!/bin/bash
# p3 A.3: one-package-group overlays (pip --target) placed in front of the release env on PYTHONPATH. Versions = our stack's (pip list of /SSD/dl_imp_vla/env).
W=/SSD/dl_imp_vla/work/E-0058; R=$W/relenv; O=$W/ov; mkdir -p $O; export PIP_CACHE_DIR=$W/pipcache PYTHONNOUSERSITE=1
$R/bin/pip install -q --no-deps --target $O/mj381 mujoco==3.8.1 2>&1 | tail -2
$R/bin/pip install -q --no-deps --target $O/pil13 pillow==13.0.0 2>&1 | tail -2
$R/bin/pip install -q --target $O/torch271 torch==2.7.1 torchvision==0.22.1 transformers==4.57.6 --extra-index-url https://download.pytorch.org/whl/cu126 --no-deps 2>&1 | tail -2
du -sh $O/*
