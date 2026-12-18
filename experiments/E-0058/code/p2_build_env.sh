#!/bin/bash
# Release environment for TurboVLA, apart from the shared container's packages. Runs inside dlimp on gs09.
set -x
W=/SSD/dl_imp_vla/work/E-0058; E=$W/relenv; export PYTHONNOUSERSITE=1 PIP_CACHE_DIR=$W/pipcache
export CONDA_PKGS_DIRS=$W/condapkgs
[ -x $E/bin/python ] || conda create -p $E -c conda-forge --override-channels python=3.9.23 mesalib=21.2.5 -y || exit 1
P=$E/bin/python
$P -m pip install torch==2.3.1 torchvision==0.18.1 --index-url https://download.pytorch.org/whl/cu121 || exit 2
cat > $W/relreq.txt <<R
transformers==4.56.0
tokenizers==0.22.2
timm==1.0.25
numpy==1.26.4
Pillow==11.3.0
huggingface-hub==0.36.2
safetensors==0.7.0
bddl==1.0.1
cloudpickle==2.1.0
easydict==1.9
gym==0.25.2
h5py==3.14.0
imageio[ffmpeg]==2.37.2
matplotlib==3.9.4
mujoco==2.3.7
robosuite==1.4.0
PyOpenGL==3.1.10
glfw==2.10.0
opencv-python==4.6.0.66
scipy==1.13.1
numba==0.60.0
llvmlite==0.43.0
tqdm
R
$P -m pip install -r $W/relreq.txt || exit 3
$P -m pip install --no-deps hf-libero==0.1.4 || exit 4
$P -m pip list --format=freeze > $W/relenv_pip.txt
$P -m pip check > $W/relenv_check.txt 2>&1
echo BUILD_DONE
