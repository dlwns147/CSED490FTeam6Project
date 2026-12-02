I reviewed the diagnostic synthesis and the experiment queue. The main thread has pending tests for instruction steering after motion starts, matched policy baselines, and expert coverage, with no results in its inbox. [OBS:PROMPT.md] [OBS:current/synthesis.md]
I vote for S3 (Hypothesis) on C-0028 (whether board and simulation disagree reproducibly on individual trials). The Raspberry Pi and simulation disagreed on 28 of 210 matched LIBERO-Plus Spatial trials, with one run per trial in each system, so we do not yet know whether those disagreements recur. [OBS:knowledge/claims.jsonl]
The next stage can sharpen predictions for repeatable deployment differences, execution timing, and ordinary run-to-run variation before committing scarce board time. That work can proceed while the grounding diagnostics run. [INFER]

```vote
next: S3
focus: [C-0028]
reason: "For C-0028 (whether Raspberry Pi and simulation disagreements recur on the same benchmark trials), formulate distinct predictions for repeatable deployment differences, execution timing, and run-to-run variation so a small repeat study can distinguish them while the instruction-grounding diagnostics run."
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