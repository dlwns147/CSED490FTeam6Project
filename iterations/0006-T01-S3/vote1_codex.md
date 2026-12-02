C-0027 (low success from perturbed robot starts) rests on 20 placements in 30 board episodes, one per scene, with no nominal-start run on those same scenes. [OBS:context/selection_line_queue.md]  
The cause remains unknown. S1 should first check whether the actual starting poses and object positions can be reconstructed, then preregister repeated nominal-versus-perturbed runs with the scene, instruction, timing and policy noise matched within each pair. [INFER]  
The same runs can test C-0040 (shared scene difficulty) through paired placement outcomes and distinguish C-0037 (faulty opening commands) from C-0038 (posture-limited motion) by comparing commanded and realized gripper displacement where the poses provide a discriminating comparison. [INFER]  
C-0043 (failures shared with the teacher) can proceed independently by checking whether the planned π0.5 evaluation saved outcomes and realized starts for the same scenes. Matching failures would establish shared behavior only. [OBS:context/selection_line_queue.md] [INFER]

```vote
next: S1
focus: [C-0027, C-0037, C-0038, C-0040]
reason: "Comparing the same scenes from verified nominal and perturbed starts tests whether the starting pose changes placement success. Recording the opening command and actual gripper motion can show where the reach first goes wrong."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0043]
priority: normal
escalate: false
escalate_reason: ""
```