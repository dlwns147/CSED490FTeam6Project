I vote for **D (Design)**. The board and floating-point simulation disagreed on 28 of 210 LIBERO-Plus Spatial scenes tested once per system. C-0028 (whether those differences recur) and C-0050 (whether run variation explains them) can be tested by comparing fresh disagreement across systems with repeat disagreement within each system, sampling both original agreements and disagreements. [OBS:knowledge/claims.jsonl] [INFER]

Use recorded runtimes to size the repeats now. Board scheduling must wait until E-0029 (the paraphrase-policy board evaluation) finishes. A reproducible difference would justify testing C-0051 (execution timing) and C-0052 (inference implementation). [OBS:process/directives.md] [OBS:current/apply_log.md] [INFER]

For C-0013 (steering follows recent motion) and C-0015 (the usual slot attracts the reach), first check whether saved records reproduce the original command and contain opposite approaches to the same pose near the slot. C-0016 (the requested location is represented but weakly affects action) needs a location decoder, while C-0017 (training-seed variation inflates the grounding gain) needs independent fits. [OBS:current/synthesis.md] [INFER]

The principal investigator cancelled E-0022 (expert-versus-learner approach coverage) after its failed audit. The coverage hypothesis remains unresolved, and the cancellation resolves the earlier escalation request. [OBS:experiment/audit.json] [OBS:process/directives.md] [INFER]

```vote
next: D
focus: [C-0028, C-0050, C-0051, C-0052, C-0013, C-0015]
reason: "Design fresh within-system and cross-system repeats to test whether the same scenes consistently favor one system, and check whether changing the object name after opposite approaches to the same pose can distinguish motion-following from attraction to the usual slot."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0016, C-0017]
priority: normal
escalate: false
escalate_reason: ""
```