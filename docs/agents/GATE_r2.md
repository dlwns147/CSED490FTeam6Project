# Gate after round 2 (2026-12-01 06:55 UTC)

| Card | Claude | Codex | Status | First experiment |
|---|---|---|---|---|
| codex-4 feedback-Jacobian INT8 | ACCEPT (probe) | ACCEPT | **run** | offline e_A vs. e_J ranking of 5 heads on paired HEF / float frames. The g303 pairs lack robot state, so they are re-collected with state (30 LIBERO-10 episodes, needs the Pi's NPU) after Q-Pi37 |
| codex-3 adaptive flow steps | REVISE → headroom gate | ACCEPT gate, withdrew board run | **run (P-NFE, g316)** | NFE × delay factorial + privileged selector, 500 sim episodes |
| codex-2 + claude-1 camera-frame actions | ACCEPT merged | ACCEPT | **to implement** | BCVP base-frame vs. true-extrinsic camera-frame head, 130 sim episodes |
| codex-1 role-equivariant head | REVISE → two arms | ACCEPT revision | **to implement** | control vs. oracle-binding role head, 100 sim episodes |
| claude-2 sub-goal relabelling | — | REVISE | parked | would need a 200-segment label audit + oracle arm first; prior work close (CoTinyVLA 2607.25487) |
