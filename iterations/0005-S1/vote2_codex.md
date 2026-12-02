I vote for S3 (hypothesis formulation) on C-0028, which asks whether the Raspberry Pi and floating-point simulation repeatedly disagree on the same LIBERO-Plus Spatial trials. With one run per system on each of 210 trials, 28 outcomes disagreed, yet the board’s aggregate success rate was only 1.0 percentage point below simulation. Those runs leave repeatability unknown. [OBS:knowledge/claims.jsonl]

First compare independent repeats within each system with the direction of disagreement across systems. Use fresh paired seeds and include originally concordant trials to guard against selection on the first outcomes. Then ask whether replaying the board’s measured execution timing in simulation reduces any recurring gap. A residual gap would motivate a separate deployment comparison with timing held fixed. [INFER]

The experiment inbox is empty. The running instruction-grounding experiments already include exploratory checks of incoming motion and slot proximity, so their overlap and replay results can inform whether a separate causal diagnostic is warranted. [OBS:STATE.yaml] [OBS:current/synthesis.md] [INFER]

```vote
next: S3
focus: [C-0028]
reason: "For C-0028 (whether Raspberry Pi and floating-point simulation disagree reproducibly on the same benchmark trials), formulate distinct predictions for run-to-run variation, execution timing, and persistent deployment differences while the instruction-grounding experiments run."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```