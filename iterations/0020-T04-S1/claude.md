I have the full picture. Let me note the key situation before writing:

- I am thread **T04** (scope: C-0043, "Teacher-inherited behaviour under init shift"), re-entering **S1 Diagnose** at iteration 20.
- At iteration 14, Codex raised three unresolved-fatal objections to the two queued diagnostics (E-0027 = teacher-overlap rollouts, E-0028 = open-loop command probe), which sent T04 back to S1. My proposals must fix those objections, not re-issue the flawed designs.

I'll write the S1 output now.

---

# S1 Diagnose — Thread T04 (C-0043: Teacher-inherited behaviour under init shift), iteration 20

## Summary

Thread T04 owns one hypothesis: C-0043 — that the π0.5 teacher whose rollouts supplied BCall's distillation targets is itself brittle to perturbed starting poses, so BCall's weakness on the LIBERO-Plus Spatial Robot-init family (board 20/30, float sim 19/30) [OBS:context/latest_results.md, g339] reflects behaviour shared with its supervision source rather than a student-specific defect. No teacher result exists on these 30 cells yet [OBS:knowledge/claims.jsonl, C-0043]. The central difficulty is that "inherited" has two senses that predict **identical** teacher–student success overlap and identical command overlap — (a) the teacher's policy is brittle and the student copies it at test time (C-0043 proper), versus (b) the teacher never generated training labels at perturbed starts, so the student is simply out-of-distribution there (C-0039, training-init coverage gap) [OBS:knowledge/claims.jsonl, C-0043 notes]. I propose three diagnostics. The top one is a **0-GPU-h records/label-provenance check** that is the *only* thing able to separate (a) from (b); the other two are rollout and open-loop command experiments, each rebuilt to remove the three unresolved-fatal objections Codex raised at iteration 14 [OBS:prev/decision.yaml].

These three proposals supersede the two queued designs E-0027 and E-0028 (the iteration-14 preregs). The fixes they carry are called out inline.

---

## Proposal 1 (top) — Distillation label-provenance and pair-verification records check

**1. Target.** C-0043 versus C-0039 (training-init coverage gap); prerequisite for Proposals 2 and 3. It also addresses Codex's objection that the rollout experiment "lacks verified matched repeats" [OBS:prev/decision.yaml, codex round2].

**2. What is measured (CPU-only, no model forward passes).**
- For each of the 30 Robot-init cells: the realized perturbed initial robot pose, and the *distance of that pose to the nearest sample in BCall's realized distillation/BC training-init distribution*, in matched joint/end-effector coordinates. This is a **new observation nobody has produced** — the training-init distribution has never been laid alongside the 30 perturbed starts [INFER].
- Whether any sampled π0.5 teacher label in BCall's distillation pool was generated *at or near* each perturbed start (coverage present) or only at nominal starts (coverage absent).
- Matched-pair availability: every Robot-init cell has a nominal-start counterpart differing only in robot start; and whether opposite-sided start offsets exist among the 30 cells (needed by Proposal 3's signed-error axis).
- Teacher-checkpoint identity: the π0.5 checkpoint hash maps to a unique distillation source record.

**3. Predicted outcome under each competing hypothesis.**

| Hypothesis | Predicted records signature |
|---|---|
| C-0043 proper (teacher policy brittle, student copies at test time) | Perturbed starts lie **inside** realized training-init coverage (small nearest-neighbour distance) and teacher labels exist there — so a later observed teacher-student co-failure cannot be dismissed as mere OOD |
| C-0039 (training-coverage gap / OOD) | Perturbed starts lie **outside** coverage (large nearest-neighbour distance), with **no** teacher labels at those starts — any later co-failure is OOD, not inherited brittleness |
| C-0040 (shared difficulty) | Coverage is irrelevant to C-0040; the check is uninformative for it (that is what Proposal 2's nominal-rescue arm is for) |

Because C-0043 proper and C-0039 predict *the same* behavioural and command overlap in Proposals 2–3, this records check is the single measurement that separates them [INFER]. If every hypothesis predicted the same records signature it would be worthless; C-0043-proper and C-0039 predict opposite coverage signatures, so it is not.

**4. Smallest setup.** Existing distillation data manifests, the LIBERO-Plus Robot-init cell definitions, and the teacher-checkpoint provenance record. No GPU, no rollouts, no board time.

**5. Known-answer sanity check.** (a) Reconstruct one cell's perturbed init from records and confirm it equals the benchmark's published perturbation for that cell key. (b) Plant a synthetic start 0.3 m outside any training sample — the distance metric must flag it as far. (c) A nominal start must score near-zero distance (in-coverage). (d) A planted duplicate cell key must invalidate the pair join.

**6. Estimated GPU-hours.** 0 (CPU only). Respects the ≤12 GPU-h/experiment cap trivially.

**7. What each outcome changes / next stage.**
- *Coverage present + labels exist:* C-0039 downgraded; C-0043-proper becomes the operative reading and Proposals 2–3 become tests of genuine test-time inheritance. → run Proposal 2/3, then S3 to sharpen the mechanism.
- *Coverage absent / no labels:* C-0039 elevated to the leading explanation; C-0043-proper can only survive with separate test-time teacher-brittleness evidence; Proposals 2–3 get reinterpreted as OOD comparisons. → S3 to rewrite C-0043 as two distinct sub-claims before spending GPU.
- *Fewer than ~20 verifiable pairs:* abort GPU work, record the gap, stay in S1.

---

## Proposal 2 — Teacher co-failure with a paired board-success contrast and a nominal-start rescue arm

**1. Target.** C-0043 (its registered prediction: the teacher fails the Robot-init cells the student also fails) and C-0040 (shared base-task difficulty confound).

**2. What is measured.** π0.5 teacher (float sim, native 5-action timing, zero simulated delay) and BCall (float sim) each run on all 30 Robot-init cells from **both** the perturbed start and the matched nominal start, 3 policy-noise seeds per cell per pose per model. Per-cell success/failure plus a first-missed-milestone flag (failure before object lift vs. after lift).

The key readout — **fixing Codex's objection that the rollout "can declare selective teacher failure without measuring teacher failure on cells where the student succeeded"** [OBS:prev/decision.yaml, codex round2] — is a *paired contrast*:

> teacher_selective_failure = (teacher perturbed-start failure rate on BCall's 10 board-failure cells) − (teacher perturbed-start failure rate on BCall's 20 board-success cells),

task-clustered bootstrap 95% interval. Selective inheritance requires this difference to be clearly positive, not merely a high absolute failure rate on the failure cells.

A second **fix to Codex's dependency objection**: the BCall nominal and perturbed sim arms are *self-contained in this experiment*, so the design no longer hinges on T01's (possibly-unfinished) paired-start panel. T01 owns the student within-scene pose comparison for C-0027, so I do **not** make it a primary metric here; the teacher-vs-student pose-penalty correlation is a *secondary* metric, computed against T01's panel only if it is already complete, and simply omitted otherwise. BCall's board failure/success labels come from the already-complete board run g339 (20/30) [OBS:context/latest_results.md, g339], not from T01.

**3. Predicted outcome under each competing hypothesis.**

| Hypothesis | teacher_selective_failure (perturbed) | teacher nominal-start failure rate | nominal-start rescue |
|---|---|---|---|
| C-0043 proper | **> 0**, CI lower bound > 0 (teacher fails *selectively* where student fails) | low (< 0.3) | restoring nominal start rescues both models on the same scenes |
| C-0040 (shared difficulty) | ≈ 0 (teacher fails board-success cells too) | **high (> 0.3–0.4)** | nominal start does **not** rescue — scenes are intrinsically hard |
| C-0039 / C-0044 (student-specific) | ≤ 0 (teacher **succeeds** where student fails) | low | teacher fine from either start; gap is on the student side |

The three columns give a genuine three-way separation; the nominal-rescue arm is what prevents C-0040 from masquerading as C-0043 on a single-run panel [INFER].

**4. Smallest setup.** 30 existing Robot-init cell keys; teacher perturbed arm reuses the already-planned g360 teacher simulation if complete (0 marginal GPU-h), else a fresh 30-cell × 3-seed teacher run; teacher nominal arm and both BCall sim arms are new but small (12M head + 9.5M encoder in float). No board time (Pi stays sequential; board not needed for a sim diagnostic).

**5. Known-answer sanity check.** (a) Plant 5 synthetic teacher-success / BCall-failure records; the join must recover exactly 5 discordant cells. (b) A known teacher-column permutation must shift the overlap count by the expected integer. (c) Teacher checkpoint hash confirmed against the distillation source before launch. (d) Teacher nominal success rate near the π0.5 aggregate of 89.5% on the full 210-cell Spatial panel [OBS:CHARTER.md §4] is a *warning, not a void* (30 cells is a small, unrepresentative subsample). (e) Each reset pair must differ only in robot start (same objects, lighting, instruction); non-isolated pairs are excluded.

**6. Estimated GPU-hours.** ≤ 8 (teacher perturbed: 0 marginal if g360 is done, else ~4; teacher nominal: ~4; BCall float sim arms: small, folded into the budget). Within the ≤12 GPU-h/experiment cap and the 500 GPU-h remaining [OBS:STATE.yaml].

**7. What each outcome changes / next stage.**
- *Selective contrast > 0, nominal failure rate low:* C-0043's first prediction supported behaviourally on this panel (causal inheritance still pending Proposal 1's label check); C-0040 weakened. → S3.
- *Teacher succeeds the board-failure cells (contrast ≤ 0):* C-0043's first prediction refuted here; gap localizes to the student/deployment side. → hand to T01 for C-0039/C-0044.
- *High nominal failure rate:* C-0040 strengthened. → T01.
- *Wide interval / <20 verifiable pairs:* no change, add seeds.

---

## Proposal 3 — Open-loop first-chunk command comparison (teacher vs. student), gated on a meaningful student error

**1. Target.** C-0043 at the first-action level, and C-0037 (opening-command under-correction from an unfamiliar start).

**2. What is measured.** Query π0.5 and BCall for their first 8-action chunk from identical verified reset frames of each of the 30 cells, perturbed and nominal, 3 fixed seeds, forward-pass only (no rollout). Primary readout per model: the **signed approach-heading error** (angle between the first-chunk planar heading and the direction to the target, positive = pointing toward the start-offset side, radians).

Two **fixes to Codex's two objections on this experiment** [OBS:prev/decision.yaml, codex round2]:
- *Objection "can declare shared under-correction without a meaningful student error":* the teacher–student sign-agreement metric is **only interpreted if BCall's own signed error magnitude has a bootstrap lower bound > 0.1 rad.** If BCall's first chunk is near-zero, the first-chunk mechanism is simply **absent** — reported as an informative null, not as spurious "agreement."
- *Objection "its sanity checks assume the teacher behaves as predicted":* the original void condition "teacher nominal error < 0.05 rad" presumed teacher accuracy and could reject a valid run. I replace it with a **scorer validation that does not touch the teacher**: inject a synthetic +0.1 m x-offset on a held-out nominal cell and require the estimator to return a positive signed error of the expected magnitude. Teacher nominal error becomes a *measured observation*, never a gate.

**3. Predicted outcome under each competing hypothesis** (conditional on BCall error > 0.1 rad, else null).

| Hypothesis | teacher signed error (perturbed) | BCall signed error | teacher–student sign agreement |
|---|---|---|---|
| C-0043 (shared first-action) | > 0.1 rad, CI lower > 0 | > 0.1 rad | > 0.6 |
| C-0037 (student opening error) | — | > 0.1 rad, CI lower > 0 (± elevated clipping) | — |
| C-0044 / C-0039 (student-specific) | ≈ 0 (target-directed) | > 0.1 rad | < 0.5 (chance) |
| Null (no first-chunk signature) | < 0.05 | < 0.05 | undefined / uninterpreted |

A documented caveat lowering this experiment's expected value: the P-MIX mechanism analysis found name-redirection failures occur in **later pre-close replanning, not the first chunk** — the decorrelated head started toward the named object but "later replans revert to the slot" (toward-named shares 0.32 → 0.22 → 0.19 → 0.24 across windows) [OBS:context/latest_results.md, g357]. By analogy, a near-zero first-chunk result on Robot-init is plausible [SPEC]; that would itself be informative (redirecting to later-stage probes) but is a lower-expected-information outcome, which is why this ranks third.

**4. Smallest setup.** The 30 cells' verified reset frames (perturbed and nominal) from Proposal 1's pair check; forward passes of float π0.5 and float BCall only.

**5. Known-answer sanity check.** (a) No-op replay: reproduce BCall's recorded factual command per cell to max element-wise |Δ| < 1e-5 (project discipline from g357/g361) [OBS:context/latest_results.md]. (b) Synthetic-offset scorer validation (above) — tests the axis convention, not the teacher. (c) Reset-pair isolation per Proposal 1.

**6. Estimated GPU-hours.** ≤ 1 (30 cells × 2 poses × 3 seeds × 2 models = 360 forward passes, dominated by π0.5 start-up). Within caps.

**7. What each outcome changes / next stage.**
- *Both errors > 0.1 and agreement > 0.6:* first-chunk under-correction is shared (behavioural, not causal); C-0037 confirmed open-loop. → S3 + Proposal 1's label check.
- *Teacher ≈ 0, BCall > 0.1:* first-chunk gap is student-specific. → T01.
- *Both near zero:* no first-chunk signature; C-0037 weakened at the first chunk; later stages (C-0038 clearance, C-0041 horizon) remain open. → S3 for later-stage hypotheses.

---

## Why the top proposal beats the others

The records check (Proposal 1) dominates on the stage's own metric — expected information gain per GPU-hour — for three reasons:

1. **It costs 0 GPU-h, so its information-per-GPU-h is unbounded**, while Proposals 2 and 3 cost up to ~8 and ~1 GPU-h respectively.
2. **It resolves the one fork that neither GPU experiment can.** C-0043 proper (teacher brittle, student copies) and C-0039 (no labels at perturbed starts → student merely OOD) predict *identical* success overlap (Proposal 2) and *identical* command overlap (Proposal 3) [OBS:knowledge/claims.jsonl, C-0043 notes; prev/synthesis.md §4a]. Only the label-coverage measurement distinguishes them. Running the rollouts first would buy an overlap number we could not interpret.
3. **It is a hard prerequisite for the other two.** Both depend on verified matched perturbed/nominal pairs and, for Proposal 3, on confirmed opposite-sided offsets — exactly the gaps Codex flagged as unresolved-fatal ("lacks verified matched repeats") [OBS:prev/decision.yaml]. Proposal 1 produces that verification as a by-product, so spending GPU before it risks wasted compute on unverifiable pairs.

Between the two GPU experiments, Proposal 2 ranks above Proposal 3 because it tests C-0043's *registered* prediction directly and discriminates the C-0040 difficulty confound via the nominal-rescue arm, whereas Proposal 3 is narrower (first action only), is contingent on BCall showing a meaningful first-chunk error, and is undercut by the prior evidence that the operative failure is in later replanning, not the opening chunk [OBS:context/latest_results.md, g357].

---

## Parking lot

- A board-measured teacher-vs-student head-to-head on Robot-init is out of near-term scope: π0.5 is a server/remote model and the CHARTER keeps the Pi sequential and install-free [OBS:CHARTER.md §3,§5]; teacher evidence here stays in sim, consistent with the Q-Pi40 teacher reference being a sim run [OBS:context/selection_line_queue.md, g360 card].

---

A note on the literature prior: the ledger's LIBERO-Plus robustness reference (arXiv:2510.13626) was verified in a *prior* session, not this one, and its reported ~95%→<30% range covers combined camera-and-robot-start sensitivity across many VLAs, not a Robot-init-only bound on our 30 cells [OBS:knowledge/literature/matrix.csv]. I therefore use it only as motivation for why a teacher might also be brittle, and keep it out of every decision rule above — I did not re-locate it this session, so I make no fresh citation of it.