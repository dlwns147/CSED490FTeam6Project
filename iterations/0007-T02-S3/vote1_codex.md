The best tested selector recovered the intended command on 79% of 360 LIBERO-Plus Spatial paraphrases, below the 95% threshold for board testing. Whether readers can uniquely recover those commands from the same text remains unknown. [OBS:current/synthesis.md]  
I vote for S1 (diagnostic design) on C-0029 (text-only command recovery). Preregister three blinded readers per item, each marking every compatible command before giving a best choice, with all ten choices available and no glossary. [INFER]  
One follow-up can distinguish C-0031 (a scene fact resolves the reference) from C-0035 (the wording omits a distinguishing detail). On ambiguous items with clear matched images, compare fresh image-assisted readers with fresh text-only readers and ask which visible fact resolves the choice or which referents still fit. [INFER]  
C-0036 (a source-key or scoring mismatch) can be checked independently by reconstructing saved predictions and scores while reader judgments are collected. [INFER]

```vote
next: S1
focus: [C-0029, C-0031, C-0035]
reason: "The best selector recovered 79% of intended commands, but human recovery is unknown. Three blinded judgments on each of 360 paraphrases can measure unique text-only recovery, and a matched-image comparison can test whether scene information resolves competing readings."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0036]
priority: normal
escalate: false
escalate_reason: ""
```