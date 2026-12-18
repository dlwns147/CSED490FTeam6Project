#!/bin/bash
# Run first on the login node, from the project root:  bash cluster/preflight.sh      Changes nothing; light on the disk (names and sizes, no checksums).
# One line per check, OK or MISSING (missing, different or not reachable, with what to do). Exit = 0 if no MISSING, else 1.
cd "$(dirname "$0")/.." || exit 1; export GIT_OPTIONAL_LOCKS=0
BASE=${BASE:-/data-store1/leesangjun/dl_imp_vla}; A=$BASE/ssd; KIT=${KIT:-../../../ai-research-loop-template}; miss=0
ok() { echo "OK      $1"; }; no() { echo "MISSING $1"; miss=$((miss+1)); }
t() { local m=$1 fix=$2; shift 2; if "$@" >/dev/null 2>&1; then ok "$m"; else no "$m -> $fix"; fi; }

# code and records
t "project checkout (branch main)" "run from the project root, git checkout main" test "$(git rev-parse --abbrev-ref HEAD 2>/dev/null)" = main
c=$(git status --porcelain --untracked-files=no 2>/dev/null | wc -l); t "git: no uncommitted changes to tracked files ($c)" "commit or stash them before git pull" test "$c" = 0
gs=${GIT_SSH_COMMAND:-$(git config core.sshCommand || echo ssh)}; r=$(GIT_SSH_COMMAND="$gs -o BatchMode=yes -o ConnectTimeout=15" timeout 60 git ls-remote origin refs/heads/main 2>/dev/null | cut -c1-40); h=$(git rev-parse HEAD 2>/dev/null)
t "GitHub remote answers" "check the GitHub key of this account (ssh -T git@github.com)" test -n "$r"
t "git: at the remote's main (${h:0:7}, remote ${r:0:7})" "git pull --ff-only (or this checkout has commits that are not pushed)" test -n "$r" -a "$r" = "$h"
for f in E-0042 E-0043; do t "experiments/$f code" "not pushed from gs09 yet, or git pull" test -s experiments/$f/code/pool.py; done
for f in assets_manifest.tsv sync_assets.sbatch exp.sbatch exp_run.sh renv_slurm.sh job.sbatch; do [ -s cluster/$f ] || no "cluster/$f -> git pull"; done
t "pi.env present (content not read)" "copy it by hand from the gs09 checkout, never by git; only board work needs it" test -s pi.env
t "logs/ folder (Slurm cannot start a job without it)" "mkdir -p logs" test -d logs

# kit
w=$(sed -n 's/^- Kit: *\([0-9a-f]\{7,\}\).*/\1/p' CLAUDE.md | tail -1)
t "kit clone $KIT" "git clone the private ai-research-loop-template there" git -C "$KIT" rev-parse HEAD
t "kit clone holds version $w (CLAUDE.md)" "git -C $KIT pull --ff-only" git -C "$KIT" merge-base --is-ancestor "${w:-none}" HEAD
t "kit files in the checkout (PROCESS.md, hooks, scripts/watch.py, kit.sh, hourly.py)" "PROCESS.md 'Moving to another site', or bash cluster/bootstrap.sh $KIT" test -s PROCESS.md -a -s hooks/session-start.sh -a -s scripts/watch.py -a -s scripts/kit.sh -a -s scripts/hourly.py
t "scripts/kit.sh holds the 2-call limit (D-020)" "export RLOOP_MAX_CALLS_PROJECT=2 before starting the session" bash -c '[ "$RLOOP_MAX_CALLS_PROJECT" = 2 ] || grep -q "RLOOP_MAX_CALLS_PROJECT=2" scripts/kit.sh'
t "Codex CLI" "install or log in; without it Codex seats go to Claude" command -v codex

# Slurm, image
t "sbatch, squeue, scontrol" "this is not the Slurm login node" bash -c 'command -v sbatch && command -v squeue && command -v scontrol'
t "partitions RTX3090 and RTXA5000" "sinfo -s" bash -c 'sinfo -h -o %P | tr -d "*" | grep -qx RTX3090 && sinfo -h -o %P | tr -d "*" | grep -qx RTXA5000'
if command -v squeue >/dev/null; then q=$(squeue -h -u "$USER" -o '%j %T' 2>/dev/null | grep -c '^pi_'); ok "Slurm queue read: $q job(s) of this project named pi_* (at most 4 GPUs together)"; fi
t "image $BASE/img/actquant_261212.sif" "sbatch --mem=100G cluster/fetch_assets.sbatch image" test -s "$BASE/img/actquant_261212.sif"
t "ssh config for compute nodes $BASE/ssh_config" "needed by sync_assets.sbatch: copy the gs02-gs09 entry of ~/.ssh/config" test -s "$BASE/ssh_config"
t "gs09 answers by ssh (alias gs02-gs09)" "see process/site_notes.md gs09-dlimp (hung mux); only the sync and board work need it" timeout 30 ssh -o BatchMode=yes -o ControlPath=none -o ConnectTimeout=15 gs02-gs09 true

# assets: the 2026-12-12 copy (what E-0041 to E-0043 and training read), then the manifest by name and size
D=dl_imp_vla; HF=huggingface
for f in $D/renv.sh $D/env/bin/python $D/env_plus/bin/python $D/gl/lib $D/magick/lib $D/libero_cfg/config.yaml $D/libero_cfg_plus/config.yaml \
  $D/env/lib/python3.11/site-packages/libero/libero/assets $D/bench/libero_plus/libero/libero/assets $D/data/lerobot_libero/data $D/data/lerobot_libero/meta/tasks.parquet \
  $D/ckpt/t2_ours_para_t.pt $D/ckpt/t2_l10_dagger3bcall.pt $D/ckpt/x4dn3_student.pt $D/rt/g339_names.json $D/baselines/pi05_site $D/baselines/turbovla \
  $HF/.hf/hub/models--timm--resnet50_clip.openai $HF/local/dinov3-vitb16-arch/model.safetensors $HF/local/paligemma-tokenizer/tokenizer.json $HF/lerobot/pi05_libero_finetuned/model.safetensors; do
  t "asset (12-12 copy) $f" "copy it from gs09:/SSD/sj_dl_imp/$f; not in the manifest because it was staged on 12-12" test -e "$A/$f"; done
while IFS=$'\t' read -r p n s why; do case $p in ''|\#*) continue;; esac
  x=$(stat -Lc %s "$A/$p" 2>/dev/null); if [ -z "$x" ]; then no "asset (manifest) $p -> sbatch cluster/sync_assets.sbatch"; elif [ "$x" = "$n" ]; then ok "asset (manifest) $p (size only)"; else no "asset (manifest) $p has $x bytes, manifest $n -> sync_assets.sbatch reports it as DIFFERS"; fi
done < cluster/assets_manifest.tsv
echo "$miss MISSING"; [ $miss = 0 ]
