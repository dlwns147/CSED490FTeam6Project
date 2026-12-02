I now have everything I need: the target claim, the full project history on the instruction-grounding line, and the LIBERO-Plus benchmark definition (arXiv:2510.13626, verified this session — seven perturbation families including "robot initial states"; across VLAs, camera and robot-init are the factors with *extreme* sensitivity, 95%→<30%). I'll write the S3 output to stdout.

---

# Stage S3 — Competing hypotheses for C-0027 (Robot-init is the weakest observed board family)

## Summary
The target is C-0027: on the 210-cell fresh LIBERO-Plus Spatial board panel (30 cells per perturbation family, one run per cell), the perturbed-initial-robot-pose ("Robot-init") family is the weakest observed for the deployed 12M int8 BCall head (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it [OBS:context/selection_line_queue.md][OBS:context/latest_results.md]. I generate six mechanistically distinct explanations and a discrimination table. My main conclusion for the PI: **most of the discriminating evidence is already sitting in the data we have collected** — the single highest-value next measurement is a zero-GPU retrospective analysis of the existing panel (does failure rise with how far the perturbed start is from the training start distribution?), which simultaneously tests the one hypothesis that has a research payoff (genuine initial-pose sensitivity) and is predicted *flat* by three of the "nuisance" hypotheses. Two other near-free analyses of the same logs, plus one cheap sim run of the teacher, close out the rest. Confidence: the hypotheses are solid; which one dominates is genuinely unknown and is what the measurements decide. I did **not** propose any architecture or method change (out of scope for S3).

**Context external to the project (located and title-verified this session):** LIBERO-Plus reports that across VLA models the factors producing *extreme* sensitivity are camera viewpoints and robot initial states, with success dropping from ~95% to below 30% [FACT:arXiv:2510.13626]. That Robot-init is a weak family is therefore a documented, general VLA phenomenon, not obviously a quirk of our distilled edge head — which shifts prior mass toward the "real and shared" hypotheses (H1, H3) and away from the "our-model-specific degradation" hypothesis (H6).

I checked `knowledge/graveyard.jsonl`: no graveyard entry concerns the Robot-init family or initial-pose sensitivity, so nothing here re-proposes a killed idea.

---

## The six hypotheses

Notation used throughout: "Robot-init cell" = one LIBERO-Plus Spatial task instance whose *only* perturbation is a change to the robot arm's initial joint configuration (q_pos); "base task" = the underlying LIBERO-Spatial task before any perturbation; "training-init distribution" = the set of starting robot poses the 12M head's distillation/BC data actually covered; "first chunk" = the first open-loop action block (≈8–16 actions) the policy emits before it can replan.

### H1 — Initial-state extrapolation (the perturbed start is outside the student's training-init coverage)
1. **Mechanism.** The perturbed starting joint configurations fall outside the narrow initial-pose distribution covered by the distillation/BC data, so the policy's first action chunk is computed from an input it never trained on; the early motion is miscalibrated and the error compounds over the episode. This is a *data-coverage* shift at t=0, not a model-size or precision problem.
2. **Unique prediction.** Within the Robot-init family, failure probability rises monotonically with the distance of the perturbed init from the training-init distribution (a dose–response in init-distance), and the failing Robot-init cells are *not* the same base tasks that fail under the other six families. No other hypothesis predicts a *graded* init-distance signature.
3. **Falsified by.** No monotone relationship between init-distance and failure, *and* Robot-init failures coincide with the cross-family "generally hard" tasks.
4. **Existing evidence.** For: robot-init is a top sensitivity factor across VLAs generally [FACT:arXiv:2510.13626]; the 18× larger TurboVLA is also weak here (18/30) [OBS:context/latest_results.md], consistent with a coverage problem that scale alone does not fix. Against: none direct yet. The underlying prediction is already written into C-0027's own `predictions` field [OBS:context/selection_line_queue.md].
5. **Prior plausibility: high.** It matches a documented, cross-model VLA vulnerability and the project's own framing; it is the only live hypothesis with a clear research payoff.
6. **Solution space if true.** Opens a *training-init-coverage* direction (widen the start distribution the head is distilled on, or normalize the start at inference) — do not design here.

### H2 — Shared base-task difficulty (the family oversamples intrinsically hard tasks) [boring / confound]
1. **Mechanism.** The 30 Robot-init cells happen to sample base tasks that are intrinsically hard; the low family score reflects task difficulty, and the init perturbation is incidental. There is no distinct init boundary.
2. **Unique prediction.** The base tasks that fail under Robot-init are the *same* ones that fail under the other six families (high cross-family failure overlap), and the family effect disappears once you condition on base task.
3. **Falsified by.** Robot-init's failing cells are largely disjoint from the cross-family hard set, or the family deficit survives conditioning on base task.
4. **Existing evidence.** For: C-0027 explicitly lists "shared task difficulty" as an unresolved alternative [OBS:context/selection_line_queue.md]; a single sample of 30 cells can easily over-represent hard tasks. Against: Robot-init is weak on *both* board (20) and sim (19) and for a different architecture (Turbo 18) [OBS:context/selection_line_queue.md][OBS:context/latest_results.md] — reproducibility across systems is mild evidence it is not a pure sampling fluke, though a shared hard-task set would also reproduce.
5. **Prior plausibility: med.** A very natural confound for a 30-cell, single-run family; the raw gap to the next family (20 vs 22) is small.
6. **Solution space if true.** Opens *nothing new about init*; the correct action is to de-prioritize this thread and spend GPU-hours elsewhere.

### H3 — Teacher-inherited failure (the supervision source itself fails under init shift)
1. **Mechanism.** The π0.5 teacher that produced the distillation targets itself fails under initial-pose perturbation, so the student inherits a ceiling it cannot beat. The deficit is upstream of the student (distinct from H1, where the teacher is fine but the *student's* training-init coverage is the gap).
2. **Unique prediction.** The full-size π0.5 teacher, run on the exact 30 Robot-init cells at native settings with zero delay in sim, scores low — comparable to the student — rather than succeeding where the student fails.
3. **Falsified by.** The teacher succeeds on the Robot-init cells where the student fails (teacher handles init shift) → the gap is student/distillation-side (supports H1), not a teacher ceiling.
4. **Existing evidence.** For: LIBERO-Plus shows even strong models collapse to <30% under these factors [FACT:arXiv:2510.13626], suggesting a shared/upstream ceiling. Against: the teacher is simply unmeasured on our cells (the same gap C-0026 names for the crossed-Object panel) [OBS:context/selection_line_queue.md].
5. **Prior plausibility: med–high.** The benchmark's cross-model collapse makes an upstream ceiling plausible, but our teacher's behavior on *these* cells is unknown.
6. **Solution space if true.** Closes the "out-distill the teacher on init" route and opens a teacher-free init-augmentation or alternative-supervisor direction — do not design here.

### H4 — Fixed-horizon / early-open-loop execution artifact [boring / evaluation artifact]
1. **Mechanism.** Perturbed starts place the gripper farther from the workspace (or near a joint limit), so on-track episodes simply need more steps than the fixed horizon allows and time out; and/or the first open-loop chunk from a surprising start executes a clipped, stereotyped motion that wastes the opening before the first replan. The "failure" is a timing/evaluation artifact, not a grounding or control deficit.
2. **Unique prediction.** Robot-init failures are disproportionately *timeouts / no decisive early progress*, and *successful* Robot-init episodes are systematically longer (more control steps, and/or more first-chunk action-clipping) than successes in the other families. No other hypothesis predicts a shift in the *failure-mode mix and success-episode length* specific to this family.
3. **Falsified by.** Robot-init shows the same failure-mode mix (mostly after-lift manipulation failures) and comparable success-episode lengths as the other families.
4. **Existing evidence.** For: aggregate board failures are 38 (5 no-lift, 33 after-lift) but the *per-family* split is not yet done [OBS:context/selection_line_queue.md]; TurboVLA's wins come "despite acting open-loop for long stretches" (mean delay 25 control steps) and its failures are mostly no-lift (21/44) [OBS:context/latest_results.md], hinting that opening-phase and open-loop effects matter under perturbation. Against: none yet.
5. **Prior plausibility: med.** Horizon/clipping artifacts are common in perturbed-start evaluations and this is cheap to check; but a pure horizon artifact would likely hurt every family that moves the start, not Robot-init alone.
6. **Solution space if true.** Opens *no research direction* — the fix is to report time-normalized success or adjust the eval horizon; the "problem" largely dissolves.

### H5 — Single-run ranking variance (Robot-init is not reliably the weakest) [boring / variance]
1. **Mechanism.** With one run per cell, 20/30 for Robot-init versus 22–25/30 for its neighbors is within binomial noise; "weakest family" is a ranking artifact of a noisy 30-cell single-run estimate.
2. **Unique prediction.** Repeated runs on the 30 Robot-init cells regress the family mean toward the panel mean and the family *ranking* is unstable; per-cell board/sim concordance on Robot-init is no higher than within-system run-to-run concordance. Only H5 predicts the ranking itself is not reproducible.
3. **Falsified by.** Repeated runs reproduce Robot-init as the lowest family with a gap outside run-to-run variance.
4. **Existing evidence.** For: single runs per cell, and 28/210 board–sim per-cell disagreements under single runs (the concern C-0028 raises) show run-level noise is non-trivial [OBS:context/selection_line_queue.md]; the binomial standard error at 20/30 is ≈ ±2.6 cells [INFER]. Against: Robot-init is weak on board, sim, *and* for Turbo, and the gap to the strongest family (Light 29/30) is far outside noise [OBS:context/selection_line_queue.md] — so variance cannot be the *whole* story, only possibly the fine ranking against adjacent families.
5. **Prior plausibility: med.** Real for the exact rank among adjacent families; weak as an explanation for the family being low at all.
6. **Solution space if true.** Opens nothing; the observation (as a *distinct weakest family*) dissolves and the thread should close.

### H6 — Model-side degradation: 12M capacity or int8 precision on the widened init distribution
1. **Mechanism.** The deployed student fails specifically on the broader input distribution that init perturbation creates, because its 12M head lacks capacity to cover it and/or int8 quantization loses precision on these inputs. Distinct from H1 in that it blames the *model*, not the *training data coverage*.
2. **Unique prediction.** Capacity sub-mechanism: a much larger model (TurboVLA 216M; π0.5) should do markedly *better* on Robot-init. Precision sub-mechanism: the int8 board should do *worse* than float sim on Robot-init specifically.
3. **Falsified by.** Already largely falsified: TurboVLA 216M scores 18/30 — *worse*, not better [OBS:context/latest_results.md] — and board 20 ≥ float sim 19 on Robot-init [OBS:context/selection_line_queue.md], so quantization is not costing points here.
4. **Existing evidence.** Against (both sub-mechanisms): the two numbers above. For: none.
5. **Prior plausibility: low.** Both sub-mechanisms are contradicted by data already in hand; included because it is the natural "is it just our small/quantized model?" question the PI will ask, and the data answer it cleanly.
6. **Solution space if true.** Would open scaling or re-quantization work — but since the existing numbers argue against it, expected value is low.

---

## Discrimination table

Rows = hypotheses. Columns = candidate measurements. Cell = predicted outcome if that row's hypothesis is the true cause. Measurements:

- **M1 — Init-distance dose–response (≈0 GPU, existing logs + saved init states):** regress per-cell success on the distance of each Robot-init cell's perturbed start from the training-init distribution (or on the benchmark's logged perturbation magnitude, if exposed).
- **M2 — Cross-family base-task overlap (≈0 GPU, existing 210-cell board+sim logs):** do the base tasks failing under Robot-init coincide with those failing under the other six families?
- **M3 — π0.5 teacher on the 30 Robot-init cells (sim, remote teacher, no training; 0 board-hours):** does the teacher fail where the student fails?
- **M4 — Per-family failure-mode + success-length split (≈0 GPU, existing logs):** timeout / no-lift / after-lift mix and success-episode length for Robot-init vs the other families.
- **M5 — Repeat multi-seed runs on Robot-init + one control family (sim):** is the family ranking stable?

| Hypothesis | M1 init-distance dose–response | M2 cross-family task overlap | M3 teacher on Robot-init | M4 failure-mode / length | M5 repeated-run stability |
|---|---|---|---|---|---|
| **H1 init-OOD coverage** | **Rises monotonically with init-distance** | **Low** overlap (init-specific) | Teacher **succeeds** (≫ student) | Early/approach failures; large first-chunk deviation | Stable low; per-cell failures recur |
| **H2 shared difficulty** | Flat in init-distance | **High** overlap (same hard tasks) | Teacher **fails on the same tasks** | Same mix as other families | Stable low (task-driven) |
| **H3 teacher ceiling** | Flat w.r.t. *student* coverage | Low (can be init-specific) | Teacher **fails** on Robot-init | Approach failures mirroring the teacher | Stable low |
| **H4 horizon/open-loop artifact** | May rise (far start → more steps → timeout) | Tracks long-trajectory tasks, not cross-family hard | Teacher also "fails" but by **timeout** | **Timeouts dominate; successes longer** (unique) | Stable low |
| **H5 single-run variance** | Flat (noise has no init structure) | Moderate, **unstable** across runs | Teacher ≈ panel average, not distinctly low | Same mix as other families | **Ranking unstable; mean regresses** (unique) |
| **H6 capacity / int8** | Flat | Mixed (capacity→ generally hard tasks; quant→ low) | Teacher **succeeds** (big, float) | No distinctive mode | Stable low |

Reading the table: **M3 is the only column that separates H3 from H1/H6** (teacher fails vs succeeds). **M4 is the only column that uniquely isolates H4** (failure-mode/length shift). **M5 is the only column that uniquely isolates H5** (ranking instability). **M1 is the only column giving H1 a *positive* signature** while being predicted *flat* by H2, H5 and H6. **M2 is the cleanest single separator of H2 (high overlap) from the init-specific hypotheses (low overlap).** Note H1 and H6 make the *same* M3 prediction (teacher succeeds); they are instead separated for free by the already-collected TurboVLA-216M number (H6-capacity predicts the 216M model should beat the 12M head on Robot-init; it does not — 18 vs 20) and by board ≥ sim (H6-quant predicts the reverse).

---

## Single measurement with the highest discriminative power per GPU-hour

**Run M1 — the init-distance-vs-outcome analysis on the already-collected 210-cell panel — at ≈0 additional GPU-hours.** Justification:

- **It is essentially free.** It reuses the completed board (g339) and float-sim (g338) Robot-init results and the saved per-cell perturbed initial poses; computing each cell's distance to the training-init distribution (or, if the benchmark logs the per-cell perturbation magnitude, correlating that magnitude with success) is CPU-only. Under the directive to optimize information gain per GPU-hour, a zero-GPU measurement with real discriminative content dominates.
- **It tests the one hypothesis that carries a research payoff (H1) with a *positive* signature**, and that same signature is predicted *flat* by H2, H5 and H6 — so one free analysis moves four hypotheses at once. A clear init-distance dose–response would confirm the init-shift boundary and knock out the "shared difficulty / noise / small-model" explanations; a flat result would refute H1 and redirect the thread toward difficulty or artifact explanations.
- **Its one ambiguity is removed by a co-free companion.** M1 cannot by itself separate H1 from H4 (a far start can fail via genuine OOD *or* via needing more steps than the horizon). But M4 (the per-family failure-mode/length split) is also ≈0 GPU and resolves exactly that: if the init-distance effect runs through *timeouts and longer successes*, it is H4; if through *early approach errors*, it is H1.

**Recommended ≈0-GPU bundle, in priority order (all on existing data):** M1 (init-distance dose–response) + M2 (cross-family base-task overlap) + M4 (failure-mode/length split). Together these resolve H1 vs H2 vs H4 vs H5 vs H6 without touching the board or a GPU. The **only** hypothesis that then still needs fresh compute is **H3**, decided by **M3** — a single π0.5-teacher sim pass on the 30 Robot-init cells (no board time, no training), which is also the cheapest *new-compute* measurement and reuses the teacher-reference infrastructure already planned for the crossed-Object line (g360).

---

## Notes for coordination and scope
- **Thread interactions (shared ledger).** M5 (repeated-run stability) and the board/sim per-cell concordance overlap Codex's open question C-0028 (whether the 28/210 per-cell board–sim disagreements recur); if M5 is pursued I would read and extend C-0028's result rather than re-run it. M3 (teacher on Robot-init) is a *different panel* from C-0026 (teacher/216M on the crossed-Object cells), so it does not duplicate that work, but it can share the same remote-teacher harness. These are flagged, not acted on, per S3.
- **Scope.** All six hypotheses stay inside CHARTER scope (on-board policy behavior, proper baselines, distillation). No architecture or method changes are proposed, as S3 requires.
- **Parking lot (out of scope, noted only):** the opening-phase open-loop effect suggested by TurboVLA's 25-step delay (H4's second sub-mechanism) touches the deadline/async line already closed in the graveyard (G-0001/G-0002); it is not revived here and would need its own revive condition.

### Refs (located and title-verified this session)
```refs
- id: arXiv:2510.13626
  title: "LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models"
  verified: true
  used_for: "Defines the seven LIBERO-Plus perturbation families including robot initial states; reports that camera viewpoints and robot initial states are the factors to which VLAs show extreme sensitivity (success ~95% -> <30%)."
```
(The claim that the Robot-init perturbation uses graded joint-angle magnitudes in a fixed 0.1–0.5 range is an unverified recollection from a secondary search summary; I could not confirm it in the abstract or repository, so it is not relied upon and not placed in the refs block. M1 is designed to work from the saved per-cell init poses regardless of whether the magnitudes are discretely graded.)