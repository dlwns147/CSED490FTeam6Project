#!/bin/bash
# p3 Part B intervention: task 5, inits 0-9, released checkpoint, bf16, released evaluator + pose shim (p3_pose_shim.py), hardware EGL in both stacks.
#  A ours/none  B ours/bowl at the release env's settled pose  C rel/none  D rel/bowl at our stack's settled pose
W=/SSD/dl_imp_vla/work/E-0058; D=$W/p2b; s=$(date +%s); echo "START $s $(hostname)"; T=$(python3 -c "import json;print(json.load(open('$D/ours_t5.json'))['target'])"); mkdir -p $W/pose; rm -f $W/pose/trace_*.jsonl
REL=/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth
run_ours() { P3_OBJ=$T P3_POSE=$2 P3_TRACE=$W/pose/trace_$1.jsonl RUNPY=p3_run.py bash $W/code/p3_ours_eval.sh $3 5 10 p3_pose_$1 bf16 > $W/rel/p3_pose_$1.out 2>&1; }
run_rel() { P3_OBJ=$T P3_POSE=$2 P3_TRACE=$W/pose/trace_$1.jsonl GL=egl RUNPY=p3_run.py bash $W/code/p3_rel_eval2.sh $3 5 10 p3_pose_$1 bf16 > $W/rel/p3_pose_$1.out 2>&1; }
run_ours A_ours_none "" 4 & run_ours B_ours_relpose $D/pose_rel_t5.json 5 & run_rel C_rel_none "" 6 & run_rel D_rel_ourspose $D/pose_ours_t5.json 7 & wait
echo "EXIT 0 $(date +%s)"
