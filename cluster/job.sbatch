#!/bin/bash
# usage: sbatch [--partition=..] [--account=..] cluster/job.sbatch <command...>
#SBATCH --job-name=dlimp
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=12:00:00
#SBATCH --output=logs/%x-%j.out
set -e; cd "$SLURM_SUBMIT_DIR"; [ -f scripts/renv.sh ] && . scripts/renv.sh
echo "host $(hostname) gpus $CUDA_VISIBLE_DEVICES start $(date -Is)"; "$@"; echo "end $(date -Is)"
