#!/bin/bash
# E-0022 capture driver. Two sources, one decision captured per episode (first eligible pre-close moving replan: gripper moved >= 2 mm from
# reset, pre-close, object bearings >= 15 deg apart at the post-queued-prefix pose), async E8 d2 nfe4, frozen decorrelated student (UNP) for
# every name query and for the 64-d agentview object-cell features; ExpertP drives the expert source and supplies the dual-name headings.
#   LEARNER: the frozen student rolls out on pinned resets init 60-64 (seed 9500), two crossed cells (s0B, s1A), 10 Object tasks x 5 resets.
#   EXPERT : ExpertP rolls out on HELD-OUT pinned resets init 35-44 (disjoint from the learner block), same two cells, 10 tasks x 10 resets.
# Pinned to cuda:1 (the other GPUs hold sibling sim jobs); -P 2 light processes share the 48 GB card. Sources renv.sh for MuJoCo/EGL + LIBERO.
set -e
ROOT=/NAS/SJ/POSTECH/dl_imp/project
. /SSD/dl_imp_vla/renv.sh
unset CUDA_VISIBLE_DEVICES
CAP=$ROOT/experiments/E-0022/results/cap
mkdir -p "$CAP"
cd "$ROOT"
PY=/SSD/dl_imp_vla/env/bin/python
DEV=${E22_DEV:-cuda:1}
JOBS=$ROOT/experiments/E-0022/code/capture.jobs
: > "$JOBS"
common="--policy sp --ckpt t2_obj_hmix_unp.pt --suite libero_object --v 0 --E 8 --d 2 --mode async --nfe 4 --seed 9500 --xinst"
for t in 0 1 2 3 4 5 6 7 8 9; do
  for cell in 0,B 1,A; do
    tag=s$(echo $cell | tr -d ',')
    echo "$common $cell --task $t --init0 60 --eps 5  --dev $DEV --e22 learner --e22cap $CAP --out $CAP/learner_${tag}_t$t.json" >> "$JOBS"
    echo "$common $cell --task $t --init0 35 --eps 10 --dev $DEV --e22 expert  --e22cap $CAP --out $CAP/expert_${tag}_t$t.json"  >> "$JOBS"
  done
done
echo "launching $(wc -l < "$JOBS") capture jobs on $DEV (-P ${E22_P:-2})"
xargs -P ${E22_P:-2} -L 1 $PY -W ignore "$ROOT/experiments/E-0022/code/rt_eval_e22.py" < "$JOBS" || true
echo "CAPTURE DONE: learner $(ls "$CAP"/e22_learner_*.npz 2>/dev/null | wc -l) npz, expert $(ls "$CAP"/e22_expert_*.npz 2>/dev/null | wc -l) npz"
