```plan
goal: "D2"
question: "On tasks 2, 6, 8 and 9 with the plate moving at 10 cm/s, is our policy ahead of both TurboVLAs at Pi timing on fresh cells, in success and in completions per minute?"
theory: "a 0.1 s decision against 1.2 s means less open-loop motion per decision and fewer waits: completions per minute should gain more than success; placing errors after release are common to all arms"
method: "none"
baseline: "TurboVLA-BC 51 of 60 and released TurboVLA 45 of 60 at Pi timing, ours 53 (E-0043/results/full/stage.md, tasks 2, 6, 8, 9); on ten used cells 8, 7 and ours 7 (E-0058/results/probes/p4.md)"
measures: "success at 60 s and completions per minute, plate moving to the end, bowl at rest, 3 s stay; confirmed: G-13, G-15"
prediction: "completions per minute: ours ahead by a quarter or more; success: none, earlier intervals include zero"
steps:
- {id: S1, kind: "prereg", does: "the simulation comparison of the three Pi arms on 40 fresh cells (ten per task, inits from the 1 cm list, none used for choice or training) and 40 sealed ones for the board; fixes the precision reference (fp32 throughout, as on the Pi), the text features, the fixtures (same reset seed for all arms), the scorer's end of time, equal task weights, paired task bootstrap; pi0.5 named as a fourth arm that joins once qualified", advances: "design", branches: ["independent review passes -> S2", "a validity objection stands -> replan"], cost: "0 GPU-h / 2 calls"}
- {id: S2, kind: "first_test", does: "the three Pi arms in simulation at their measured Pi delays on the 40 cells", advances: "test", branches: ["ours ahead of both on success and on completions per minute -> S3", "level or behind on either -> replan"], cost: "2 GPU-h / 2 calls"}
- {id: S3, kind: "probe", does: "official openpi pi0.5 on a quiet host: same inputs and noise through direct inference and our server in one process, then after a restart; one repair (deterministic kernels, one stored compile cache); timing; then two used units on one clock with all four arms, Pi arms one after the other", advances: "test", branches: ["repeats or is bounded by a written rule, and the clock log is clean -> S4", "neither after one repair -> replan"], cost: "2 GPU-h / 0.5 board-h / 1 call"}
- {id: S4, kind: "first_test", does: "pi0.5 on the simulation cells, then the 40 sealed cells live, Pi arms one after the other, pi0.5 on the GPU; reported whatever the ranking", advances: "test", branches: ["complete and audited -> stop", "incomplete -> replan"], cost: "5 GPU-h / 8 board-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "none of D2"
failed_before: ["both registered moving panels were inconclusive, E-0043/audit_1.md", "openpi's traces differ between server starts, E-0058/results/probes/p4.md"]
against: ["ours 7, released 7, BC 8, pi0.5 9 and 10 of ten used cells: no sign of a lead in success", "the earlier lead over BC was 2 of 60", "four tasks give wide intervals"]
alternative: "qualify pi0.5 first as the last plan did: it costs a call and a board slot before the question that can end D2"
answer: "none"
```
