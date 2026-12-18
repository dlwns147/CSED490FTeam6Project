#!/bin/bash
# runs inside dlimp: runtime paths and fingerprints (E-0046 p2)
. /SSD/dl_imp_vla/renv.sh 2>/dev/null; export LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus
PY=/SSD/dl_imp_vla/env_plus/bin/python; S=/SSD/dl_imp_vla
echo "python: $PY"; $PY -c "import sys,torch,numpy,mujoco,robosuite,open_clip;print(sys.version.split()[0],'torch',torch.__version__,'cuda',torch.version.cuda,'numpy',numpy.__version__,'mujoco',mujoco.__version__,'robosuite',robosuite.__version__,'open_clip',open_clip.__version__)" 2>&1 | tail -1
$PY -c "import lerobot,sys;print('lerobot',getattr(lerobot,'__version__','?'),lerobot.__file__)" 2>&1 | tail -1
$PY - <<'P'
import torch
C=torch.load('/SSD/dl_imp_vla/ckpt/t2_l10_dagger3bcall.pt',weights_only=False,map_location='cpu')
print('ckpt keys:',{k:(v if not hasattr(v,'shape') and not isinstance(v,dict) else '..') for k,v in C.items() if k!='sd'})
P
for f in $S/ckpt/t2_l10_dagger3bcall.pt $S/feat/rn50sp_pca.npz $S/libero_cfg_plus/config.yaml $S/bench/libero_plus/libero/libero/benchmark/task_classification.json; do ls -l $f | awk '{print $5,$9}'; sha256sum $f | cut -c1-16; done
echo "open_clip RN50 weights (HF/torch cache):"; ls -l $S/hf/hub/models--timm--resnet50_clip.openai 2>/dev/null | head -3; find $S/hf $HOME/.cache -maxdepth 6 \( -name "*RN50*" -o -name "*resnet50_clip*" \) 2>/dev/null | head -5; echo "libero_cfg:"
echo "host: $(hostname) image: $(cat /etc/hostname)"; nvidia-smi --query-gpu=name,driver_version --format=csv,noheader | head -1
