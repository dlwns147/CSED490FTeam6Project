#!/bin/bash
# usage (from the project root on the login node):
#   sbatch -p RTX3090 --gres=gpu:N -J pi_<E>-<run> cluster/job.sbatch <command...>
# Runs <command> inside the actquant image (Singularity) with the same paths as on GS11 / gs09:
#   $SSD_HOST -> /SSD (assets at /SSD/dl_imp_vla, HF cache at /SSD/huggingface), this checkout -> /NAS/SJ/POSTECH/dl_imp/project
# Site values: process/sites.md (block gsai-login-2). This project uses at most 4 GPUs at once across RTX3090 + RTXA5000 (D-013, D-014).
#SBATCH --job-name=pi_job
#SBATCH --partition=RTX3090,RTXA5000
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=12:00:00
#SBATCH --output=logs/%x-%j.out
set +e
# scripts/renv.sh replaces LD_LIBRARY_PATH (docker finds libcuda via ldconfig); Singularity --nv puts it in /.singularity.d/libs, re-added below.
SIF=${SIF:-/data-store1/leesangjun/dl_imp_vla/img/actquant_261212.sif}
SSD_HOST=${SSD_HOST:-/data-store1/leesangjun/dl_imp_vla/ssd}
ROOT_IN=/NAS/SJ/POSTECH/dl_imp/project
mkdir -p "$SLURM_SUBMIT_DIR/logs"
echo "host $(hostname) gpus $CUDA_VISIBLE_DEVICES start $(date -Is)"
T=/local-data/${USER}_tmp; mkdir -p "$T" 2>/dev/null || T=/tmp/${USER}_tmp; mkdir -p "$T"
export SINGULARITYENV_TMPDIR=$T
singularity exec --nv --cleanenv \
  -B "$SSD_HOST":/SSD -B "$SLURM_SUBMIT_DIR":"$ROOT_IN" -B "$T" \
  --pwd "$ROOT_IN" "$SIF" \
  bash -c '[ -f scripts/renv.sh ] && . scripts/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; "$@"' _ "$@"
rc=$?
echo "end $(date -Is)"; echo "EXIT $rc $(date +%s)"; exit $rc
