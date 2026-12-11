#!/bin/bash
# One-time cluster setup (D-011): copy the staged assets and the actquant image from gs09:/NAS to /data-store1 and
# build the Singularity image. Runs on a CPU node (heavy disk work stays off the login node).
#   sbatch cluster/fetch_assets.sbatch [assets|image|all]
#SBATCH --job-name=pi_setup_fetch
#SBATCH --partition=cpu-max10
#SBATCH --qos=nogpu
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=logs/%x-%j.out
set -euo pipefail
what=${1:-all}
BASE=/data-store1/leesangjun/dl_imp_vla
SSHC="ssh -F $BASE/ssh_config -o BatchMode=yes -o ServerAliveInterval=30"   # compute nodes have their own ~/.ssh
STAGE=/NAS/SJ/dl_imp_vla_stage; TARIMG=/NAS/SJ/actquant_261212.tar
mkdir -p "$BASE/ssd" "$BASE/img"
echo "start $(date -Is) on $(hostname): $what"
if [ "$what" = assets ] || [ "$what" = all ]; then
  for t in hf dl_imp_vla_core; do
    $SSHC gs02-gs09 "cat $STAGE/$t.tar" | tar -x -C "$BASE/ssd" -f -
    echo "untarred $t $(date -Is)"
  done
  du -sh "$BASE/ssd"/* 
fi
if [ "$what" = image ] || [ "$what" = all ]; then
  T=/local-data/${USER}_tmp/sif; mkdir -p "$T"
  $SSHC gs02-gs09 "cat $TARIMG" > "$T/actquant_261212.tar"; echo "image tar copied $(date -Is)"
  SINGULARITY_TMPDIR=$T SINGULARITY_CACHEDIR=$T singularity build --force "$BASE/img/actquant_261212.sif" "docker-archive://$T/actquant_261212.tar"
  rm -rf "$T"; ls -la "$BASE/img"
fi
echo "EXIT 0 $(date +%s)"
