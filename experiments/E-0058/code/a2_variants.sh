#!/bin/bash
# Part A step 2 follow-ups, released evaluator unchanged: task 5 x 10 in fp32 (GPU 0), task 5 with video (GPU 3, 2 episodes), task 5 with seed 0 (GPU 2)
W=/SSD/dl_imp_vla/work/E-0058; cd $W
bash code/rel_eval.sh 0 5 10 v_fp32_t5 fp32 > rel/v_fp32_t5.out 2>&1 &
bash code/rel_eval.sh 3 5 2 v_video_t5 bf16 --save_video true --video_out_path $W/rel/video > rel/v_video_t5.out 2>&1 &
wait
