#!/bin/bash
# Pull exactly the files of cluster/assets_manifest.tsv from gs09 into the cluster's asset folder (CPU node; no GPU). From the project root:
#   sbatch cluster/sync_assets.sbatch            fetch what is missing      |   sbatch cluster/sync_assets.sbatch --replace    also replace files that differ
# Every file ends as one line: HAVE (there, checksum right) · FETCHED · DIFFERS (there with other content: left alone, reported) · REPLACED (old one kept as
# <file>.old-<job>) · FAILED. Interrupted: submit again; a partial <file>.part-<sum> is continued at its last byte. A file takes its final name only after its sha256 is right.
# Exit: 0 all right · 3 not enough space · 5 some FAILED · 6 some DIFFERS.  Tests: DST, REMOTE (a command that runs its last argument on the source), SRC, MANIFEST.
#SBATCH --job-name=pi_sync_assets
#SBATCH --partition=cpu-max10
#SBATCH --qos=nogpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=12:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --open-mode=append
#SBATCH --requeue
#SBATCH --dependency=singleton
set -uo pipefail
BASE=/data-store1/leesangjun/dl_imp_vla; DST=${DST:-$BASE/ssd}; SRC=${SRC:-/SSD/sj_dl_imp}; MANIFEST=${MANIFEST:-cluster/assets_manifest.tsv}
REMOTE=${REMOTE:-ssh -F $BASE/ssh_config -o BatchMode=yes -o ControlPath=none -o ServerAliveInterval=30 gs02-gs09}   # compute nodes have their own ~/.ssh
REPLACE=0; [ "${1:-}" = --replace ] && REPLACE=1; TAG=${SLURM_JOB_ID:-$$}; nh=0; nf=0; nd=0; nr=0; bad=0
[ -s "$MANIFEST" ] || { echo "no $MANIFEST: submit from the project root"; echo "EXIT 2"; exit 2; }
[ -d "$DST/dl_imp_vla" ] || { echo "no $DST/dl_imp_vla: wrong assets root"; echo "EXIT 2"; exit 2; }
size() { stat -Lc %s "$1" 2>/dev/null || echo 0; }
right() { [ "$(size "$1")" = "$2" ] && [ "$(sha256sum < "$1" | cut -d' ' -f1)" = "$3" ]; }
echo "start $(date -Is) on $(hostname): $(grep -vc '^#' "$MANIFEST") files -> $DST"
need=0; while IFS=$'\t' read -r p n sum why; do case $p in ''|\#*) continue;; esac
  [ -e "$DST/$p" ] || need=$((need + n - $(size "$DST/$p.part-${sum:0:8}"))); done < "$MANIFEST"
free=$(($(df --output=avail -B1 "$DST" | tail -1))); echo "to fetch $((need/1000000)) MB, free $((free/1000000)) MB (a quota may be lower)"
[ $free -gt $((need + 2000000000)) ] || { echo "not enough space"; echo "EXIT 3"; exit 3; }
fetch() {   # path bytes sha256 -> $part holds the checked file
  part=$DST/$1.part-${3:0:8}; mkdir -p "$(dirname "$part")"; local try have
  for try in 1 2 3 4 5 6; do
    have=$(size "$part"); [ "$have" -gt "$2" ] && { rm -f "$part"; have=0; }
    [ "$have" -gt 0 ] && echo "  continue at byte $have of $2"
    [ "$have" -lt "$2" ] && $REMOTE "tail -c +$((have + 1)) -- '$SRC/$1'" >> "$part" < /dev/null
    [ "$(size "$part")" -lt "$2" ] && { echo "  connection ended at byte $(size "$part") of $2 (try $try)"; sleep "${WAIT:-20}"; continue; }
    right "$part" "$2" "$3" && return 0
    echo "  wrong checksum (try $try): fetched again from the start"; rm -f "$part"
  done; return 1; }
while IFS=$'\t' read -r p n sum why; do case $p in ''|\#*) continue;; esac
  f=$DST/$p
  if [ -e "$f" ] || [ -L "$f" ]; then
    if right "$f" "$n" "$sum"; then echo "HAVE $p"; nh=$((nh+1)); continue; fi
    if [ $REPLACE = 0 ]; then echo "DIFFERS $p (here $(size "$f") bytes, manifest $n): left as it is"; nd=$((nd+1)); continue; fi
    fetch "$p" "$n" "$sum" || { echo "FAILED $p (old file untouched)"; bad=$((bad+1)); continue; }
    mv "$f" "$f.old-$TAG" && mv -n "$part" "$f" && echo "REPLACED $p (old one: $f.old-$TAG)" && nr=$((nr+1)); continue
  fi
  if fetch "$p" "$n" "$sum" && mv -n "$part" "$f" && [ ! -e "$part" ]; then echo "FETCHED $p $(date +%T)"; nf=$((nf+1)); else echo "FAILED $p"; bad=$((bad+1)); fi
done < "$MANIFEST"
rc=0; [ $nd -gt 0 ] && rc=6; [ $bad -gt 0 ] && rc=5
echo "have $nh fetched $nf replaced $nr differs $nd failed $bad"; echo "EXIT $rc $(date +%s)"; exit $rc
