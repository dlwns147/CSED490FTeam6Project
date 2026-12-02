[OBS:experiment/results/gate2_p_mix.txt] Unaudited E-0010 reports a 19-point closed-loop switching gain [10, 29], but both trained heads achieve 74% nominal placement against frozen BCall’s 100% and fail the board-promotion gate.  
[OBS:knowledge/claims.jsonl] C-0019 predicts a ≥10-point gain in unconditional named first lifts in swapped cell 1A, yet its interval-based falsifier uses pooled switching.  
[INFER] S5 should align the prediction and falsifier on the same 1A outcome and check whether matching post-clipping planar speed, heading supervision, and training dose isolates the contribution of BCall’s remaining motor channels. This review needs no new fit or board run.

```vote
next: S5
focus: [C-0019]
reason: "[INFER] Review whether C-0019 can distinguish a motor-profile benefit from slower reaches using a matched control and one consistent primary outcome."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The pooled switching contrast cannot falsify the stated 1A named-first-lift prediction."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: false
escalate_reason: ""
```