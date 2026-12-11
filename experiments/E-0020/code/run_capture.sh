#!/bin/bash
# E-0020 capture driver: re-run the frozen UNP (decorrelated E-0010) student on the two crossed cells (s0B, s1A), 10 tasks x 5 resets each
# (init 60-64, seed 9500), async E8 d2 nfe4 -- the exact g363 UNP crossed-cell panel -- with NAMEPROBE on so each episode records the
# dual-name first-executable-action probe at the reset decision and the first eligible moving replan. 3-way GPU parallelism (cuda:0,1,2;
# the board job holds cuda:3). Sources renv.sh for the MuJoCo/EGL + LIBERO env, exactly as rt_run_exp.sh does.
set -e
ROOT=/NAS/SJ/POSTECH/dl_imp/project
. /SSD/dl_imp_vla/renv.sh
unset CUDA_VISIBLE_DEVICES
export NAMEPROBE=$ROOT/experiments/E-0020/results/cap
mkdir -p "$NAMEPROBE"
cd "$ROOT"
PY=/SSD/dl_imp_vla/env/bin/python
xargs -P 3 -L 1 $PY -W ignore "$ROOT/experiments/E-0020/code/rt_eval_probe.py" < "$ROOT/experiments/E-0020/code/capture.jobs"
echo "CAPTURE DONE: $(ls "$NAMEPROBE"/hmu_*.json 2>/dev/null | wc -l) json, $(ls "$NAMEPROBE"/exp_*.npz 2>/dev/null | wc -l) sidecar npz"
