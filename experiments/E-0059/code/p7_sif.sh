#!/bin/bash
# E-0059 p7: run a command inside the actquant image without a GPU (cpu-max10 node), paths as in cluster/job.sbatch. usage (project root): p7_sif.sh cmd...
SIF=/data-store1/leesangjun/dl_imp_vla/img/actquant_261212.sif; SSD_HOST=/data-store1/leesangjun/dl_imp_vla/ssd; ROOT_IN=/NAS/SJ/POSTECH/dl_imp/project
T=/local-data/${USER}_tmp; mkdir -p "$T" 2>/dev/null || T=/tmp/${USER}_tmp; mkdir -p "$T"; export SINGULARITYENV_TMPDIR=$T
singularity exec --cleanenv -B "$SSD_HOST":/SSD -B "$PWD":"$ROOT_IN" -B "$T" --pwd "$ROOT_IN" "$SIF" bash -c '[ -f scripts/renv.sh ] && . scripts/renv.sh; "$@"' _ "$@"
