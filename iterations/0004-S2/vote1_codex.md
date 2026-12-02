I vote for **S1 (Diagnose)** to test C-0025, whether changing the named object redirects the next command after the robot starts moving. [INFER] In E-0010, an unaudited simulation with one training seed, the robot initially moved toward the named object in 82 of 100 trials where the name conflicted with the usual slot. Only 32 of those 82 trials produced a named first lift. [OBS:experiment/results/gate2_trajectories.txt][OBS:knowledge/claims.jsonl] The later heading averages include different sets of eligible episodes, so they leave open whether the name still steered an individual reach. [INFER]

At the first eligible replan after the initial eight actions, first reproduce the recorded command. Then change only the name, holding both camera views, observation history, queued actions and sampled noise fixed, and score steering from the pose where the new command can first act. [INFER] The replay is estimated to take under one GPU-hour if the saved inputs suffice. [OBS:current/synthesis.md]

Keep C-0026, the matched π0.5 and TurboVLA comparison on crossed trials, as a second diagnostic in S1. Split C-0027 (failures under perturbed starting poses) and C-0029 (whether readers can identify the intended command from a paraphrase), since each can proceed independently of the steering replay. [INFER]

```vote
next: S1
focus: [C-0025, C-0026]
reason: "Replaying the first moving decision under both names tests whether the instruction still steers the reach. Measuring named first lifts and placements for π0.5 and TurboVLA on the same crossed trials shows whether those systems share the failure."
est_cost_gpu_h: 5
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0027, C-0029]
priority: high
escalate: false
escalate_reason: ""
```