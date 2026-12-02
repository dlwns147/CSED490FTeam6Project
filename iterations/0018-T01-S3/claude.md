I have enough to produce the S3 analysis. Here it is.

---

# S3 — Competing hypotheses for C-0027 (Robot-init is the weakest observed board family)

**Summary.** On the 210-cell LIBERO-Plus Spatial board panel, the perturbed-initial-robot-pose family ("Robot-init", 30 cells, one episode per cell) is the lowest-scoring family for the deployed 12M BCall policy (board 20/30, float simulation 19/30), two placements below the next family (Language 22/30). I examined six mechanistically distinct explanations — two control-level (faulty opening command; posture-limited execution), one data-level (training-init out-of-distribution), and three "boring" ones (shared task difficulty, fixed-horizon timeout, single-run ranking noise) — plus two adjacent explanations owned elsewhere (teacher-inherited behaviour, capacity/precision). My conclusion is that the single cheapest measurement that best separates them is a **zero-GPU screen of the already-saved board and simulation trajectories** that labels each Robot-init failure by the stage it failed at and compares successful-episode lengths across families; this simultaneously bounds the opening-command hypotheses, directly tests the horizon-exhaustion hypothesis the previous decision asked me to sharpen, and feeds the task-standardisation needed for the shared-difficulty hypothesis. Causal confirmation of a pose effect still requires the paired nominal-vs-perturbed simulation already in the queue (E-0024), which I recommend only after the screen.

This is a re-entry into S3: the eight child hypotheses (C-0037–C-0044) were logged at iteration 6. I am not inventing new claim IDs; I am consolidating them into the competing set, folding in evidence that did not exist then (the TurboVLA head-to-head Q-Pi40 and the panel-wide no-lift count), and producing the discrimination table and the per-GPU-hour pick.

## Target
C-0027 (problem, status *observed*): "Robot-init is the weakest observed board family." On 210 fresh Spatial cells, Robot-init is lowest for BCall (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it. With single runs and different per-system deployment timing, whether this reflects genuine sensitivity to initial-pose shift versus shared task difficulty, capacity, distillation or quantisation is unresolved. [OBS:knowledge/claims.jsonl] [OBS:context/latest_results.md]

## Evidence that did not exist when these hypotheses were first logged
Three facts now constrain the set and are used throughout below:
1. **Most BCall failures are post-lift.** Across the whole 210-cell board panel BCall had only 5 no-lift failures out of 38 total failures. [OBS:context/latest_results.md] Robot-init contributed 10 of those failures, so even if every no-lift failure were a Robot-init cell, at least 5 of the 10 Robot-init failures happened *after* some object was lifted. [INFER] This caps any purely pre-lift mechanism (a wrong first reach that never grasps) at roughly half the deficit.
2. **The weakness survives into float simulation (20 board vs 19 sim).** [OBS:context/latest_results.md] A deficit already present in floating-point execution cannot be driven mainly by the 8-bit encoder, which weakens the int8-precision half of C-0044. [INFER]
3. **A 216M, differently-trained baseline is also weak here (TurboVLA 18/30), while TurboVLA's failures are mostly no-lift (21/44) and it runs ~25 control-steps open-loop per decision vs BCall's 1.4.** [OBS:context/latest_results.md] A much larger model being no better on Robot-init is weak evidence against a BCall-capacity-specific story (C-0044) and weakly consistent with the family being intrinsically hard (C-0040); the comparison is confounded (different architecture, training and timing) and settles nothing on its own. [INFER]

## The competing hypotheses

### H1 — Opening-command error from the unfamiliar start (C-0037)
1. **Mechanism.** From a perturbed start the policy computes its first open-loop action chunk from an input it rarely saw, so the first reach is wrong: it under-corrects (signed first-approach error tracks the start-offset direction) and/or emits a clipped/saturated command. The grounding/control deficit is in what is *commanded*, not in execution.
2. **Unique prediction.** With the target fixed, opposite-sided start offsets produce *opposite-signed* first-chunk endpoint residuals pointing back toward the side the gripper started from, while realized motion tracks the (possibly clipped) command. No other hypothesis predicts a sign that flips with offset direction.
3. **Falsified by.** First-chunk commands are target-directed and unclipped, the gripper tracks them, and the policy compensates for the start offset about as well as the π0.5 teacher on the same starts. [OBS:knowledge/claims.jsonl]
4. **Existing evidence.** Supported indirectly only; the ≥5/10 post-lift failures (fact 1) bound it as the sole cause but are consistent with it producing a *wrong-object* lift. [OBS:context/latest_results.md] [INFER]
5. **Prior plausibility: medium** — a first chunk from an OOD pose is the most mechanistically direct reason a pose family would fail, but it cannot explain the post-lift majority.
6. **Solution space if true.** Opens work on the opening decision from shifted starts (what, not how). [SPEC]

### H2 — Arm-posture kinematic execution limit (C-0038)
1. **Mechanism.** The perturbed joint configuration reduces clearance or puts a joint near its limit, so a target-directed command yields too little realized gripper motion — the failure is in execution, not the command.
2. **Unique prediction.** For starts with comparable gripper-to-target geometry but different arm posture, failure follows the *lower-clearance posture* while the command stays target-directed and realized motion falls short at an identifiable contact or joint limit. Only H2 ties failure to posture at matched geometry.
3. **Falsified by.** Failed approaches track their commands through the critical segment with adequate clearance and joint range, i.e. the error is already in the issued command. [OBS:knowledge/claims.jsonl]
4. **Existing evidence.** None direct; requires geometry-matched opposite-posture cells that may not exist among the 30. [OBS:knowledge/claims.jsonl]
5. **Prior plausibility: low–medium** — LIBERO-Plus pose perturbations are modest and the needed matched contrasts may be absent.
6. **Solution space if true.** Points at execution/embodiment, not grounding. [SPEC]

### H3 — Training-init out-of-distribution coverage gap (C-0039)
1. **Mechanism.** The perturbed starting poses fall outside BCall's realized distillation/BC training-init distribution, so early motion is miscalibrated because the first chunk is computed from an OOD input (a data-coverage cause, of which H1's command error could be the symptom).
2. **Unique prediction.** Robot-init failure probability rises monotonically with the distance of each start from the realized training-init distribution, and the failing Robot-init cells are largely *disjoint* from the base tasks that fail under the other six families.
3. **Falsified by.** No monotone init-distance relationship together with high cross-family overlap of the failing base tasks; a distance gradient alone is not sufficient because longer approaches or harder tasks mimic it, so confirmation needs records of realized training starts in comparable coordinates. [OBS:knowledge/claims.jsonl]
4. **Existing evidence.** The ledger attaches arXiv:2510.13626 to this claim; I did not re-verify that paper this session, so I treat it as an unverified recollection and give it no weight here. [OBS:knowledge/claims.jsonl]
5. **Prior plausibility: medium** — natural for an init-shift family, but training-start records may be missing and the gradient is confounded.
6. **Solution space if true.** Opens coverage/data questions for the init distribution. [SPEC]

### H4 — Shared base-task difficulty confound (boring #1) (C-0040)
1. **Mechanism.** The 30 Robot-init cells over-sample intrinsically hard base tasks, so the low family score reflects task difficulty with the pose perturbation incidental; there is no distinct init boundary.
2. **Unique prediction.** The family deficit *shrinks* once outcomes are conditioned on base task (task-standardised), the same scenes fail at the same manipulation stage from the nominal start too, and the failing Robot-init tasks coincide with those failing under other families. Only H4 predicts the deficit to be explained away by task reweighting.
3. **Falsified by.** Restoring the nominal start repeatedly rescues the same scenes while the perturbed start restores the deficit across multiple base tasks. [OBS:knowledge/claims.jsonl]
4. **Existing evidence.** TurboVLA-216M also being weak here (18/30) is weakly consistent but confounded (fact 3). [OBS:context/latest_results.md] [INFER]
5. **Prior plausibility: medium–high** — it is the default null for any single 30-cell family draw and the panel has no matched nominal-start comparison on these scenes.
6. **Solution space if true.** Redirects effort away from init-shift toward the hard base tasks themselves. [SPEC]

### H5 — Episode-horizon exhaustion (boring #2, the focus claim) (C-0041)
1. **Mechanism.** The shifted start lengthens the approach so an otherwise-competent placement runs out of control steps and times out; the failure is a fixed-horizon *evaluation artifact*, not a grounding or control deficit.
2. **Unique prediction.** The excess Robot-init failures are *still holding the intended object near the deadline* (not dropped mid-carry), successful Robot-init episodes are systematically *longer* than successes in other families, and continuing the frozen trajectory a fixed duration past the original cutoff *completes the placement*. No other hypothesis predicts rescue purely from extra time.
3. **Falsified by.** Most excess failures have already missed the grasp, dropped the object, or settled into an unsuccessful trajectory before the cutoff, and a fixed-duration continuation rescues too few to account for the deficit. [OBS:knowledge/claims.jsonl]
4. **Existing evidence.** Fact 1 (≥5/10 failures post-lift) is *consistent* with H5 but does not confirm it: a post-lift failure can be either "held at cutoff" (supports H5) or "dropped during carry/release" (refutes H5). This is exactly the split the previous decision asked me to make from saved traces. [OBS:context/latest_results.md] [INFER]
5. **Prior plausibility: low–medium** — plausible given the post-lift majority, but the carry/release-vs-cutoff split is untested and cheap to settle.
6. **Solution space if true.** Reframes the "weakness" as a benchmark-timing choice rather than a policy defect. [SPEC]

### H6 — Single-run family-ranking variance (boring #3) (C-0042)
1. **Mechanism.** With one episode per cell, 20/30 for Robot-init versus 22/30 for Language is within binomial noise (the per-family standard error is ≈2.3 placements at these rates), so "weakest family" is a ranking artifact of a noisy single-run estimate.
2. **Unique prediction.** Independent *within-system* repeats on the 30 Robot-init cells and on at least one neighbouring family reverse single-cell outcomes about as often as run-to-run variation elsewhere, and the Robot-init-vs-neighbour ranking is unstable across seeds. Only H6 predicts the ranking itself to flip.
3. **Falsified by.** Within-system repeats reproduce Robot-init as the lowest family with a gap outside run-to-run variance. Board-vs-sim-vs-TurboVLA agreement is *not* evidence here because those are different systems. [OBS:knowledge/claims.jsonl]
4. **Existing evidence.** The 2-placement gap is numerically small relative to single-run noise. [OBS:context/latest_results.md] [INFER]
5. **Prior plausibility: medium–high** — the strongest statistical default given the sample size; a real pose penalty and an unstable single-run ranking can coexist.
6. **Solution space if true.** Tells us the ranking needs repeats before any mechanism work is worth funding. [SPEC]

### Adjacent explanations I am not re-owning
- **C-0043 (teacher-inherited behaviour under init shift)** is owned by thread T04 (stage S1) and tested by the planned π0.5 g360 run; I record its prediction (teacher fails the same Robot-init cells the student fails) but do not redo it. [OBS:STATE.yaml]
- **C-0044 (12M capacity or int8 precision limit)** is already weakened by fact 2 (the deficit is present in float sim, not just on the int8 board) and fact 3 (a 216M model is no stronger here); it needs a controlled size/precision comparison that is expensive and lower priority, so I leave it in the ledger and do not elevate it. [OBS:context/latest_results.md] [INFER]

## Discrimination table
Columns are candidate measurements; cells are the outcome each hypothesis predicts. Measurements: **M1** = zero-GPU failure-stage label of saved traces (no-lift / wrong-object lift / intended-lift-then-dropped / intended-object-held-at-cutoff); **M2** = zero-GPU successful-episode lengths by family; **M3** = zero-GPU task-overlap and task-standardised family gap on the saved panels; **M4** = paired nominal-vs-perturbed-start simulation with first-8-action command/tracking (E-0024, ~4–6 GPU-h); **M5** = board repeat of Robot-init and Language, 3 seeds (E-0025, 0 GPU-h, ≤12 board-h); **M6** = continue frozen failing trajectories a fixed duration past the cutoff (modest GPU).

| Hypothesis | M1 failure stage | M2 success length | M3 task-standardised gap | M4 paired sim + first-8 | M5 board repeat | M6 cutoff continuation |
|---|---|---|---|---|---|---|
| H1 opening-command (C-0037) | no-lift or wrong-object lift; first-reach miss | ≈ normal | gap persists | nominal rescues; signed/clipped command residual, gripper tracks it | ranking reproduces | rescues few |
| H2 posture limit (C-0038) | intended target but motion shorts at contact/joint limit | ≈ normal | gap persists | nominal rescues; command qualified but realized motion shorts | ranking reproduces | rescues few |
| H3 OOD coverage (C-0039) | mixed-stage; concentrated at far-from-training starts | possibly longer | gap persists; failing tasks disjoint across families | nominal rescues; failure rises with init-distance | ranking reproduces | ambiguous |
| H4 shared difficulty (C-0040) | same stage from both poses; same tasks | ≈ normal | **gap shrinks**; high cross-family task overlap | nominal does **not** rescue; small paired diff | ranking may reproduce (not diagnostic) | rescues few |
| H5 horizon (C-0041) | **intended object held at cutoff, not dropped** | **systematically longer** | gap persists (orthogonal) | nominal rescues; perturbed times out while on-track | ranking reproduces | **rescues many** |
| H6 single-run variance (C-0042) | no systematic signature | ≈ normal | gap within noise | (different system; pose effect still possible) | **ranking reverses ~as often as noise** | n/a |

Reading the table: M1+M2+M3 (all zero-GPU) already split the field into three camps — a held-at-cutoff/longer-successes signature points at H5, a gap that evaporates under task-standardisation points at H4, and a persisting gap with wrong/no-lift failures keeps H1/H2/H3 alive for the causal M4 test. M5 is the only clean test of H6, and M6 is the only decisive confirmation of H5.

## The single highest-discrimination-per-GPU-hour measurement
**Run M1+M2+M3 as one zero-GPU screen of the already-saved Robot-init board and simulation trajectories (and at least one comparison family), labelling every Robot-init failure by stage and comparing successful-episode lengths across families.** [INFER]

Why this one:
- **It costs 0 GPU-hours**, so its information-per-GPU-hour is unbounded, and it is the exact zero-cost sharpening of C-0041 the previous decision requested: splitting the post-lift failures into "still holding the intended object at the cutoff" (supports H5) versus "dropped during carry or release" (refutes H5 and points to a mid-trajectory control deficit that H1/H2/H3 would have to extend to the carry phase). [OBS:prev/decision.yaml]
- **It touches four hypotheses at once.** The no-lift/wrong-object fraction bounds H1 and H2 (fact 1 already caps them at ≤5/10); the held-at-cutoff fraction and the success-length comparison test H5 directly; the task-standardised gap and failing-task overlap test H4. 
- **Honest limits.** The screen is correlational: it cannot by itself confirm that the pose perturbation (not the base task) causes the losses — that needs the paired nominal-vs-perturbed simulation M4 (E-0024). It cannot settle the ranking question H6 — that needs the within-system board repeat M5 (E-0025). And a held-at-cutoff signature motivates but does not prove H5 without the M6 continuation. So the per-GPU-hour winner is the screen *first*; the highest-*causal*-power measurement, if GPU budget is spent, remains M4 at 4–6 GPU-h.

Recommended order, matching the two preregistrations already queued (E-0024 paired sim, E-0025 board repeat) and the 500 GPU-h remaining: run the zero-GPU screen now; let M5 (E-0025, board, 0 GPU-h) run in parallel since the board is idle and board steps are sequential; spend GPU on M4 (E-0024) only after the screen shows a gap that survives task-standardisation; and queue M6 only if the screen shows the held-at-cutoff signature H5 predicts. [INFER] [OBS:STATE.yaml]

## Parking lot
- If the trace screen shows that the dominant post-lift failure mode is **dropping the object during carry/release** (not held-at-cutoff and not a bad opening reach), that is a *mid-trajectory control-degradation* mechanism not cleanly captured by any current C-0027 child; it would be worth logging as a new hypothesis in the ledger-update stage rather than forcing it into H1 or H5. I flag it but do not create the claim here. [SPEC]