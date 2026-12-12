#!/bin/bash
# runs inside the Slurm container (cluster/job.sbatch): slurm_base_run.sh SHARD.jobs ; sequential, skips jobs whose --out exists
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs TRITON_LIBCUDA_PATH=/.singularity.d/libs TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1
export PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
cd /tmp; rc=0
while read -r line; do
  o=${line##*--out }; [ -s "$o" ] && continue; mkdir -p $(dirname $o)
  /SSD/dl_imp_vla/env/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0035/code/rt_eval_e35.py $line > "${o%.json}.log" 2>&1 || rc=1
done < $1
exit $rc
