#!/bin/bash
# One-time cluster setup (D-011): copy the staged assets and the actquant image from gs09:/NAS to /data-store1 and
# build the Singularity image. Runs on a CPU node (heavy disk work stays off the login node).
#   sbatch cluster/fetch_assets.sbatch [assets|image|all]
#SBATCH --job-name=pi_setup_fetch
#SBATCH --partition=cpu-max10
#SBATCH --qos=nogpu
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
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
  T=$BASE/tmp/sif; mkdir -p "$T"
  [ -s "$T/actquant_261212.tar" ] || { $SSHC gs02-gs09 "cat $TARIMG" > "$T/actquant_261212.tar"; echo "image tar copied $(date -Is)"; }
  # /data-store1 refuses xattr calls (unpriv.lclearxattrs: permission denied): unpack on node-local disk;
  # on CPU nodes that is tmpfs (RAM): submit the image step with --mem=100G.
  B=""; for d in /local-data /scratch /tmp /dev/shm; do mkdir -p "$d/${USER}_sif" 2>/dev/null || continue
    a=$(df --output=avail -BG "$d" | tail -1 | tr -dc 0-9); [ "${a:-0}" -ge 60 ] && { B=$d/${USER}_sif; break; }; done
  echo "build tmp: ${B:-none}"; df -h /local-data /tmp /dev/shm 2>/dev/null || true
  [ -n "$B" ] || { echo "EXIT 3 no node-local dir with 60 GB"; exit 3; }
  SINGULARITY_TMPDIR=$B SINGULARITY_CACHEDIR=$B singularity build --force "$BASE/img/actquant_261212.sif" "docker-archive://$T/actquant_261212.tar"
  rm -rf "$B"; [ -s "$BASE/img/actquant_261212.sif" ] && rm -rf "$T"; ls -la "$BASE/img"
fi
echo "EXIT 0 $(date +%s)"
