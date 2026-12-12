#!/bin/bash
# call 5: gs09_base_lane5.sh RUN_ID GPU : drain the unfinished base jobs of shards 4-11 (reverse shard order), skipping outputs that exist or hold a mkdir lock.
RID=$1; GPU=$2
unset CUDA_VISIBLE_DEVICES
cd /NAS/SJ/POSTECH/dl_imp/project && . scripts/renv.sh
export MUJOCO_EGL_DEVICE_ID=0 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONPATH=/NAS/SJ/POSTECH/dl_imp/project/rt_gate:$PYTHONPATH
W=/SSD/dl_imp_vla/work/E-0035; s=$(date +%s); echo "START $s $(hostname) GPU=$GPU"; rc=0
cd /tmp
for k in 11 10 9 8 7 6 5 4; do
  while read -r line; do
    o=${line##*--out }; [ -s "$o" ] && continue
    mkdir "$o.lock" 2>/dev/null || continue
    /SSD/dl_imp_vla/env/bin/python -W ignore $W/code4/rt_eval_e35.py ${line//--dev cuda:0/--dev cuda:$GPU} > "${o%.json}.log" 2>&1 || rc=1
  done < $W/basefull/shard$k.jobs
done
e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"$RID\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" > $W/basefull/$RID.end
