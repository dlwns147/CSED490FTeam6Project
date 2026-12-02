I now have everything I need. Let me write the full Phase C synthesis.

---

# Synthesis — Thread T04 / Iteration 14 / Stage S1 Diagnose
# C-0043: Teacher-inherited behaviour under robot-initial-pose perturbation

## Summary

Thread T04 owns hypothesis C-0043, which asks whether the π0.5 teacher used to distill BCall — the deployed 12M-parameter student policy on a Raspberry Pi 5 with Hailo-8L NPU — is itself brittle to perturbed robot starting poses, so that BCall's Robot-init failures (20/30 on-board, 19/30 in float simulation) reflect behavior shared with the supervision source rather than a student-specific capacity, precision, or coverage gap. Two independent candidates proposed diagnostic experiments addressing this question: one candidate offered an open-loop command-divergence test plus a nominal-start teacher rollout arm and a distillation-coverage audit; the other offered a success-overlap records analysis and a paired-pose closed-loop rollout. The review of the first candidate found two fatal flaws in its decision rules (command agreement does not establish causal inheritance; a clean first chunk does not rule out later failure or the shared-task-difficulty confound), requiring the causal interpretation to be softened throughout. The review of the second candidate found no fatal flaws, only fixable presentation issues. The synthesis merges both into three ranked experiments and softens the first candidate's causal claims accordingly.

---

## 1. Convergent

Both candidates agree on the following points.

**C-0043's stated success-level prediction is directly testable from planned data.** The C-0043 ledger entry predicts that on the already-planned g360 run — π0.5 teacher simulation over all 210 Spatial cell keys at native timing — the teacher fails the same 30 Robot-init cells where the student fails. [OBS:knowledge/claims.jsonl] If g360's per-cell records are confirmed to exist, checking this prediction requires only a join against g339 (the completed BCall board run on the same 30 Robot-init cells), costing near-zero marginal GPU-hours. Both candidates identify this as the cheapest and most direct first step. [INFER]

**g360's current availability is a critical unresolved dependency.** The C-0043 ledger entry describes g360 as "planned" with no per-cell Robot-init results yet, so the teacher's behavior on BCall's ten board failures remains unknown at the time of this synthesis. [OBS:knowledge/claims.jsonl] If g360 is still pending, the success-overlap analysis inherits the full cost of the teacher simulation run rather than costing zero. This dependency must be verified upfront; the correct framing is "near-zero additional GPU-hours if g360 records exist; otherwise the cost equals completing the planned teacher simulation." [INFER]

**A within-scene paired-pose rollout (teacher + student, nominal versus perturbed starts) adds closed-loop discriminating power.** Both candidates propose adding a π0.5 teacher arm to T01's (the parent thread's) planned within-scene comparison: run the same 30 Robot-init cells from both nominal and perturbed starting robot poses, holding instructions and object states fixed, and report per-policy success rates paired by scene and seed. This separates a genuine pose-induced success drop from an intrinsically hard scene (C-0040, the shared-task-difficulty confound). Both candidates agree on reusing T01's existing BCall panel rather than generating it again, and on using three rollout seeds per cell for repeatability. [INFER]

**Five competing hypotheses must be discriminated.** The Robot-init deficit owned by C-0027 (parent thread T01) has five mechanistic candidate explanations: C-0043 (teacher-inherited behavior), C-0039 (student's training distribution excludes perturbed starts — an out-of-distribution coverage gap), C-0044 (12M capacity or 8-bit int8 vision-encoder precision limit), C-0040 (the 30 Robot-init cells over-sample intrinsically hard base tasks; no distinct pose-shift effect), and C-0037 (faulty opening-command chunk from the unfamiliar start). Both candidates provide prediction tables structured around these five. [OBS:knowledge/claims.jsonl]

**The teacher-timing difference between g360 and g339 is a cross-system confound that limits mechanistic attribution.** g360 runs the teacher at native timing (five-action execution window, zero simulated delay), while g339 runs BCall on the board with measured deployment delay. Teacher success where the student fails could reflect the absence of timing pressure rather than better robustness to the pose shift. Both candidates acknowledge this limit; it means the success-overlap analysis answers "do teacher and student fail the same cells?" but does not by itself distinguish distillation failure from timing failure. [INFER]

---

## 2. Divergent

**First candidate only:**

**Open-loop first-chunk command-divergence test with ΔΔ statistic.** One candidate proposes running teacher and student policy forward passes on matched reset frames for all 30 perturbed Robot-init cells and their 30 nominal-start counterparts (3 fixed flow-head noise seeds each, identical observation, instruction, and history), computing the signed planar approach-heading error per first 8-action chunk and the per-dimension L2 and cosine teacher–student divergence Δ, and reporting ΔΔ = mean_scene[Δ(perturbed) − Δ(nominal)]: does the student diverge *more* from the teacher once the start is perturbed? Estimated cost is ~0.3–0.5 GPU-h (open-loop forward passes only, no episode rollouts). The prediction table distinguishes C-0043 (ΔΔ ≈ 0, teacher signed error tracks the offset direction — under-correction) from C-0044 and C-0039 combined (ΔΔ > 0, student diverges from a target-directed teacher on perturbed starts) and from C-0040 (ΔΔ ≈ 0 but teacher first chunk is also target-directed and unclipped on both starts, with difficulty appearing only later). The review of this candidate accepted the experiment design but required the causal language to be softened: ΔΔ ≈ 0 establishes a shared command-level behavioral signature; it does not prove that the student's command was caused by teacher supervision, since both models could respond independently to the same difficult geometry. With that softening the experiment survives as the second-ranked diagnostic. [INFER]

**Distillation-coverage records check.** The same candidate proposes a CPU-only audit (0 GPU-h) of BCall's realized distillation data to determine whether teacher-generated action labels included perturbed Robot-init-like starting poses. This separates two senses of "inherited": (a) the teacher's policy function is brittle and the student copies it on states that were covered by teacher labels (C-0043 proper), versus (b) the teacher never produced labels at perturbed starts, so the student has no supervision there and the gap is an OOD coverage failure (C-0039). These two senses predict identical success-overlap results but different remedies, and the ΔΔ test cannot separate them alone. This check costs zero GPU-hours and is a necessary interpretive control for the other two experiments. [INFER]

**Second candidate only:**

**Join-design protocol with duplicate-key invalidation sanity check.** One candidate specifies verifying the teacher checkpoint against the distillation source, explicitly handling missing and duplicate pairs in the g360-vs-g339 join, and planting a duplicate key in the sanity check to verify the join is correctly invalidated. This guards against silent data-alignment errors that would produce misleading teacher-student overlap counts — an important protection for a comparison that depends on exact cell-key matching. [INFER]

**Task-cluster bootstrap for uncertainty.** The same candidate proposes resampling whole base tasks (with all their episode pairs intact) rather than individual episodes. This is methodologically correct for correlated clustered data: episodes within a base task share scene layout and approach geometry and are not independent draws. [INFER]

**First-missed-milestone analysis in the closed-loop rollout.** The same candidate adds distinguishing the manipulation stage at first failure — failure to lift the intended object versus failure to place it after lifting. If teacher and student fail at the same stage on the same cell, the mechanistic explanation narrows; if they fail at different stages, the inheritance story is more complicated and the results hand back to T01 for the C-0037 and C-0038 mechanisms. [INFER]

**g338 float-simulation sensitivity comparison.** The same candidate proposes repeating the teacher-student overlap table against g338 — the BCall float simulation with a fixed two-step deployment delay — alongside the board g339 comparison, to show whether the interpretation depends on the student execution setting. [INFER]

---

## 3. Conflicts

**Conflict 1: Which experiment deserves top rank.**

One candidate ranks the open-loop command-divergence test first, arguing it most directly discharges C-0043's falsification clause ("demonstrating an inherited error additionally requires linking it to the teacher's supervision"). The other candidate ranks the success-overlap records analysis first, arguing it tests C-0043's explicitly stated ledger prediction at near-zero marginal cost. The review of the first candidate sides with the second: C-0043's ledger entry states "shared teacher-student failures establish only a behavioural comparison — demonstrating an inherited error additionally requires linking it to the teacher's supervision," and the ΔΔ test (as softened by the review) also establishes only a behavioral comparison, at the command level. Neither experiment alone reaches "linking it to the teacher's supervision" in the full causal sense; the records check is what comes closest. The cheapest resolving action is to establish g360's availability — if records exist, both the records analysis and the coverage audit cost nothing and should run first regardless of this ranking debate.

**Resolution**: Rank the success-overlap records analysis first (cheapest; tests C-0043's stated success-level ledger prediction), the ΔΔ command-divergence test second (adds command-level mechanistic detail at ~0.4 GPU-h), and the distillation-coverage audit as a parallel zero-cost interpretive check.

**Conflict 2: Whether the ΔΔ test distinguishes C-0039 from C-0044.**

One candidate's prediction table places C-0039 (OOD coverage gap) and C-0044 (capacity/int8 limit) in the same row: both predict ΔΔ > 0 with a target-directed teacher. The review of that candidate correctly identifies this as a failure of the claimed four-way discrimination: the ΔΔ test is a three-way discriminator at best (C-0043 versus C-0039/C-0044 combined versus C-0040). Fully separating C-0039 from C-0044 requires the distillation-coverage audit: if training labels cover perturbed starts, ΔΔ > 0 favors C-0044; if they are nominal-only, C-0039 is consistent with either outcome.

**Resolution**: Acknowledge in the preregistration that ΔΔ > 0 establishes "student-specific failure but cannot distinguish OOD-coverage from capacity/precision." The coverage audit (Exp-γ) is the cheapest additional action to separate them.

---

## 4. Dropped

**The claim that ΔΔ ≈ 0 is "decisive" for C-0043's causal claim.** The review of the first candidate identified this as a fatal flaw: command agreement is consistent with two models independently responding to the same difficult geometry. It shows a shared behavioral signature at the command level, not proof of supervision inheritance. The ΔΔ statistic survives, but its interpretation is weakened throughout. [dropped: fatal flaw — command agreement cannot establish causal inheritance from teacher supervision]

**Use of the 89.5% aggregate teacher headline as a nominal-start known-answer sanity check.** This figure covers all 210 LIBERO-Plus Spatial cells [OBS:CHARTER.md], not the specific 30 nominal-start counterparts of the Robot-init cells, which may skew harder than the aggregate. Using it as a floor for a 30-cell nominal-start run would flag genuine task difficulty as a harness error. Replaced with an internal consistency check: the same frozen snapshot run twice must reproduce identical first-chunk commands and episode observations. [dropped: inappropriate baseline — 89.5% is aggregate Spatial, not 30-cell nominal-counterpart subset]

**OBS:RESEARCH.md from the second candidate.** No file named RESEARCH.md appears in the project index. The underlying arithmetic — 30 cells × 2 poses × 3 seeds = 180 teacher episodes — is correct and tagged [INFER] below. [dropped: fabricated file reference for a simple multiplication]

**The claim of "four-way discrimination" for the ΔΔ test.** Because C-0039 and C-0044 share the same ΔΔ-prediction row, the test supports only a three-way separation. The preregistrations below are adjusted accordingly. [dropped: overstated discrimination]

---

## 5. Ranked shortlist

| Rank | Experiment | Target claims | Est. GPU-h | Justification |
|------|-----------|---------------|-----------|--------------|
| 1 | Exp-α: Teacher-failure-overlap records analysis | C-0043 stated prediction (success level) | ≈ 0 if g360 available | Cheapest; tests C-0043's ledger prediction; B's join-design and task-cluster bootstrap make it robust to data-alignment errors |
| 2 | Exp-β: Open-loop first-chunk ΔΔ command comparison | C-0043 vs C-0039/C-0044 combined vs C-0040 (command level) | ≈ 0.3–0.5 | Adds command-level mechanistic detail at minimal GPU cost; complements the success-level picture from Exp-α |
| 3 | Exp-γ: Distillation-coverage records check | C-0043 vs C-0039 disambiguation | 0 (CPU only) | Zero cost; necessary to interpret Exp-β's ΔΔ result; separates policy-brittleness from coverage-gap |

The within-scene paired-pose closed-loop rollout (combining both candidates' second proposals) is preregistered separately as Exp-δ but is not ranked in the top three: it costs ~3–6 GPU-h for the teacher arm, adds the closed-loop behavioral picture, and is more valuable after Exp-α establishes the success-overlap picture. It should be queued after Exp-α and Exp-β results are known.

---

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0043","notes":"Synthesis iter 14: three experiments preregistered — Exp-α (teacher-failure-overlap records analysis on g360 vs g339; near-zero GPU-h if g360 available), Exp-β (open-loop ΔΔ command comparison on matched perturbed/nominal reset frames; ~0.3–0.5 GPU-h), Exp-γ (distillation-coverage records audit; 0 GPU-h). ΔΔ≈0 on Exp-β establishes a shared command-level behavioral signature only, not proof of causal supervision inheritance; causal reading requires Exp-γ confirming training labels covered perturbed starts. C-0039 and C-0044 share the same ΔΔ>0 prediction row in Exp-β; Exp-γ is the discriminating action. Exp-α alone can support or begin to refute C-0043 at the success level. The 89.5% aggregate teacher headline is not a valid sanity-check floor for the 30-cell nominal-start sub-panel."}
```

```refs-jsonl
{"id":"arXiv:2510.13626","title":"LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models"}
```

---

## Concept diagram

```concept
flowchart LR
  NI["nominal init"] --> TF["pi0.5 teacher\nforward pass"]
  PI["perturbed init (changed)"] --> TF
  NI --> SF["BCall student\nforward pass"]
  PI --> SF
  TF --> TC["teacher first chunk\n(signed heading error)"]
  SF --> SC["student first chunk\n(signed heading error)"]
  TC & SC --> DD["ΔΔ stat: Δ(perturb) − Δ(nom)\nC-0043 vs C-0039/C-0044/C-0040"]
```

---

~~~brief
**What changed.** Thread T04 moves from a question ("does the π0.5 teacher fail on the same perturbed-init cells?") to a concrete three-experiment diagnostic stack that discriminates five competing explanations for BCall's Robot-init deficit, with the two most informative experiments costing near-zero GPU-hours if the planned teacher simulation is available.

**Question.** Does the π0.5 teacher used to distill BCall fail on the same 30 Robot-init perturbed-start cells where BCall fails on the board (20/30), and do teacher and student issue similar first-chunk commands from those states — consistent with the student having inherited the teacher's pose-shift brittleness rather than developing a new student-specific gap?

**Result.** Three diagnostic experiments are ready to run: (1) a near-zero-cost records analysis comparing the planned teacher simulation outcomes against the completed board run, cell by cell; (2) an open-loop command-divergence test (~0.4 GPU-hours) asking whether the student's command diverges from the teacher's more on perturbed than on nominal starts; and (3) a free CPU audit checking whether BCall's distillation labels included any perturbed-start teacher trajectories. Together these three distinguish teacher-inherited behavior from a student-specific coverage gap, capacity limit, or task-difficulty confound.

**Why we think so.** Both independent models agreed on the core experiment design, and neither review found any fatal flaws in the second candidate's proposals. The first candidate's command-divergence proposal was accepted after softening its causal language: a shared command-level signature is evidence consistent with C-0043 but does not prove supervision inheritance on its own.

**What would prove it wrong.** The teacher succeeds on the specific board-failure cells where BCall fails; that result would locate the gap on the student or deployment side and refute C-0043's stated success-level prediction.

**Disagreements.** Both models agreed on the experiments to run; they differed only on which to rank first (command test vs. records analysis). Resolved by ranking the records analysis first because it tests C-0043's stated ledger prediction at the lowest cost.

**Next.** Run Exp-α (records analysis, ~0 GPU-hours if g360 available) and Exp-γ (distillation-coverage audit, 0 GPU-hours) in parallel, then Exp-β (open-loop command comparison, ~0.4 GPU-hours); proceed to S8 to analyze results.
~~~

---

~~~prereg
# Preregistration — Exp-α: Teacher–BCall success overlap on 30 Robot-init cells

## Target claims
Directly tests C-0043's stated prediction. Also informs C-0039 and C-0044 at the success level, and complements C-0037 (opening-command error) by establishing whether the teacher failure pattern matches the student's.

## Background
BCall (a 12M-parameter student policy distilled from π0.5 and deployed on a Raspberry Pi 5 with Hailo-8L NPU) scored 20/30 on board and 19/30 in float simulation on the 30 Robot-init cells — the weakest family of the 210-cell LIBERO-Plus Spatial panel (C-0027). C-0043 predicts that π0.5 itself fails the same Robot-init cells when run in simulation at native timing. g360 is the planned teacher simulation over the same 210 Spatial cell keys.

## Setup and measurement
Obtain g360's per-cell success/failure outcomes for the 30 Robot-init cells. Cross-join to g339 (BCall board run on the same 30 cells) by base task, variant, instruction, and realized initial scene and robot state. Verify the teacher checkpoint against the distillation source before reading any outcomes. Explicitly report and handle missing, duplicate, and unverifiable cell pairs. Report the full paired 30-row success/failure table.

**Primary contrast**: teacher failure rate on the 10 board-failure cells minus teacher failure rate on the 20 board-success cells, in percentage points, with task-clustered bootstrap (resample whole base tasks with their cell pairs intact). Report how many of the 10 board-failure cells the teacher also fails.

**Sensitivity check**: repeat the overlap table against g338 (BCall float simulation with fixed two-step delay) to show whether the interpretation is robust to the student execution setting.

**Timing note**: g360 runs the teacher at native five-action execution window with zero simulated delay; g339 runs BCall on the board with measured deployment delay. Teacher success on a board-failure cell does not by itself locate the gap at distillation versus timing.

## Predicted outcomes

| Hypothesis | Teacher failure rate on 10 board-fail cells | Teacher–BCall per-cell overlap |
|---|---|---|
| C-0043 (teacher-inherited) | High; teacher fails ≥ 6/10 of them; positive contrast with 95% CI above 0 | High positive correlation |
| C-0039 or C-0044 (student-specific gap) | Low; teacher succeeds on most board-fail cells; contrast near 0 or negative | Low / no correlation |
| C-0040 (shared task difficulty) | Teacher fails at a similar rate in both groups; little additional drop tied to the pose perturbation | Weak correlation driven by scene identity, not pose |

## Known-answer sanity checks
(a) Plant a synthetic teacher column identical to the board column; must recover exactly 10 joint failures, 20 joint successes, and a 100-percentage-point contrast. (b) Plant a duplicate cell key; the join must be invalidated and the row flagged as unverifiable, not silently counted. (c) Verify the checkpoint hash before reading outcomes; a hash mismatch aborts the analysis.

## Estimated cost
Near-zero additional GPU-hours and board-hours if g360 per-cell records exist. If g360 is still pending, cost equals completing the planned teacher simulation (~12 GPU-h sim, the per-experiment cap). [INFER]

## Ledger consequences
Positive contrast with 95% CI above zero: C-0043 moves toward observed for the success-level half of its prediction; proceed to Exp-β and Exp-γ for the command-level and coverage confirmation. Teacher succeeds on all 10 board-failure cells: C-0043's success-level prediction is refuted on this panel; gap localizes to the student or deployment side; route to T01 (C-0039/C-0044). Mixed or wide-interval result: C-0043 remains hypothesized; record both discordant counts; run Exp-β for command-level evidence.

```predictions
primary_contrast_direction: positive     # teacher fails more of the 10 board-failure cells
primary_contrast_ci_lower_bound: 0       # 95% CI lower bound above 0 percentage points
teacher_fails_board_fail_cells: ">=6/10" # at least 6 of the 10 board-failure cells also fail for teacher
refuted_if: "teacher succeeds on all 10 board-failure cells (contrast ≤ 0 with CI entirely ≤ 0)"
```
~~~

---

~~~prereg
# Preregistration — Exp-β: Open-loop teacher–student first-chunk command divergence (ΔΔ test)

## Target claims
Discriminates C-0043 (teacher-inherited behavior) from C-0039/C-0044 (student-specific failure — coverage gap or capacity/precision limit) and C-0040 (shared task difficulty) at the command level, as a complement to Exp-α's success-level measurement.

## Background
C-0043 predicts not only that teacher and student fail the same cells (Exp-α) but that the student's error reflects the teacher's command on those states. C-0037 (parent hypothesis; thread T01) predicts an under-correcting first-chunk command on perturbed starts. The ΔΔ test asks whether the student diverges from the teacher *more* once the start is perturbed — if not, they share a command-level signature; if yes, the gap is student-specific. The result establishes a behavioral signature at the command level; causal attribution to teacher supervision requires Exp-γ's coverage audit.

## Setup and measurement
For each of the 30 Robot-init cells identify the matched nominal-start version of the same base scene (the perturbation is an offset applied to the nominal initial pose, so matched pairs exist by construction; verify this in Exp-γ). Run teacher and student policy forward passes on the matched perturbed and nominal reset frames with 3 fixed flow-head noise seeds each (identical observation, instruction, and history across policies; no-op replay must reproduce the recorded factual command to max-diff 0 before reading new outputs). Report:

1. Per chunk: the **signed planar approach-heading error** relative to the intended target and **correction magnitude** toward the target on perturbed starts.
2. The **teacher–student action-chunk divergence** Δ — per-dimension L2 and cosine of the first 8-action chunk — on nominal and on perturbed starts, paired by scene and seed.
3. **ΔΔ = mean_scene[Δ(perturbed) − Δ(nominal)]**, with a task-clustered bootstrap (resample whole base tasks with their scene pairs intact). Report both the ΔΔ statistic and the teacher's own signed heading error on perturbed vs nominal starts.

**Note**: ΔΔ ≈ 0 combined with a teacher under-correction signature is consistent with C-0043 but is not proof of causal supervision inheritance. Fully separating C-0039 from C-0044 requires Exp-γ.

## Predicted outcomes

| Hypothesis | ΔΔ (perturbed − nominal divergence) | Teacher's own signed error on perturbed starts |
|---|---|---|
| C-0043 (teacher-inherited signature) | ≈ 0 (student continues to track teacher from perturbed starts) | Under-correction: signed error tracks the offset direction, with clipping/saturation higher than on nominal |
| C-0039 or C-0044 (student-specific) | > 0 (student diverges from teacher specifically on perturbed starts) | Teacher stays target-directed, unclipped |
| C-0040 (shared task difficulty) | ΔΔ ≈ 0 AND teacher first chunk is target-directed and unclipped on both starts; any failure manifests later in the episode | No init-shift signature in either model's first chunk |

C-0039 and C-0044 share the same ΔΔ > 0 prediction row; Exp-γ's coverage audit separates them.

## Known-answer sanity checks
(a) On nominal starts both models must emit target-directed, unclipped first chunks (signed error ≈ 0); if not, the axis/orientation convention is wrong and the run is void. (b) Inject a synthetic start offset of known sign on a held-out nominal cell; the signed-error axis must flip accordingly. (c) No-op replay must reproduce the recorded factual command to max-diff 0.

Define the signed planar heading error axis, agreement tolerance, clipping threshold, and task-clustering boundary before examining any results.

## Estimated cost
≈ 0.3–0.5 GPU-h (open-loop forward passes only; no episode rollouts; dominated by π0.5 startup). Far under the ≤12 GPU-h/experiment cap. [INFER]

## Ledger consequences
ΔΔ ≈ 0 with teacher under-correction: C-0043 is consistent at the command level; pair with Exp-γ — if training labels covered perturbed starts (C-0043 proper), advance to S3 for a mechanistic hypothesis about the teacher's supervision. ΔΔ > 0 with target-directed teacher: student-specific failure; route back to T01's C-0039/C-0044 work. ΔΔ ≈ 0 with teacher first chunk also unclipped and target-directed: evidence for C-0040 (task difficulty, failure is later); reframe C-0027 and route to T01.

```predictions
delta_delta_direction: near_zero         # ΔΔ ≈ 0 under C-0043; > 0 under C-0039/C-0044
teacher_signed_error_direction: "tracks offset direction (under-correction) under C-0043; target-directed under student-specific hypotheses"
refuted_if: "ΔΔ significantly > 0 with teacher first chunk target-directed and unclipped on perturbed starts (95% CI entirely above 0)"
```
~~~

---

~~~prereg
# Preregistration — Exp-γ: Distillation-coverage audit of perturbed Robot-init starts

## Target claims
Separates C-0043 (teacher's policy function is brittle; student copies it on covered states) from C-0039 (teacher never produced labels at perturbed starts; student's error is an OOD gap). Also verifies the matched-pair and opposite-sided-offset structure assumed by Exp-β.

## Background
"Inherited" has two distinct senses for C-0043. Sense (a): the teacher's policy is brittle to init-pose shifts, and the student was distilled from those brittle labels — genuine policy brittleness inheritance. Sense (b): the teacher never queried on perturbed starts, so the student has no supervision for those inputs — an OOD coverage gap (C-0039). Both senses predict the same success-overlap result in Exp-α and the same ΔΔ ≈ 0 result in Exp-β, but they predict different things for any corrective action. This zero-GPU-hour audit resolves the ambiguity.

## Setup and measurement
From BCall's realized distillation and BC data provenance:
1. **Coverage check**: Were the teacher-generated action labels drawn only from nominal initial poses, or do they include perturbed Robot-init-like starting states? Report the fraction of distillation episodes per family and whether any perturbed-start teacher trajectories appear in BCall's training corpus.
2. **Matched-pair geometry check**: Verify that each of the 30 Robot-init cells has a corresponding nominal-start version of the same base scene used in Exp-β. Check whether opposite-sided start offsets exist among the 30 cells (required for the signed-heading-error axis test in Exp-β's sanity check).
3. **Provenance reconstruction**: For one Robot-init cell whose training episode is known, reproduce the documented file/episode count; it must match exactly (known-answer check).

## Predicted outcomes

| Finding | Interpretation |
|---|---|
| Training labels include perturbed starts | Shared failure (Exp-α) and shared command signature (Exp-β) is genuine policy brittleness; C-0043 proper interpretation stands |
| Training labels are nominal-only | Any shared failure reflects at least partially C-0039 (OOD); if Exp-β also shows ΔΔ ≈ 0, C-0043 must be restated as "inherited test-time policy brittleness" and C-0039 is a concurrent explanation |
| Matched pairs verified, opposite-sided offsets exist | Exp-β signed-error sanity check (c) is valid; proceed |
| Matched pairs incomplete or offsets absent | Exp-β must be scoped to the available pairs; re-report with actual N |

## Estimated cost
0 GPU-h (CPU log and provenance analysis only). [INFER]

## Ledger consequences
Coverage includes perturbed starts → C-0043's strong interpretation is consistent; no ledger update needed unless combined with Exp-α/β results. Labels are nominal-only → update C-0039 notes to flag the coverage-confirmed interpretation; C-0043 notes get a caveat. Matched-pair absence → update Exp-β scope before it runs.

```predictions
coverage_verdict: "perturbed_start_labels_present OR nominal_only"
matched_pairs_verified: true
refuted_if: "matched pairs do not exist for the 30 Robot-init cells (Exp-β cannot be run as designed)"
```
~~~

---

## Vote reasoning

T04 owns C-0043 narrowly. Three experiments have now been preregistered covering the success-level, command-level, and coverage dimensions of the hypothesis. There is no additional experiment design worth doing for C-0043 before seeing results: the discriminating questions are covered, the costs are low, and running more design cycles would not add information. Once the experiments are queued (mine_pending populated) the guard for S8 is satisfied. The only productive action for T04 now is to wait for data.

```vote
next: S8
focus: [C-0043]
reason: "Three experiments for C-0043 (teacher-inherited Robot-init failure) are preregistered: Exp-α (teacher-failure-overlap records analysis on the planned g360 teacher simulation), Exp-β (open-loop first-chunk ΔΔ command comparison), and Exp-γ (distillation-coverage audit); T04 should wait for these results before forming new hypotheses."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```