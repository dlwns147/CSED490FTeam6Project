The prereg hash matches the lock exactly — no tampering, and the S7 guard (valid prereg lock on the active experiment) is satisfied.

## Decision

**Context.** Iteration 1, S3 (hypothesis) just closed. The central problem C-0005 (plan-level name redirection does not survive closed loop) now has one leading, directly-testable mechanism — C-0006 (BCall's own pre-close supervision re-teaches the slot) — plus a cluster of competing hypotheses (C-0011 heading inflation, C-0012 capture failure, C-0013 motion substitution, C-0014 coverage, C-0015 geometry). The active experiment **E-0005 (P-PHASE)** is already locked and its gate 1 showed the swapped-layout plan switch jump 0.10→0.46 when BCall's pre-close supervision was removed — but **gate 2 (closed-loop) is unresolved**, and only an audited experiment can move C-0006 to supported/refuted (agreement cannot).

The highest information-per-GPU-hour action is to finish the locked experiment we have already committed to, not to open a new S1 diagnostic before reading it. Gate 2 directly measures C-0006's registered falsifier (closed-loop C_UNP − C_ρ1 upper bound < 0.10 with retained competence) and yields the paired named-start→lift tables that also bear on C-0011/C-0012 — at near-zero added cost (the g361 rollouts are queued). The paired-replan replay the synthesis ranks as the top *new* measurement is feasibility-unknown and is the natural S1 after S8 reads gate 2.

```vote
next: S7
focus: [C-0006, C-0005, C-0012]
reason: "Execute the locked E-0005 gate-2 closed-loop run; it tests C-0006's registered falsifier and yields the paired tables at near-zero added GPU-h."
est_cost_gpu_h: 3
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: false
escalate_reason: ""
```

Notes (non-blocking): gate 1 already failed the absolute promotion gate, so gate 2 runs for the mechanism/retention readout, not promotion. The P-PHASE recipe bundles supervision-removal with later-expert redistribution, closure masking and larger commanded magnitude, so a positive gate 2 supports C-0006 only at the recipe level, not as an isolated label-source mechanism — a scope limit, not a fatal flaw, and already reflected in the registered rule. Expected path: **S7 → S8** (analyze gate 2 against the prereg) → **S1** to design the paired-replan/coverage diagnostic, its question shaped by whether switching survived.