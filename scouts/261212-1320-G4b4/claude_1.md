I found one gap worth proposing. A paper from three days ago changes the distillation row of the frontier: the current top method there (on-policy distillation that matches the teacher's velocity) now looks like the wrong baseline.

```first_pass
first_pass:
- {question: "Does a ≤20M edge student gain on robot-state shift (LIBERO-Plus Robot-init, then PRO Position) from on-policy distillation, i.e. π0.5 action-chunk labels at states the student itself visits (PAD-style)? Or does an offline teacher-rollout set over the same perturbed starts, at the same teacher-query budget, match it? PAD (arXiv:2612.14407) shows this kind of on-policy distillation beats velocity-matching OPD on large students with a teacher fine-tuned on Plus. That leaves open whether student-state labelling or plain perturbed-state coverage carries the gain, and whether it survives a 20M student with an int8 encoder and a nominal teacher.",
   source: "arXiv:2612.14407 (PAD, v1 09 Dec 2026), Plus held-out 504 instances: PAD 56.4 vs velocity OPD 10.5 vs initial student 12.7 vs teacher 72.4. Robot family: PAD 41.0, velocity OPD 9.0 (below the 13.5 initial student), teacher 54.2. Teacher-only rollouts (β=1) 43.8 overall. No offline BC baseline, teacher queries not matched, sim only, students π0.5-sized. Frontier row A2 still ranks velocity OPD (FastOPD / MT-OPD) #1 and names as its open rival 'on-policy correction on the student's own robot states'. areas.md: E-0029 paraphrase head 187/210 on the board, Robot-init hardest (21/30); E-0027: π0.5 solves 5 of BCall's 8 board Robot-init failures, so the gap is on the student side.",
   rival: "Data-coverage account (frontier row A 'strongest rival': gains come from matching training data to the benchmark's perturbation families; Princeton thesis: teacher rollouts 51.8→63.9). It predicts that offline π0.5 rollouts from the same perturbed Plus-train starts (β=1), at equal teacher queries, equal the on-policy arm on held-out Robot-init and the 210 cells, with any edge inside the CI. PAD's account predicts the on-policy arm wins, and wins mostly on Robot-init and post-lift failures, which are the states a 20M student drifts into. A third outcome, capacity / int8 limit: both arms ≈ the current paraphrase head, so the deficit lies in the student's representation and neither data recipe fixes it.",
   test: "Same 9.5M int8 Hailo encoder + 12M flow head, so latency and energy per decision are identical by construction. Matched at about 6e4 π0.5 queries and ≤12 GPU-h on gs09. Training starts come from Plus Robot-init / Layout / Camera instances disjoint from the 210 board cells. Arms: (A) β=1 offline teacher rollouts plus BC (the eligible strongest data recipe); (B) on-policy mixed-rollout labelling (teacher chunk at every visited state, β annealed); (C) the E-0029 paraphrase head as is. Sim screen first, on the 210-cell set plus 30 Robot-init cells. Then the board on the 210 cells and Robot-init cells, with paired cluster bootstrap (20k, seed 20261201). WIN for B: B−A and B−C both have lower CI bound >0 on the board, so adopt on-policy distillation as the student recipe and replace frontier A2 #1. A≈B>C: perturbed-state teacher coverage is enough, so adopt the cheaper offline recipe and the A2 rival is refuted for edge students. A≈B≈C: the residual is set by capacity / encoder, which closes distillation-data work on this row. Secondary read only, not part of WIN: are the 5 teacher-solvable E-0027 Robot-init failures the ones B fixes, and do the 3 shared failures stay failed?"}
leads:
- LIBERO-PRO (row H): there is still no PRO success measured on a CPU/NPU board with energy. A 20-cell board baseline of the E-0029 head is a measurement, not a question, but every PRO gap needs it first.
- Robot-init: the teacher is weakest there too (PAD teacher 54.2; PIVOT-Q original GR00T Init 40.8; G-PSMR proprio debiasing gain only +2.0 at ≥0.35 rad). Motubrain 2.0's 94.2 is the only published counterexample, and what produces it is unverified. Worth checking before any Robot-init method is proposed.
- PIVOT-Q (arXiv:2610.05745) does on-policy recovery of a quantized student from its full-precision self: it tied all-state distillation (FSD) on average and fell below it on Init (36.25 vs 39.17). That is weak evidence that selecting sparse vulnerable states does not help on robot-state shift.
```

```searches
searches:
- {query: "on-policy distillation VLA student DAgger teacher labels robot initial state perturbation LIBERO-Plus December 2026", where: "web / arXiv", hits: ["arXiv:2612.14407 Physical-Action Distillation", "arXiv:2610.00317 DriftOPD", "arXiv:2612.03077 On-Policy Distillation for Compact VLM Planners", "arXiv:2610.05745 Think Before You Distill (PIVOT-Q)"], open: "no on-policy vs offline teacher-rollout comparison at matched teacher queries; no ≤20M student; no hardware"}
- {query: "LIBERO-PRO small VLA December 2026 arXiv position task perturbation", where: "web", hits: ["arXiv:2510.03827 LIBERO-PRO (v2 2026-05)"], open: "no new small-model PRO result found beyond the map"}
- {query: "robot initial state perturbation robustness VLA LIBERO-Plus method proprioception joint configuration 2026", where: "web", hits: ["arXiv:2510.13626 LIBERO-Plus (CVPR 2026)"], open: "no method paper targeting Robot-init found; perturbation = random initial joint offsets 0.1-0.5"}
- {query: "LIBERO-Plus robot initial state failure analysis early trajectory compounding error distillation student teacher 2026", where: "web", hits: ["arXiv:2610.40026 RoboSeed", "arXiv:2609.28952 RoboRecover"], open: "no work links Robot-init failures to distillation or compounding error"}
refs:
- {id: "arXiv:2612.14407", title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers", url: "https://arxiv.org/html/2612.14407", checked: "2026-12-12"}
- {id: "arXiv:2610.05745", title: "Think Before You Distill: Generalization Recovery in Quantized VLAs via Selective Policy Distillation", url: "https://arxiv.org/html/2610.05745", checked: "2026-12-12"}
- {id: "arXiv:2610.00317", title: "DriftOPD: Sequence-Level Reverse-KL Distillation for One-Step VLA Policies", url: "https://arxiv.org/html/2610.00317v1", checked: "2026-12-12"}
- {id: "arXiv:2612.03077", title: "On-Policy Distillation for Compact VLM Planners in Physical Harnesses", url: "https://arxiv.org/html/2612.03077v1", checked: "2026-12-12"}
- {id: "arXiv:2610.40026", title: "RoboSeed: Multidimensional Evaluation of Vision-Language-Action and World-Action Models", url: "https://arxiv.org/pdf/2610.40026", checked: "2026-12-12"}
- {id: "arXiv:2609.28952", title: "RoboRecover: Benchmarking Robot Policy Recovery under Execution Deviations", url: "https://arxiv.org/pdf/2609.28952", checked: "2026-12-12"}
papers:
- {id: "arXiv:2612.14407", title: "Physical-Action Distillation (PAD)", date: "2026-12", result: "Plus held-out 504 (LIBERO-Long instances): PAD 56.4 vs velocity OPD 10.5 vs initial student 12.7 vs Plus-trained π0.5 teacher 72.4. Robot 41.0 / 9.0 / 13.5 / 54.2. Teacher-only rollouts β=1: 43.8. About 6e4 teacher queries, 4 h on 8×H100", assumption: "teacher and student share the controller; teacher queryable at visited states; teacher fine-tuned on Plus", endpoint: "LIBERO / LIBERO-Plus success, π0.5-sized students, sim", open: "no offline BC baseline at matched queries; velocity OPD not matched (24 vs 64 updates per epoch); small students, hardware and PRO untested; single runs", contradicts: "arXiv:2610.02832, arXiv:2610.21522 (velocity OPD as best on-policy route)"}
- {id: "arXiv:2610.05745", title: "PIVOT-Q: Think Before You Distill", date: "2026-10", result: "GR00T-N1.5+QuantVLA on Plus: avg 66.43 quantized → 75.65 PIVOT-Q (20% states) vs 74.05 FSD all-states. Init 35.00 → 36.25 vs FSD 39.17 (original 40.83). Ties FSD on π0.5 (93.27)", assumption: "full-precision self is the teacher; vulnerable states found by teacher-student discrepancy", endpoint: "Plus per-category success, quantized large VLAs, sim", open: "recovery and evaluation share perturbation configs (no held-out); Init not recovered", contradicts: ""}
- {id: "arXiv:2610.00317", title: "DriftOPD", date: "2026-10", result: "teacher-free, rollout-free one-step distillation (drift loss plus frozen Q critic). Per the search summary, success on Plus tracks perturbation type more than distillation method (camera ~71, lighting ~98)", assumption: "offline demos plus approximate critic", endpoint: "LIBERO-Plus 10,030 instances × 1 episode; RoboCasa; real kit", open: "per-family table not read; λ=1 collapses", contradicts: ""}
```

**What the PAD paper shows** ([arXiv:2612.14407](https://arxiv.org/html/2612.14407), posted 9 Dec 2026):
- **The method:** PAD has the π0.5 teacher label the action chunk it would take at states the student visits during its own rollouts, and trains the student on those labels.
- **The results:** On held-out LIBERO-Plus it reaches 56.4, versus 10.5 for velocity-matching distillation. Velocity matching even falls below the untrained student on Robot-init (9.0 vs 13.5).
- **What it leaves untested:** It has no offline baseline at matched teacher queries, it runs in simulation only, and its students are π0.5-sized.

**What the gap tests:** whether that gain carries over to your 20M student with the int8 encoder, or whether teacher rollouts from the same perturbed starts are enough.
- **Arms:** PAD-style on-policy labels, an offline teacher-rollout set, and the current paraphrase head, at the same teacher-query budget.
- **Cost:** all three use the same architecture, so latency and energy on the board are equal by construction.
- **Readout:** a board result picks one recipe, or shows the remaining loss comes from the student's limited capacity rather than its training data.

I skipped the WebFetch reads of DriftOPD's per-family table and the end of the PIVOT-Q paper, so the DriftOPD row rests partly on the search summary.

Sources:
- [Physical-Action Distillation (arXiv:2612.14407)](https://arxiv.org/html/2612.14407)
- [Think Before You Distill / PIVOT-Q (arXiv:2610.05745)](https://arxiv.org/html/2610.05745)
- [DriftOPD (arXiv:2610.00317)](https://arxiv.org/html/2610.00317v1)
- [On-Policy Distillation for Compact VLM Planners (arXiv:2612.03077)](https://arxiv.org/html/2612.03077v1)
- [LIBERO-Plus (arXiv:2510.13626)](https://arxiv.org/html/2510.13626v3)
- [LIBERO-PRO (arXiv:2510.03827)](https://arxiv.org/html/2510.03827v2)
- [RoboSeed (arXiv:2610.40026)](https://arxiv.org/pdf/2610.40026)
- [RoboRecover (arXiv:2609.28952)](https://arxiv.org/pdf/2609.28952)
