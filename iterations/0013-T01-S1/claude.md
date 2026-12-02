# Stage S1 — Diagnose: experiment proposals for C-0027 (thread T01, "Robot-init is the weakest observed board family")

## Summary
C-0027 is the finding that, on a 210-cell fresh LIBERO-Plus Spatial panel (seven perturbation families × 30 cells, **one episode per cell**, init 0, seed 5000), the perturbed-initial-robot-pose family ("Robot-init") is the weakest family for the deployed policy BCall — a 9.5M-parameter 8-bit vision encoder on the Hailo-8L plus a 12M-parameter flow action head — at board 20/30 and float-sim 19/30, with a BC-adapted 216M TurboVLA at 18/30 [OBS:context/latest_results.md]. My thread owns C-0027 and must discriminate among its in-focus child hypotheses: C-0037 (a faulty first open-loop command from an unfamiliar start), C-0038 (an arm-posture/clearance execution limit), C-0040 (the 30 cells simply over-sample hard base tasks), and C-0042 (the "weakest family" verdict is single-run ranking noise) [OBS:knowledge/claims.jsonl]. The teacher-inheritance hypothesis C-0043 is owned by thread T04 (its g360 π0.5 run over the same Spatial keys) and the training-init-OOD (C-0039), horizon-exhaustion (C-0041) and capacity/int8 (C-0044) hypotheses are out of my focus set, so I do not design for them here beyond noting where a result touches them.

I propose three diagnostics, ranked by expected information gain per GPU-hour. **E-A** is a zero-GPU retrospective + availability audit that directly tests C-0040's prediction and gates the rest. **E-B** is the decisive causal test: a within-scene paired nominal-vs-perturbed-start simulation with repeats and a pre-registered first-chunk command-vs-realized-motion readout, which separates a pose effect (C-0037/C-0038) from scene difficulty (C-0040) and from single-run variance (C-0042), and separates C-0037 from C-0038. **E-C** is a synthetic matched-start intervention that dissociates C-0037 from C-0038 by construction, run only if E-A shows the 30 benchmark cells lack the needed geometry-matched contrasts. All three respect the CHARTER per-experiment cap (≤ 12 GPU-h sim) and the 500 GPU-h remaining [OBS:CHARTER.md]. Which hypothesis dominates is genuinely unknown; the original panel contained no nominal-pose comparison, so there is no prior paired pose measurement to lean on [OBS:context/selection_line_queue.md].

A graveyard check found no entry about Robot-init or initial-pose sensitivity, so none of these re-proposes a killed idea [OBS:knowledge/graveyard.jsonl].

---

## Proposal E-A — Zero-GPU retrospective screening + record/geometry availability audit
**Rank 1 (information gain per GPU-hour), because its cost is ~0 GPU-h and it both produces never-computed observations and gates E-B/E-C.**

1. **Target claims / question.** C-0040 (shared base-task difficulty) and C-0042 (ranking variance), with a gating audit for C-0037 and C-0038. Question: do the Robot-init failures coincide with the base tasks that fail under the other six families, and do the records needed to run E-B/E-C (nominal-start counterparts, perturbed start poses and realized training-start records in comparable coordinates, opposite-sided offsets, geometry-matched postures) actually exist?

2. **What is measured (CPU only, existing g338 sim / g339 board panels).**
   - **Cross-family overlap:** Jaccard overlap of the *failing base tasks* of Robot-init against each other family, where LIBERO-Plus identifies the base task per cell (sensitivity: clustered by base task) [OBS:context/latest_results.md].
   - **Failure-mode and success-length split per family:** no-lift vs after-lift failure counts and success-episode step counts. The known panel totals already bound this: the board Robot-init family had 10 failures (20/30), while the whole 210-cell board panel had only 5 no-lift failures (38 failures, 5 no-lift, 33 after-lift), so **at least 5 of the 10 Robot-init failures occurred after some lift** [OBS:context/latest_results.md][INFER]. This caps a *pure no-lift* opening-command account at ≤ 5 of 10.
   - **Availability audit:** for each of the 30 Robot-init cells, whether the un-perturbed base task (nominal start) is reproducible at matched layout/object poses; whether perturbed start gripper pose and joint configuration are saved in comparable coordinates; whether opposite-sided start offsets and clearance-matched/posture-mismatched pairs exist among the 30; and whether realized distillation/BC training-start records exist to place the perturbed starts.

3. **Predicted outcome under each hypothesis** (cell = what E-A shows if that row dominates):

| Hypothesis | Cross-family failing-task overlap | Failure-mode / success length | Audit relevance |
|---|---|---|---|
| **C-0040** shared difficulty | **high** (same hard base tasks fail across families) | Robot-init mix ≈ other families | — |
| **C-0042** single-run variance | moderate and **inconsistent** across families | no distinctive mode | — |
| **C-0037** opening-command error | **low** (init-specific failures) | early/approach errors; bounded ≤ 5 no-lift | needs opposite-sided offsets present |
| **C-0038** arm-posture limit | **low** | missed-grasp at a contact/limit | needs geometry-matched posture pairs present |

If every hypothesis predicted the same overlap this would be worthless; C-0040 uniquely predicts high overlap, so the measurement discriminates.

4. **Smallest setup.** Pure re-analysis of the already-completed g338 (float sim) and g339 (board) panels; no model runs.

5. **Known-answer sanity check.** Inject a synthetic duplicated base task that is forced to fail in two families and confirm the overlap statistic reports it; hand-label the no-lift/after-lift state of ~5 episodes and confirm the automatic classifier agrees.

6. **Estimated GPU-hours.** ~0 (CPU-only re-analysis).

7. **Ledger impact and next stage.** High overlap + identical failure mix → C-0040 strengthened and C-0027's prediction ("failures concentrate at init-specific states, disjoint from other families") weakened; the thread moves toward reframing C-0027 as difficulty rather than an init boundary, but E-B still runs to confirm causally. Low overlap + after-lift-dominated failures + audit confirms matched starts exist → proceed to E-B. Audit finds no nominal counterpart or no matched postures → E-B must construct starts synthetically (→ E-C), and C-0038 cannot be read from the 30 cells alone.

---

## Proposal E-B — Within-scene paired nominal-vs-perturbed start simulation, with repeats and a first-chunk command-vs-realized readout
**Rank 2. The single most decisive measurement; it is the experiment both models converged on at the S3 vote [OBS:prev/decision.yaml].**

1. **Target claims / question.** C-0027, and jointly C-0037, C-0038, C-0040, C-0042. Question: holding the scene fixed and changing only the robot's initial pose, does the perturbation itself cause the failures (and if so, is the first command wrong or is a correct command under-executed), or do the same scenes fail from both poses, or does the outcome simply reverse across repeats?

2. **What is measured (frozen float BCall, deployment NFE4; fixed-in-advance metrics).**
   - **MD pose effect:** Δpose = success(perturbed) − success(nominal), paired by base scene, decomposed into failure stage (no-lift / lift-without-placement / placement), averaged over draws.
   - **MH repeatability (addresses C-0042):** with K draws per (scene, pose), the within-system outcome-reversal rate and the stability of Robot-init's rank against ≥ 1 neighbouring family re-run the same way.
   - **ME first-chunk command-vs-realized (separates C-0037 from C-0038), fixed before any absent signature is read as refutation** per the claims' falsification clauses [OBS:knowledge/claims.jsonl]: signed first-approach error = net commanded xy displacement over the first 8 actions (after [−1,1] clip + OSC scaling, 1 unit = 5 cm, the P-REACH convention [OBS:context/selection_line_queue.md]) projected onto the start-offset axis and onto the gripper→target bearing; first-chunk clip fraction = share of first-chunk action dims at the clip boundary; tracking = cosine and magnitude ratio of realized vs commanded gripper displacement over the approach segment.

3. **Predicted outcome under each hypothesis** (cell = predicted reading if that row dominates):

| Hypothesis | Δpose (perturbed − nominal) | Excess-failure stage | Signed first-approach error | First-chunk clip fraction | Realized vs commanded | Across-draw reversal / ranking |
|---|---|---|---|---|---|---|
| **C-0037** opening-command error | clearly negative | early / missed grasp | **tracks start-offset sign, under-corrects** | **elevated** | realized tracks the wrong/clipped command | stable, low reversal |
| **C-0038** arm-posture limit | negative, in constrained postures | missed grasp at contact/limit | command target-directed (no offset bias) | not elevated | **correct command, realized falls short at a limit** | stable, low reversal |
| **C-0040** shared difficulty | **≈ 0 (same scenes fail from both poses)** | same mix as nominal failures | no pose-linked bias | not elevated | command fine; failures not reach-stage | stable but pose-independent |
| **C-0042** single-run variance | ≈ 0 on average, noisy | no consistent stage | no reproducible signature | not elevated | **high reversal; Robot-init rank unstable** |

4. **Smallest setup.** 30 Robot-init scenes × {nominal, perturbed} start × K = 6 flow-noise/reset draws ≈ 360 sim episodes, plus the matched draws on one neighbouring family for the MH ranking check (reuse the g338 neighbour cells), on the **reset-drift-fixed harness with episode k pinned to init0 + k**, verifying the paired starts are identical to max frame-diff 0.0 as in P-NCON [OBS:context/selection_line_queue.md]. Reset dumps + traces recorded for ME. Toy/existing checkpoints only; no training.

5. **Known-answer sanity check.** (i) Exact no-op replay check on every head, as in P-REACH [OBS:context/selection_line_queue.md]; (ii) run one scene twice identically and confirm the paired machinery returns Δ = 0 with max frame-diff 0.0; (iii) plant a synthetic large start offset known to force a reach miss and confirm MD reports the expected pose penalty and ME reports offset-tracking error; (iv) positive control for the readout on a nominal-start BCall success (command target-directed, realized tracks within tolerance).

6. **Estimated GPU-hours.** ≈ 7 GPU-h sim (≈ 360–480 episodes at the g338 panel's throughput), within the ≤ 12 GPU-h cap.

7. **Ledger impact and next stage.** Δpose clearly negative + ME offset-tracking/clipping → C-0037 → `supported`; C-0040/C-0042 weakened; the pose mechanism is established and a conditional sequential Raspberry Pi confirmation at deployment timing is queued (one board job at a time) before any solution thread. Δpose negative + correct command, realized short → C-0038 → `supported`, C-0037 weakened. Δpose ≈ 0 with the same scenes failing from both poses → C-0040 → `supported`, C-0027's init-boundary prediction refuted (its `falsified_by` met) and C-0037/C-0038 weakened; escalate a direction-reframe to the PI. High across-draw reversal + unstable ranking → C-0042 → `supported`, C-0027 downgraded to a possible ranking artifact; cheapest next step is more repeats or a wider panel.

---

## Proposal E-C — Synthetic matched-start intervention: offset-only vs posture-only
**Rank 3. Run only if E-A shows the 30 benchmark cells lack opposite-sided offsets and clearance-matched posture pairs, which ME in E-B needs to separate C-0037 from C-0038.**

1. **Target claims / question.** C-0037 vs C-0038. Question: when the gripper start offset is varied with arm posture and clearance held fixed, versus the redundant joint configuration (hence clearance) varied with the gripper start pose held fixed, which manipulation reproduces the failures?

2. **What is measured.** The same pre-registered ME readout and success/stage outcomes as E-B, on two constructed arms: an **offset-only** arm (fix the base scene and arm-posture family, sweep opposite-sided gripper start offsets toward the fixed target) and a **posture-only** arm (fix the gripper start pose, vary the 7-DoF null-space joint configuration to move clearance/limit proximity).

3. **Predicted outcome under each hypothesis:**

| Hypothesis | Offset-only arm | Posture-only arm |
|---|---|---|
| **C-0037** opening-command error | **fails scale with offset; signed error tracks offset; command clips** | ≈ no effect |
| **C-0038** arm-posture limit | ≈ no effect given adequate clearance | **fails in low-clearance postures; command target-directed, realized short at a limit** |
| **C-0040** shared difficulty | ≈ no effect (same base scene) | ≈ no effect |
| **C-0042** variance | within-draw noise | within-draw noise |

C-0037 and C-0038 predict opposite arms, so the experiment discriminates; C-0040/C-0042 predict null in both, so a null does not falsely support a pose mechanism.

4. **Smallest setup.** ~6 base scenes × (5 offset-only + 5 posture-only constructed starts) × 4 draws ≈ 240 sim episodes, frozen float BCall, pinned resets, synthetic starts generated on CPU and verified reproducible (max frame-diff 0.0).

5. **Known-answer sanity check.** Construct one start with the gripper placed at a known joint-limit/collision and confirm ME reports a target-directed command with realized motion falling short (plants the C-0038 signature); construct one large-offset start with ample clearance and confirm the C-0037 signature is detected.

6. **Estimated GPU-hours.** ≈ 5 GPU-h sim, within the ≤ 12 GPU-h cap.

7. **Ledger impact and next stage.** A clean offset-only effect → C-0037 `supported`, C-0038 weakened; a clean posture-only effect → C-0038 `supported`, C-0037 weakened; both null → the pose account is not reproduced under controlled manipulation, strengthening C-0040/C-0042. Feeds the same board-confirmation decision as E-B.

---

## Why the top proposal beats the others
E-A ranks first on information gain per GPU-hour because it costs essentially nothing yet does real discriminative work and de-risks the spend that follows. It is the only proposal that directly tests C-0040's own prediction — that the Robot-init failures are the same hard base tasks that fail under the other six families — on data already in hand, and it already carries a hard bound from the panel totals (≥ 5 of 10 board Robot-init failures were after a lift, capping a pure no-lift opening-command account) [OBS:context/latest_results.md][INFER]. Just as importantly, it is a gate: the decisive experiment E-B assumes that nominal-start counterparts and paired start records exist in comparable coordinates, and that opposite-sided offsets and geometry-matched postures are present to let ME separate C-0037 from C-0038; if the audit shows they are not, E-B's ~7 GPU-h would be partly wasted and E-C becomes necessary instead. Running the free screening first is therefore not metric-gaming but correct sequencing — it can close C-0040 cheaply, and it tells us whether to send the GPU-hours to E-B or to E-C. E-B remains the experiment with the highest *absolute* information gain (it is the only one that establishes causation on the real benchmark cells and simultaneously addresses the variance hypothesis through repeats), and it is the natural immediately-following step; E-A simply earns its GPU-hours first.

*Thread-coordination note:* E-B's repeatability/reversal measurement overlaps Codex's open C-0028 (whether per-cell board/sim disagreements recur), so the neighbour-family repeats should extend that work rather than duplicate it; the teacher comparison (C-0043) is left to thread T04's g360 run and is deliberately not designed here [OBS:STATE.yaml].

*Parking lot (out of scope, noted only):* TurboVLA's long open-loop stretches (mean 25 control steps per decision) touch the retired deadline/solver-depth line (G-0001/G-0002); it is not revived, and its `revive_if` (a pre-dispatch signal predicting deadline crossings with AUC > 0.6) is not met [OBS:knowledge/graveyard.jsonl].