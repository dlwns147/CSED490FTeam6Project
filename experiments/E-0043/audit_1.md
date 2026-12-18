# Audit E-0043

## Recomputed verdict

**HOLD (OPEN).** Both registered moving panels are inconclusive. The decision is no board run, no expansion of the panel, and D2 remains unmet.

| Moving panel | OURS solved | TV solved | Rate ratio R [95% CI] | Success difference [95% CI], pp | Verdict |
|---|---:|---:|---:|---:|---|
| All tasks | 113/150 | 112/150 | 1.370 [0.81, 2.47] | +0.67 [−16.7, +18.7] | OPEN |
| Without task 5 | 100/135 | 107/135 | 1.142 [0.72, 1.82] | −5.19 [−20.7, +9.6] | OPEN |

I recomputed the point estimates from the full per-unit records. The moving totals are 3,528.10 seconds for OURS and 4,791.75 seconds for TV. Excluding task 5 gives 3,325.30 and 4,065.05 seconds respectively.

I inspected the recorded bootstrap intervals and their implementation. I did not independently execute the 20,000-draw bootstrap, consistent with the read-only audit instruction.

| Registered row | Recomputed value | Threshold | Result |
|---|---:|---:|---|
| `rule_win`, OURS − TV | 0 | > 0.5 | False |
| `rule_loss`, OURS − TV | 0 | > 0.5 | False |

These are deterministic decision indicators. Their uncertainty is represented by the underlying panel intervals. Both rate intervals cross 1, both success intervals cross zero, and both extend below −10 pp. The apparent advantage is inside the uncertainty.

## Per level and outputs

### Task breakdown

Recomputed from `results/per_unit.jsonl`. Moving cells contain 15 units per task and stationary cells contain five. The two ratios use the summed episode times within each task.

| Task | Moving solved OURS / TV | Moving R | Moving ΔY, pp | Stationary R |
|---|---:|---:|---:|---:|
| 0 | 9 / 13 | 0.57 | −26.7 | 1.64 |
| 1 | 11 / 14 | 0.80 | −20.0 | 2.30 |
| 2 | 15 / 14 | 1.62 | +6.7 | 2.80 |
| 3 | 9 / 14 | 0.50 | −33.3 | 2.74 |
| 4 | 10 / 11 | 1.21 | −6.7 | 3.15 |
| 5 | 13 / 5 | 9.32 | +53.3 | 3.70 |
| 6 | 12 / 11 | 2.02 | +6.7 | 3.47 |
| 7 | 8 / 10 | 0.82 | −13.3 | 2.73 |
| 8 | 12 / 10 | 1.53 | +13.3 | 1.27 |
| 9 | 14 / 10 | 3.68 | +26.7 | 2.72 |

Both primary arms solve every stationary unit. The moving advantage reverses on tasks 0, 1, 3 and 7. Task 5 contributes eight additional successes to an aggregate advantage of just one. Removing it reverses the success difference. All ten reported leave-one-task-out verdicts are OPEN.

The preregistration defines no separate single-task bootstrap decision rule. I have not assigned single-task verdicts or intervals.

### Models and execution settings

| Arm | Moving solved | Moving per minute | Moving first grasp | Stationary solved | Stationary per minute | Delay steps |
|---|---:|---:|---:|---:|---:|---|
| OURS | 113 | 1.92 | 150 | 50 | 7.79 | 2 |
| TV | 112 | 1.40 | 130 | 50 | 3.21 | 24–25 |
| TV0 | 112 | 1.76 | 126 | 47 | 4.40 | 0 |
| TV7 | 100 | 1.22 | 126 | 46 | 3.06 | 7 |
| TVX | 110 | 1.33 | 144 | 48 | 2.99 | 24–31 |
| PI0 | 132 | 3.55 | 146 | 50 | 7.71 | 3 |

The recomputed cell totals agree with `results/full/stage.md` and the inspected `stage.json` contrasts.

| Secondary contrast | Moving ratio [95% CI] | Stationary ratio [95% CI] |
|---|---:|---:|
| OURS / TV | 1.37 [0.81, 2.47] | 2.43 [1.89, 3.09] |
| TV0 / TV | 1.25 [0.82, 1.93] | 1.37 [0.75, 2.28] |
| OURS / TV0 | 1.09 [0.69, 1.77] | 1.77 [1.00, 3.66] |
| OURS / TV7 | 1.58 [0.95, 2.92] | 2.55 [1.49, 4.28] |
| OURS / TVX | 1.45 [0.87, 2.64] | 2.61 [1.84, 3.84] |
| OURS / PI0 | 0.54 [0.38, 0.77] | 1.01 [0.74, 1.35] |

The moving-to-stationary ratio of ratios is 0.565 [0.331, 0.980]. Charging three additional seconds per successful placement gives moving R = 1.338 [0.822, 2.294]. Neither changes the registered action.

### Trajectories and failure signals

- OURS succeeds at first grasp on all 150 moving units. Of its 37 failures, 36 involve release onto the plate followed by failure to stay for three seconds.
- TV has six failures to lift, eleven failures to release onto the plate after lifting, and 21 failures to stay. Its first-grasp deficit is concentrated on tasks 5 and 8, with six and seven successful first grasps respectively.
- The moving median placement offsets are 2.14 cm for OURS and 2.46 cm for TV. The respective 90th percentiles are 5.82 and 5.61 cm.
- `OURS_mov_t7_i10`, episode 1 reaches the two-second criterion at steps 192–231, but never reaches three seconds. The recorded failure is correct.
- `OURS_mov_t3_i15_e1` passes the registered criterion at a 7.9 cm offset and subsequently falls off. Its continuation records only 32 on-plate steps and a negative final state. Overall, 112/113 OURS and 112/112 TV successes remain on the plate at the ten-second check.
- The released TV timing draws produce 24 steps in 90.27% of moving decisions and 25 in 9.73%. The GPU server's observed median decision time of 64.2 ms is distinct from the injected Pi delay. The parity record reports maximum absolute action difference of \(1.55\times10^{-6}\), with zero differing gripper signs.

These are continuous-action policies. I inspected state, contact, release, reversal, timing and action-parity evidence. Token probabilities and classification margins are not available as corresponding episode-level signals.

### The three differing starts

I located the differences by comparing the first recorded bowl coordinates and permitted plate ranges across all six arms. All three are moving task 4 units. Coordinates below are in millimetres.

| Unit | First group, bowl xy | Other group, bowl xy | OURS / TV outcome and scored seconds |
|---|---|---|---|
| `t4_i5` | OURS, TV, TV0, TVX, PI0 (79.65, −157.28) | TV7 (80.77, −153.03) | Both succeed, 7.70 / 23.25 |
| `t4_i11` | OURS, TV, PI0 (99.63, −149.29) | TV0, TV7, TVX (97.09, −153.61) | Failure / success, 60.00 / 28.40 |
| `t4_i17` | OURS, TV7, PI0 (81.40, −151.87) | TV, TV0, TVX (82.55, −149.74) | Both succeed, 7.90 / 26.25 |

The permitted ranges agree within each unit. The reported commanded-path mismatch count is zero.

Only `t4_i17` exceeds the analyzer's 1 mm coordinate tolerance between the two verdict arms. Its bowl displacement is approximately 2.42 mm. The first recorded state is after a simulation step, so this evidence cannot establish a different reset state.

| Sensitivity calculation | Full R | Full ΔY | Without task 5 R | Without task 5 ΔY |
|---|---:|---:|---:|---:|
| Registered panel | 1.370 | +0.67 pp | 1.142 | −5.19 pp |
| Exclude `t4_i17` | 1.366 | +0.67 pp | 1.138 | −5.22 pp |
| Exclude all three | 1.390 | +1.36 pp | 1.156 | −4.55 pp |

The sensitivity point estimates remain well within the original uncertainty. I did not recompute exclusion bootstrap intervals. These exclusions are diagnostic only.

### Interrupted jobs

The raw results contain 240 job records. The episode writer uses a temporary file followed by atomic replacement, and the pool skips existing completed outputs on resume.

| Resumed job | Expected and observed inits | Recorded outcomes | Successes |
|---|---|---|---:|
| `OURS_mov_t7_i10` | 10, 11, 12, 13, 14 | F, F, S, F, S | 2/5 |
| `OURS_mov_t9_i2` | 2, 3, 4, 5, 6 | S, S, F, S, S | 4/5 |

The raw acceptance windows agree with all ten scored times. The second run records completion of precisely these two jobs. There are 3,600 unique episode-metric keys plus four decision rows, and no missing or duplicate scored episodes. I found no evidence of selective retention or loss. The failed attempts' intermediate trajectories are unavailable.

## Validity

- **PASS — Coverage.** Six arms, each with 150 moving and 50 stationary episodes. The observed replacement inits remain within the registered evaluation range.
- **PASS — Production scorer.** The acceptance logic requires an eligible release, sustained placement and a complete reversal for moving trials. The analyzer charges the accepted window's start or 60 seconds for failure. The ordered panel decision and both rule indicators agree with the registered mapping.
- **PASS — Evaluation separation within the available records.** Evaluation inits exclude the declared training, checkpoint-selection and smoke inits. Prior use of some states under different dynamics is disclosed. Original training manifests were unavailable.
- **PASS — Baseline and rival.** TV uses the released FP32 checkpoint, synchronous 12-action execution and its own measured delay distribution. TVX loads the BC overlay with its separate timing file. The asynchronous OURS path uses the registered checkpoint and two-step delay.
- **FAIL — Complete job-stamp reconciliation.** The resumed full run has matching START and EXIT 0 evidence. Several ancillary runs lack retained matching logs, and `p3-diag` has no visible end record in the supplied job index. I could not independently reconcile every attempt.
- **FAIL — Lock verification on the supplied copy.** The supplied preregistration hashes to `40a9ac7281b67328b896bc18617f497927c5a04c62c36ad7b9f7cab8295826fe`. The lock contains `7716888cb900525c4c63629edbf73079634ae5cc956a0821d6fa8f369269fec9`. The supplied text visibly contains a redaction. The smoke rescore records the locked digest. This prevents direct verification of the original bytes and does not establish a post-lock design change.
- **PASS — Published citation.** The TurboVLA paper and Table 1 Spatial result exist. The cited internal experiment records were unavailable for independent historical verification.
- **PASS — Registered runtime.** All scored episode rows carry simulation runtime evidence, CUDA devices 1–3, RTX 3090 GPU identities and the expected checkpoint families.
- **PASS — Sanity.** Plain Spatial logs give OURS 5/5 and TV 4/5. The scripted checks, TV parity evidence and analyzer known-answer tests support the production path.
- **FAIL — Exact smoke-to-full hash verification.** Final smoke records identify `d2805ea695bcecf9d1edb0d27b4206825079bd869a2613b2abe5a46a632b29e6`. The launch revision uses a different composite hashing procedure. The available redacted snapshot does not establish exact byte identity independently. Later smoke records document reuse of dry5 and changes to reporting and verification.
- **PASS — Decision-relevant deviations.** The interrupted jobs are complete, the start discrepancies have the sensitivity reported above, and the registered ordered rule is preserved. I found no demonstrated deviation requiring a different decision.
- **PASS — Aggregate and figure consistency where available.** The full stage aggregates agree with the recomputed primary totals. No full-run `results/metrics.json` or numerical figures were supplied. Smoke metrics were excluded from the verdict.

## Against published work

The verified reference is [TurboVLA: Real-Time Vision-Language-Action Model at 32 Hz on an RTX 4090 with <1 GB VRAM, Table 1](https://arxiv.org/html/2607.27205v1).

| Reference | Published | Local | Difference | Status |
|---|---:|---:|---:|---|
| Clean LIBERO-Spatial | 99.2% | 88.0% (44/50, E-0038 as cited) | −11.2 pp [−23.0, −4.8] | Outside reported parity |
| E-0043 moving TV | 99.2% clean | 74.7% (112/150) | −24.5 pp descriptive | Not comparable |

The clean-reference interval is my Wilson calculation for 44/50, treating the published point as fixed. It excludes paper-side uncertainty and task clustering. No numerical reproduction tolerance is specified in E-0043.

The actual TV arm uses the released approximately 216M-parameter checkpoint, FP32 inference, cached text features, two camera views, synchronous chunks and Pi-measured delays in GPU simulation. The moving plate, continuous placement criterion and time budget differ from the published evaluation. Even the stationary E-0043 condition retains the experiment's placement criterion.

The earlier clean deficit is already disclosed and addressed by the second decision panel. TVX and PI0 are explicitly local variants. The results support no general claim about superiority over published TurboVLA.

## Could not check

I could not independently regenerate the bootstrap intervals, verify the original unredacted preregistration and complete code-tree hashes, inspect all missing scheduler or failed-attempt logs, or reproduce the earlier clean Spatial evaluation. A different original decision rule or materially different bootstrap intervals could change the verdict. The supplied full-run rows and inspected decision logic support HOLD.

There is no supported blocking finding. The administrative verification failures above limit provenance assurance without demonstrating a verdict flip.

```audit
pass: true
verdict: hold
interval: "Moving R 1.370 [0.81, 2.47], Dy +0.67 pp [-16.7, +18.7]. Without task 5 R 1.142 [0.72, 1.82], Dy -5.19 pp [-20.7, +9.6]. Point estimates recomputed, bootstrap intervals inspected."
full_run_verified: true
scope: "Stage S GPU simulation with Pi-measured delays, fixed bowl and continuously moving plate, registered OURS and released FP32 TurboVLA configurations. Both moving panels are OPEN. No demonstrated throughput win, success noninferiority, board advantage or causal attribution."
published:
  - ref: "TurboVLA arXiv:2607.27205v1 Table 1, LIBERO-Spatial"
    published: 99.2
    ours: 88.0
    diff: "-11.2 pp, Wilson 95% [-23.0, -4.8] conditional on published point"
    status: outside
    note: "Earlier clean check cited in prereg, 44/50, task 5 contributes five failures. Original rows unavailable. No explicit tolerance specified."
  - ref: "TurboVLA Table 1 versus E-0043 moving TV"
    published: 99.2
    ours: 74.67
    diff: "-24.53 pp descriptive, cross-setting uncertainty not comparable"
    status: not comparable
    note: "Continuous plate motion, injected Pi delays, 60-second cap and sustained placement change the evaluation."
blocking: []
nonblocking: []
```