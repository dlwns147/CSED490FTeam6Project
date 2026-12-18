# Slurm only: cluster/exp.sbatch binds this file over /SSD/dl_imp_vla/renv.sh, which the experiments' env.sh files source. renv.sh replaces
# LD_LIBRARY_PATH and so drops the NVIDIA libraries that Singularity --nv puts in /.singularity.d/libs; here they are added back.
. /NAS/SJ/POSTECH/dl_imp/project/scripts/renv.sh   # identical to the assets' renv.sh (compared 2026-12-18)
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs TRITON_LIBCUDA_PATH=/.singularity.d/libs TRITON_CACHE_DIR=${TMPDIR:-/tmp}/triton_${SLURM_JOB_ID:-0}
