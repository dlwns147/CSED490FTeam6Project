#!/bin/bash
# diagnose CUDA init in the Slurm container (E-0032 call 4)
echo "CVD=[$CUDA_VISIBLE_DEVICES] NVCVD=[$NVIDIA_VISIBLE_DEVICES]"; nvidia-smi -L; free -g | head -2
P=/NAS/SJ/POSTECH/dl_imp/project; cd $P
. /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs
echo "-- A: CVD kept"; /SSD/dl_imp_vla/env/bin/python -c "import torch;print(torch.cuda.is_available(),torch.cuda.device_count());torch.cuda.set_device('cuda:0');print('ok')" 2>&1 | tail -n 2
unset CUDA_VISIBLE_DEVICES
echo "-- B: CVD unset"; /SSD/dl_imp_vla/env/bin/python -c "import torch;print(torch.cuda.is_available(),torch.cuda.device_count());torch.cuda.set_device('cuda:0');print('ok')" 2>&1 | tail -n 2
echo "-- C: PYTHONPATH pi05_site"; PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site /SSD/dl_imp_vla/env/bin/python -c "import torch;torch.cuda.set_device('cuda:0');print('ok')" 2>&1 | tail -n 2
