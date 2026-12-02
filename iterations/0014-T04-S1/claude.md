I now have what I need. I'm thread **T04**, scope **C-0043** ("Teacher-inherited behaviour under init shift"), parent **C-0027** (Robot-init is the weakest board family). Stage **S1 — Diagnose**: design observation-generating / discriminative experiments, no methods or solutions.

Below is my answer (Markdown to stdout).

---

# S1 Diagnose — thread T04 (C-0043: teacher-inherited behaviour under init shift)

## Summary

My thread owns one hypothesis: that the deployed 12M BCall student fails the LIBERO-Plus Spatial **Robot-init** cells (perturbed initial robot pose) because the π0.5 teacher it was distilled from is *itself* brittle to initial-pose shift, so the student's failures are inherited from the supervision source rather than introduced by distillation, the 12M capacity, or int8 quantization (C-0043). The one prediction currently attached to C-0043 — "the teacher fails the Robot-init cells the student also fails" — is already answered almost for free by the queued g360 run (π0.5, sim, native timing, the same 210 Spatial cell keys), so re-proposing a bare teacher-vs-student success overlap would add nothing. The scientific gap, and what C-0043's own `falsified_by` clause demands, is that a *shared failure is only a behavioural correlation*: to call the error "inherited" I must (a) show the teacher is specifically **init-shift**-sensitive on these scenes (not just failing hard tasks, which would be C-0040), and (b) **link the student's failing command to the teacher's command** on the same state. All three proposals below are diagnostic (no remedy is proposed), and every one is cheap because the student float-sim per-cell outcomes (g338) and the perturbed-start teacher rollouts (g360) already exist or are queued; my experiments add only the matched *nominal-start* teacher conditions and open-loop readouts. I am most confident in Proposal 1.

Competing hypotheses I am discriminating against (all children of C-0027; the non-C-0043 ones are owned by thread T01, so I consume T01's student panels rather than regenerate them):
- **C-0043** (mine): teacher is init-shift-brittle *and* the student copies the teacher's command.
- **C-0039**: perturbed starts are outside BCall's realized distillation/BC training-init distribution (student-specific coverage gap). [FACT:arXiv:2510.13626]
- **C-0044**: 12M capacity / int8 precision limit (student-specific).
- **C-0040**: the 30 Robot-init cells over-sample intrinsically hard base tasks; no distinct init boundary for anyone.
- **C-0037**: student issues a faulty first open-loop chunk (under-correction tracking the start offset) — the mechanism; the teacher contrast decides whether that mechanism is inherited.

A verified external prior raises C-0043's plausibility but cannot settle it on our 30 cells: the LIBERO-Plus study reports robot-initial-state perturbation collapsing success from ~95% to <30% across many VLAs, i.e. a cross-model phenomenon [FACT:arXiv:2510.13626]. That it is cross-model is as consistent with "every VLA including our teacher is brittle" (C-0043) as with "it is a generic hard shift that also hits the student independently" (C-0039/C-0040), so I still need the teacher-vs-student contrast on our exact cells. [INFER]

---

## Proposal 1 (top) — Teacher-vs-student first-chunk command divergence on matched perturbed-vs-nominal starts

**Target claims.** Discriminates C-0043 from C-0044, C-0039 and C-0040, and tells whether the C-0037 opening-command signature (if present) is inherited.

**What is measured (open-loop, no rollout).** For each of the 30 Robot-init cells there is a nominal-start version of the same base scene (the perturbation is an offset applied to the nominal initial pose, so matched pairs exist by construction — a records check in Proposal 3 confirms this and whether opposite-sided offsets are present). On each matched pair I query, on the *identical* reset observation (both camera views, history, instruction, sampled flow-head noise held fixed and the recorded factual command reproduced first, following the project's no-op-replay discipline used in g357/g361):
1. The student BCall first 8-action chunk and the π0.5 teacher first chunk.
2. Per chunk: the **signed planar approach-heading error** relative to the intended target and the **correction magnitude** toward the target (does the command compensate the start offset or point back toward the side the gripper started from), plus clipping/saturation rate.
3. The **teacher–student action-chunk divergence** Δ (per-dimension L2 and cosine of the first chunk), on nominal and on perturbed starts.

The decisive statistic is a **difference-in-differences**: ΔΔ = mean_scene[ Δ(perturbed) − Δ(nominal) ], paired by scene, with a task-clustered bootstrap. It asks: does the student's command *diverge from the teacher's more* once the start is perturbed? Alongside it I read the teacher's own signed error on perturbed vs nominal (is the teacher itself init-shift-sensitive).

**Predicted outcome under each hypothesis.**

| Hypothesis | Teacher-student divergence ΔΔ (perturbed − nominal) | Teacher's own signed first-chunk error on perturbed starts |
|---|---|---|
| C-0043 teacher-inherited | ≈ 0 (student still tracks teacher) | Teacher under-corrects, signed error tracks the offset side (same signature as student) |
| C-0044 capacity / int8 | > 0 (student diverges from teacher on perturbed) | Teacher stays target-directed, well-scaled |
| C-0039 training-init OOD | > 0 (student-specific) | Teacher target-directed (teacher saw/handles these starts) |
| C-0040 shared task difficulty | ≈ 0 | Teacher first chunk is *also fine* (target-directed, unclipped); failure, if any, is later — no init signature for either model |

Because the rows differ, the experiment has discriminating power; C-0043 is the unique row with ΔΔ≈0 **and** a teacher under-correction signature.

**Smallest setup.** The 30 perturbed reset frames + their 30 nominal counterparts, 3 fixed policy-noise seeds each for the stochastic flow head; student forward passes locally, teacher forward passes via the same π0.5 remote path g360 uses. No episode rollouts. Reuse the g338/g357 dump tooling for reset frames and the signed-error/clipping readout from the C-0037 command-vs-realized analysis (T01's readout), applied here to the teacher.

**Known-answer sanity check.** (i) On nominal starts both models must emit target-directed, unclipped first chunks that reach grasp range (both are known to succeed nominally); if the signed-error axis is not ≈0 on nominal, the axis/orientation convention is wrong and the run is void. (ii) Inject a synthetic start offset of known sign on a held-out nominal cell: the signed-error axis must flip accordingly. (iii) No-op replay must reproduce the recorded factual command to max-diff 0, as in g357.

**Estimated cost.** Open-loop forward passes only: ≈ **0.3–0.5 GPU-h** (dominated by π0.5 remote startup), far under the ≤12 GPU-h/exp cap. [INFER]

**Ledger consequences & next stage.** ΔΔ≈0 with a teacher under-correction signature ⇒ C-0043 moves toward `supported` at the command level and C-0044/C-0039 weaken on their command-divergence prediction; synthesis would promote the teacher-contrast claim and the follow-up is S2/S3 on *why* the teacher under-corrects (does its supervision carry the error). ΔΔ>0 with a target-directed teacher ⇒ C-0043 `refuted` on the linkage clause and the gap localizes to the student side (hands off to T01's C-0039/C-0044). Teacher-fine-on-first-chunk-too ⇒ evidence for C-0040 (reframes C-0027 as task difficulty), routed back to T01. Any of these is logged as a new observation under C-0043 (next free id C-0045).

---

## Proposal 2 — Teacher within-scene nominal-vs-perturbed paired success (behavioural inheritance test)

**Target claims.** C-0043 vs C-0040 at the closed-loop behavioural level; complements Proposal 1 (command-level) with the success-level readout.

**What is measured.** The teacher's own **init-shift success drop**, paired by scene: teacher success on each perturbed Robot-init cell (from the queued g360 run — free) minus teacher success on the matched **nominal-start** version of the same 30 base scenes (the new cost). Overlay the student's own nominal-vs-perturbed drop, which is exactly the within-scene paired start panel **T01 already owns for C-0040/C-0037** — I consume it by reference rather than regenerate it. The contrast of interest is whether the teacher's per-scene drop correlates with the student's per-scene drop.

**Predicted outcome.**

| Hypothesis | Teacher drop nominal→perturbed | Teacher-vs-student per-scene drop correlation |
|---|---|---|
| C-0043 inherited | Large, on the same scenes the student drops | High positive |
| C-0044 / C-0039 student-specific | Small (teacher robust to the shift) | Low / none |
| C-0040 task difficulty | Teacher fails the same scenes on the **nominal** start too (little *additional* drop from the perturbation) | Drops are small for both; failures are scene-identity, not pose |

**Smallest setup.** Teacher sim rollouts on the 30 **nominal-start** cells only (perturbed already in g360), 3 seeds for repeatability, native π0.5 timing, same reset/episode keys as g360.

**Known-answer sanity check.** The teacher on nominal LIBERO Spatial must reproduce its known strong Spatial performance (CHARTER records the π0.5 aggregate 89.5 on the same 210 cells vs our 84.8 headline [OBS:CHARTER.md]; note that 89.5 is an aggregate, which is *why* the per-cell g360 run is still needed). A nominal-start teacher score far below that flags a harness/timing error and voids the run.

**Estimated cost.** ≈ **3–6 GPU-h** (30 cells × 3 seeds of π0.5 sim rollouts), under cap. [INFER]

**Ledger consequences & next stage.** A large teacher drop concentrated on the student's failing scenes, with high per-scene correlation, supports the behavioural half of C-0043 and, combined with Proposal 1's command linkage, is the stronger case. A small teacher drop refutes C-0043 behaviourally and hands the weakness to T01. Teacher-fails-on-nominal-too supports C-0040 and reframes C-0027.

---

## Proposal 3 — Distillation-coverage records check (zero-compute control that makes C-0043's interpretation valid)

**Target claims.** Separates the two senses of "inherited" and is a prerequisite control for Proposals 1–2; borders C-0039, so I flag the overlap and keep it as a control, not a headline.

**What is measured (records/log analysis, no GPU).** From BCall's realized distillation/BC data provenance: were the teacher-generated action labels drawn only from **nominal** initial poses, or do they include perturbed Robot-init-like starts? Also verify the matched-pair and opposite-sided-offset structure Proposals 1–2 assume (the "do opposite-sided offsets and geometry-matched postures exist among the 30 cells" check noted in RESEARCH.md).

**Why it discriminates.** "Inherited" can mean (a) the teacher's *policy function* is brittle and the student copies it even on states the teacher labelled (C-0043 proper), or (b) the teacher simply never produced labels at perturbed starts, so there is no supervision there (C-0039, OOD). These predict the same raw success overlap but different things for a remedy. If the labels cover perturbed starts, a shared failure is genuine policy inheritance; if they do not, Proposal 1's divergence must be read as OOD, not capacity/precision.

**Predicted outcome.** Labels cover perturbed starts ⇒ C-0043 interpretation of Proposal 1 stands. Labels are nominal-only ⇒ any student under-correction is at least partly C-0039, and C-0043 must be stated as "inherited test-time policy brittleness" only if Proposal 1 also shows the teacher under-corrects at those starts.

**Known-answer sanity check.** Reproduce a documented file/episode count for one cell whose provenance is already recorded in the queue; it must match exactly.

**Estimated cost.** ≈ **0 GPU-h** (CPU log analysis). [INFER]

**Ledger consequences.** Feeds the reading of Proposals 1–2; on its own it reclassifies part of C-0027's weakness between C-0043 and C-0039. Coordinate with T01, which owns C-0039.

---

## Why the top proposal beats the others

Proposal 1 is the only experiment that directly discharges C-0043's own stated bar — "demonstrating an inherited error additionally requires **linking it to the teacher's supervision**" — because it compares the student's and teacher's *actual commands on the identical state*, not just whether both eventually fail. Proposal 2 and the queued g360 run establish only a behavioural correlation, which C-0043's `falsified_by` explicitly says is insufficient, and C-0040 (shared task difficulty) can manufacture that correlation with no init effect at all. Proposal 1 separates C-0043, C-0044, C-0039 and C-0040 in a single 2×2 of readouts (divergence difference-in-differences × teacher's own signed error), whereas Proposal 2 cannot by itself distinguish C-0044 from C-0039 and Proposal 3 is only a control. It is also the cheapest GPU experiment (≈0.3–0.5 GPU-h, no rollouts), so its information gain per GPU-hour is the highest, and it reuses existing reset dumps and T01's command readout, incurring only teacher forward passes. The natural sequence is Proposal 3 first (free, validates the matched-pair assumption and the meaning of "inherited"), then Proposal 1 (cheap, decisive on linkage), with Proposal 2 run only if Proposal 1 points to inheritance and a closed-loop success-level confirmation is wanted before any S3 preregistration.

**Parking lot (out of scope here).** Whether the teacher's under-correction, if confirmed, can be corrected by augmenting distillation with perturbed-start teacher queries is a *solution* and belongs to a later stage, not S1.

---

I've completed the S1 diagnose deliverable for thread T04. The three proposals target C-0043, are ranked by information gain per GPU-hour, and each carries a predicted-outcome table across the competing Robot-init hypotheses, a minimal setup, a known-answer sanity check, a cost estimate within the CHARTER cap, and its ledger/stage consequences. No files were written (S1 does not permit it); the answer is above. Nothing here requires a blocking human checkpoint.