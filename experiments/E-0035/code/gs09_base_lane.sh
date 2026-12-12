#!/bin/bash
# runs inside gs09 dlimp: gs09_base_lane.sh RUN_ID GPU SHARD_NUM... ; same per-job command as slurm_base_run.sh, code from work/E-0035/code4 (copy of the login code)
RID=$1; GPU=$2; shift 2
unset CUDA_VISIBLE_DEVICES  # robosuite EGL needs MUJOCO_EGL_DEVICE_ID in CUDA_VISIBLE_DEVICES but software EGL has only device 0: leave all visible and put torch on cuda:$GPU via --dev
cd /NAS/SJ/POSTECH/dl_imp/project && . scripts/renv.sh
export MUJOCO_EGL_DEVICE_ID=0 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
W=/SSD/dl_imp_vla/work/E-0035; mkdir -p $W/basefull
s=$(date +%s); echo "START $s $(hostname) GPU=$GPU"; rc=0
cd /tmp
for k in "$@"; do
  while read -r line; do
    o=${line##*--out }; [ -s "$o" ] && continue; mkdir -p $(dirname $o)
    /SSD/dl_imp_vla/env/bin/python -W ignore $W/code4/rt_eval_e35.py ${line//--dev cuda:0/--dev cuda:$GPU} > "${o%.json}.log" 2>&1 || rc=1
  done < $W/basefull/shard$k.jobs
done
e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"$RID\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" > $W/basefull/$RID.end; exit $rc
