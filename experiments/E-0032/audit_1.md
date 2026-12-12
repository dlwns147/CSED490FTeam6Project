# Audit E-0032

## Recomputed verdict

**HOLD — Stage S is inconclusive. Keep the incumbent and do not advance to the board.** The primary decision is supported by the retained simulation results. The evidence does not establish that recovery is ineffective.

| Registered comparison | Paired wins / losses | Difference (pp) | 95% task-cluster interval (pp) |
|---|---:|---:|---:|
| C − base | 12 / 10 | +1.90 | [−6.14, +10.00] |
| R − base | 10 / 10 | 0.00 | [−7.76, +8.91] |
| R − C | 8 / 10 | −1.90 | [−10.71, +7.14] |

The primary panel contains 105 cells per arm. Base and R each succeed on 61 cells (58.10%). C succeeds on 63 (60.00%). All three differences are inside the uncertainty.

| Decision gate | Result |
|---|---|
| Best arm | C, ahead by two cells |
| GO | Fail. C needs at least nine net gains and a positive lower bound. It has two and a negative lower bound. |
| FUTILE | Fail. Both upper bounds exceed +5 pp. |
| INCONCLUSIVE | Pass |
| Stage B | Unreached. Neither promotion nor board KILL is established. |

I recomputed the point differences and decision from the recorded outcomes and paired counts. I inspected the reported bootstrap intervals and their implementation in `code/analyze.py:29–46`. I did not execute the 20,000 resamples under the audit's no-code rule.

An independent bound supports the futility decision. Six of ten tasks have positive C gains. The probability of drawing at least nine of those positive tasks in ten bootstrap draws is 4.64%. Even nine minimum positive gains and one worst loss yield at least seven net gains across at most 140 cells, or +5 pp. Consequently the population bootstrap upper percentile cannot satisfy the strict futility threshold for C.

`results/analysis/analysis.json` and `analyze.out` agree on the decision and intervals. The supplementary breakdown reports a slightly different R−C interval, [−10.9, +7.1], from separately sampled descriptive endpoints. This leaves the decision unchanged. There is no `metrics.json`, `verdict_record.json`, or results figure to compare.

## Per level and outputs

### Primary panel by task

Success counts and paired differences in percentage points follow. The last column gives the recorded no-lift failure counts in base/C/R order.

| Task | n | Base | C | R | C−base | R−base | R−C | No-lift failures |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 11 | 8 | 6 | 6 | −18.2 | −18.2 | 0.0 | 3/5/5 |
| 1 | 13 | 9 | 10 | 7 | +7.7 | −15.4 | −23.1 | 0/0/0 |
| 2 | 14 | 13 | 11 | 12 | −14.3 | −7.1 | +7.1 | 0/0/0 |
| 3 | 7 | 1 | 0 | 2 | −14.3 | +14.3 | +28.6 | 5/4/5 |
| 4 | 8 | 4 | 5 | 4 | +12.5 | 0.0 | −12.5 | 3/1/2 |
| 5 | 9 | 7 | 8 | 6 | +11.1 | −11.1 | −22.2 | 2/1/2 |
| 6 | 10 | 8 | 9 | 9 | +10.0 | +10.0 | 0.0 | 2/0/1 |
| 7 | 7 | 1 | 3 | 3 | +28.6 | +28.6 | 0.0 | 6/4/4 |
| 8 | 12 | 5 | 5 | 7 | 0.0 | +16.7 | +16.7 | 7/6/5 |
| 9 | 14 | 5 | 6 | 5 | +7.1 | 0.0 | −7.1 | 9/6/8 |

Task 7 alone accounts for C's entire aggregate net gain. R improves on tasks 3, 6, 7 and 8 and loses on tasks 0, 1, 2 and 5. Recovery's advantage over labels is concentrated in tasks 3 and 8.

A within-task bootstrap using the registered task-cluster scheme has only one cluster and degenerates to the point estimate. No informative within-task uncertainty is established.

### Primary panel by perturbation

Each family contains 15 cells. These are descriptive comparisons.

| Family | Base / C / R successes | C−base | R−base | R−C |
|---|---|---:|---:|---:|
| Background textures | 7 / 7 / 8 | 0.0 | +6.7 | +6.7 |
| Camera viewpoints | 5 / 6 / 5 | +6.7 | 0.0 | −6.7 |
| Language instructions | 7 / 10 / 9 | +20.0 | +13.3 | −6.7 |
| Light conditions | 13 / 11 / 12 | −13.3 | −6.7 | +6.7 |
| Objects layout | 13 / 12 / 12 | −6.7 | −6.7 | 0.0 |
| Robot initial states | 7 / 8 / 8 | +6.7 | +6.7 | 0.0 |
| Sensor noise | 9 / 9 / 7 | 0.0 | −13.3 | −13.3 |

Removing language instructions leaves C at −1/90 and R at −2/90 versus base. The apparent improvement does not generalize across perturbations. Family-specific intervals were unavailable.

### Failure phases and trajectories

| Recorded signal | Base | C | R |
|---|---:|---:|---:|
| Success | 61 | 63 | 61 |
| No-lift failure | 37 | 27 | 32 |
| Lifted without completion | 7 | 15 | 12 |
| Closes per episode | 5.93 | 5.30 | 5.97 |
| Closes per no-lift failure | 11.24 | 10.48 | 12.09 |
| Mean episode steps | 367 | 362 | 367 |

C reduces recorded no-lift failures by ten but adds eight lifted failures. R reduces no-lift failures by five and adds five lifted failures. R's remaining no-lift failures have more closes than base.

The requested before-first-subgoal, between-subgoals and final-phase comparisons are **unscorable**. The analyzer substitutes two lift-based failure classes. These are outcomes determined separately for each arm, so conditioning on each arm's own phase cannot provide a matched causal comparison.

Concrete discordances include the following.

- **p2085, task 5.** Base and R time out at 522 steps with 15 and 26 closes. C succeeds at step 300 with seven closes. The raw traces start at the same recorded coordinates. Base and R have `t_lift` values of 72 and 71 despite being classified as no-lift failures.
- **p1343, task 8.** Base and C fail after 11 and seven closes. R succeeds at step 286 with five closes and zero detected lifts.
- **p827, task 1.** Base and R time out despite three and one detected lifts. C succeeds at step 384 with one close.
- **p2374, task 3.** C times out with six closes and zero detected lifts despite `t_lift=295`. R succeeds at step 401 with six closes and one detected lift.

The traces contain continuous action and state signals, including gripper commands. No policy logits, probability margins or equivalent calibrated confidence records were available. The lift discrepancies prevent interpreting the analyzer's classifications as verified object-level subgoal progress.

### Secondary panel

The reported base rate is 157/200 = 78.5%. The ten nominal groups have success counts of 16, 19, 7, 19, 18, 18, 19, 13, 10 and 18 out of 20.

**These are not the ten standard LIBERO-10 tasks.** The raw `e_s*.json` descriptions all identify the stove-and-moka-pot task with different table variants. C and R have no secondary evaluation rows. All registered secondary contrasts are unscorable.

## Validity

- **PASS — Primary coverage.** 105 Plus results per arm, 315 primary episodes, ten nominal task clusters, no dropped pairs. The recorded outcome patterns and raw success totals agree.
- **FAIL — Secondary coverage.** The base's 200 episodes cover the wrong suite configuration. C and R have zero of 200 each. The secondary panel was explicitly nondecisive.
- **PASS — Primary scoring arithmetic.** `analyze.py` uses simulator `ok`, pairs by cell and episode, resamples tasks with cell-weighted means, and implements the registered thresholds and C tie-break. The generic `score.py` cannot express this preregistration and expects different split labels.
- **FAIL — Production scorer provenance.** The retained simulator records support the environment-success endpoint, but the underlying `rt_eval_exp.py` implementation is absent. I could not independently verify environment success extraction or trace-column semantics.
- **FAIL — Fit/evaluation separation verification.** The collection manifest and evaluation IDs support disjoint Plus identifiers, and the intended standard init ranges differ. The full task-scene-instruction-init identities, inherited BCall training data and effective reset states are unavailable. The raw evaluation arguments have `reset_seed=null`.
- **PASS — Incumbent and evaluation configuration.** The recorded checkpoint names match BCall, C and R. The primary runs use seed 5000, init 0, async E8, delay 2 and NFE 4. The measured incumbent is 58.10%, approximately one success above the historical 57.1%.
- **FAIL — Registered rival allocation.** `build_sets.py:22–39` matches counted takeover frames against withheld labels. It does not establish equal teacher GPU-seconds. The two training commands otherwise specify the same initialization, 8,000 iterations, seed and added-group weight.
- **FAIL — Registered recovery and feasibility gates.** The records contain 119 eligible and seven ineligible failures, 48 accepted branches and 10,375 accepted frames. The feasibility check counts raw variant identifiers and stops below five, while the registered stop applies at five or fewer canonical tasks. The five-trace restoration test is absent.
- **FAIL — Job exits.** `base-eval` and `pool-g09b` lack matching terminal records. Training IDs have duplicated failure records. The final C/R training and evaluation exits report success, but their source logs and scheduler accounting are unavailable.
- **FAIL — Runtime target verification.** CUDA devices and gs09/Slurm submissions are consistent with the target. Per-row host provenance cannot be verified. No board stage was triggered.
- **FAIL — GPU budget.** Recorded allocations for `rec-g09b`, `rec-slurm`, `eval-C` and `eval-R` alone total 49,326 GPU-seconds, or **13.70 GPU-hours**, including the partially failed recovery run. This exceeds the 12 GPU-hour cap before counting collection, base evaluation or training. No approval for an extension is in the packet.
- **PASS — Preregistration lock.** SHA-256 matches `afe8dd4c2f699da9d21df88079ac4d26d08af9b6b197fda688448e7fa1162914`.
- **PASS — Analyzer sanity.** The retained synthetic checks report 17/17 passing, including threshold, concentrated-gain, missing-cell and tie cases.
- **FAIL — End-to-end smoke equivalence.** The smoke establishes a matching prefix on successful episodes and takeover at step 122 for a requested 120. It does not establish restoration of failed trajectories, exact rewind timing or equivalent full-run code hashes. Full execution used `chain4.py` and `train_arm2.sh`.
- **PASS — Aggregate consistency.** The available primary analysis and breakdown tables agree on the decision quantities. No figure was supplied.
- **PASS — Published citation.** The title and Table 6 values of TILDE v2 are verified. The internal Q-Pi35, `PI_RESULTS.md`, `CLAIMS.md` and observations references were unavailable for independent verification.

## Against published work

The relevant published comparison is [TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models, Table 6](https://arxiv.org/html/2610.25376v2). The paper evaluates a 0.45B SmolVLA student on standard LIBERO-10. Here the student is a previously distilled 12M BCall head on a selected LIBERO-Plus panel, using a heuristic takeover trigger.

| Published row | Published | Closest observed value | Arithmetic difference | Status |
|---|---:|---:|---:|---|
| SmolVLA baseline | 64.6% | BCall 58.10% | −6.50 pp | Not comparable |
| Offline distillation | 63.8% | C 60.00% | −3.80 pp | Not comparable. C uses on-policy labels. |
| TILDE | 79.6% | R 58.10% | −21.50 pp | Not comparable |
| π0.5 teacher | 92.4% | No contemporaneous run | Unavailable | Not comparable |

The paper's TILDE-minus-offline improvement is +15.8 pp. The observed R−C contrast is −1.90 pp, an arithmetic difference of −17.70 pp. Subtracting the published point estimate from the local interval gives [−26.51, −8.66] pp, conditional on treating the published value as fixed. This is not a reproduction interval. Joint uncertainty and a comparable reproduction tolerance are unavailable.

The other papers in `related.md` are contextual references, with no registered numerical reproduction target here. The effectiveness of the actual published TILDE recipe on a standard LIBERO-10 panel remains open.

## Findings

### V1 — The suite mismatch changes the recovery interpretation

`gen_jobs.py:13–25` uses the same Plus-serving suite argument for nominal standard and Plus IDs. The ten secondary descriptions establish that IDs 0–9 select variants of task 0. `breakdown.py` nevertheless treats recovery files with init ≥20 as different canonical tasks.

The accepted recovery manifest assigns **18 segments and 3,642 frames** through that convention. Reassigning those files according to the observed suite mapping moves task 0 from 585 to 4,227 frames and task 2 from 1,203 to zero.

The reported high-recovery group therefore changes from tasks {2,3,7,8} to {0,3,7,8}. Its R−C point estimate changes from +12.5 pp to **+10.81 pp**. The remaining group's contrast changes from −10.77 to **−8.82 pp**. The reported subgroup intervals do not apply to the corrected grouping. The claim of accepted recovery on all ten tasks also fails.

**Correction:** Resolve task identity from the actual benchmark descriptions, correct the recovery counts and withdraw the standard-panel and original subgroup claims. The primary hold remains.

### V2 — The comparison does not identify recovery at matched teacher compute

`build_sets.py` gives C 129,398 pool labels. R receives 86,326 common labels and 10,375 accepted recovery frames. The difference of 43,072 withheld pool labels is selected by counting takeover frames, including rejected branches.

The recorded R training total is 96,701 labels, 32,697 fewer than C. Unequal target counts are permitted. The missing quantity is the registered teacher inference GPU-seconds. Moreover, manifest-order truncation changes the task composition available to R.

**Correction:** Scope the comparison to these two constructed datasets. Establish measured teacher time and the effective task allocation before claiming an equal-compute effect of recovery.

### V3 — The recovered failure mechanism is only a proxy

`recover_plan.py:10–17` and `analyze.py:15–17` derive lift from one trace coordinate following a positive gripper transition. The locked trigger asks whether any object rises. The available records do not establish equivalence. The p2085 and p2374 discrepancies demonstrate that recorded lift time and this classifier can disagree. The registered suffix-restoration check and matched pre-failure completion measurements cannot resolve the discrepancy because they are absent.

**Correction:** Retain the simulator success verdict and describe the intervention as heuristic replay. Verify object-specific rises, replay fidelity and actual subgoal transitions before attributing the result to grasp-retry recovery.

## What could not be checked

I could not independently regenerate the seeded intervals, authenticate the simulator and trainer implementations, establish complete fit/evaluation separation, verify actual teacher inference time, reconcile every run against external logs, or establish authorization for the budget overrun. I also could not verify the historical board comparison. These limitations prevent certification of the registered mechanism, resource compliance and deployment claims.

The retained full primary results are sufficient for the narrower numerical hold. The budget overrun is an execution-validity failure. It does not convert the measured simulation result into a board KILL.

```audit
pass: true
verdict: hold
interval: "Primary 95% task-cluster intervals in pp, inspected: C-base +1.90 [-6.14, 10.00], R-base 0.00 [-7.76, 8.91], R-C -1.90 [-10.71, 7.14]."
full_run_verified: true
scope: "On 105 retained LIBERO-Plus LIBERO-10 simulation cells, neither realized 12M BCall fine-tune qualifies for board evaluation or futility. No conclusion about matched-compute recovery, standard LIBERO-10, verified failure-phase recovery, board success or latency. Recorded GPU allocations exceed the registered cap."
published:
  - {ref: "TILDE v2 Table 6, SmolVLA baseline", published: 64.6, ours: 58.10, diff: "-6.50 pp, joint uncertainty unavailable", status: "not comparable", note: "Different student, prior training and evaluation panel."}
  - {ref: "TILDE v2 Table 6, Offline Distill", published: 63.8, ours: 60.00, diff: "-3.80 pp, joint uncertainty unavailable", status: "not comparable", note: "C uses on-policy labels on a 12M head and Plus cells."}
  - {ref: "TILDE v2 Table 6, TILDE", published: 79.6, ours: 58.10, diff: "-21.50 pp, joint uncertainty unavailable", status: "not comparable", note: "Heuristic replay, different student and Plus panel."}
  - {ref: "TILDE v2 Table 6, teacher", published: 92.4, ours: null, diff: "unavailable", status: "not comparable", note: "No current teacher evaluation."}
blocking: []
nonblocking:
  - {class: V, flip: "hold -> hold, narrower scope", bound: "200 secondary episodes describe task 0 variants. Correcting 3642 recovery frames removes all 1203 nominal task-2 frames and changes the high-group contrast from +12.5 to +10.81 pp.", finding: "The standard-suite mapping and recovery task attribution are invalid.", fix: "Resolve actual benchmark identities and withdraw the standard-panel and original recovery-group claims."}
  - {class: V, flip: "hold -> hold, narrower scope", bound: "43072 takeover frames substitute for teacher GPU-seconds. C has 129398 targets and R has 96701.", finding: "Matched teacher compute is unverified and training-set composition differs.", fix: "Report the realized dataset comparison and reserve equal-compute attribution for measured teacher inference time."}
  - {class: V, flip: "hold -> hold, narrower scope", bound: "p2085 base and R have recorded lift times 72 and 71 despite zero analyzer lifts. The smoke takeover requested at 120 occurs at 122.", finding: "The trace-based lift and rewind proxy does not establish the registered object-level recovery mechanism.", fix: "Restrict interpretation to heuristic replay and verify object-level lift, failed-state restoration and subgoal transitions before mechanism attribution."}
```