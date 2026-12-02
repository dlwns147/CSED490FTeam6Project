I've now verified the key external claim. The citation Candidate A relies on — **arXiv:2510.13626, "LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models"** — is real, the title matches exactly, and it genuinely reports that camera viewpoints and robot initial states are the factors causing extreme sensitivity (≈95% → <30%) across exactly seven perturbation families. So A's linchpin citation is accurate, not fabricated or misattributed. Candidate B uses no external citations. I have everything I need to write the review.

---

# Phase B — Blind review of candidates A and B (Stage S3, target C-0027: "Robot-init is the weakest observed board family")

## Summary
Both candidates do the S3 job honestly: each generates mechanistically-distinct hypotheses for why the perturbed-initial-robot-pose ("Robot-init") family is the deployed 12M policy's weakest LIBERO-Plus Spatial family (board 20/30, float sim 19/30, 216M TurboVLA 18/30), each includes "boring" explanations (task difficulty, variance), each builds a discrimination table, and each names a highest-value-per-GPU-hour measurement. I found **no fatal flaws and no fabricated or misattributed evidence in either** — A's one external citation checks out and B uses only in-bundle observations. They differ in emphasis: **A is broader and more cost-efficient** (six hypotheses that cover every alternative C-0027 itself names, a zero-GPU first measurement that moves four hypotheses at once, and a correct demonstration that the "small/quantized model" explanation is already dead in the existing data), while **B is tighter and cleaner on the central causal question** (a within-scene nominal-vs-perturbed-start counterfactual) and contributes a real implementation caveat (reset states may not be faithfully reconstructable) and one mechanism A lacks (arm-posture/joint-limit execution failure). I prefer A for the project's next step, but several of B's items must survive into synthesis.

---

## Candidate A

### 1. Fatal flaws
None. The six hypotheses invoke genuinely different causal mechanisms (training-init coverage gap, intrinsic task difficulty, teacher ceiling, horizon/open-loop artifact, single-run variance, model capacity/precision), the discrimination logic is sound, and no architecture/method change is proposed (S3-compliant).

### 2. Evidence problems
None material. I specifically checked A's only external citation because it is **not** in the verified `refs.jsonl` ledger and A's whole prior-setting ("shift mass toward the real-and-shared hypotheses H1/H3, away from the our-model-specific H6") rests on it. It is correct: arXiv:2510.13626 is titled exactly "LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models," studies exactly the seven families named, and does report ~95%→<30% collapse with camera and robot-init as the extreme-sensitivity factors. A also behaved exactly as the fabrication rule wants on a second point: it explicitly labels the "graded joint-angle magnitudes in a 0.1–0.5 range" as an *unverified recollection*, declines to cite it, and designs M1 so it does not depend on it.
- Minor accuracy caveat (not an evidence error, a framing one): A leans on "robot-init is weak for the 18× larger TurboVLA too (18/30)" to argue the weakness is cross-model. That is true in absolute terms, but Turbo's *weakest* family is actually Camera (17/30), not Robot-init (18/30) — so "weakest family = Robot-init" is specific to the BCall head. A's cross-model claim is defensible via the LIBERO-Plus paper but overstates what the in-house Turbo numbers alone show.

### 3. Fixable weaknesses
- **M1's discriminative claim against H6 is softer than stated.** A's table marks the init-distance dose–response (M1) as "Flat" under H6 (capacity/int8). But a capacity-limited model can also fail more on inputs farther from its training support, so M1 alone does not cleanly separate H1 (data-coverage OOD) from H6-capacity. A's *actual* separator for H1-vs-H6 is the already-collected fact that the 216M Turbo is *worse*, not better — which is valid — but the table should not imply M1 does that work.
- **"Distance to the training-init distribution" is under-operationalized.** A does not say how the distance is computed (per-joint, Mahalanobis, nearest-neighbor to the distillation init set) or confirm the distillation/BC init poses are actually available to characterize that distribution. The fallback ("correlate the benchmark's logged per-cell perturbation magnitude with success") is the more robust framing and should be promoted to primary.
- **Does not flag the reset-reconstruction risk** that B raises and that the ledger documents (P-REACH recorded 1–3 cm init-pose drift between nominally-matched runs). M1 only needs the *recorded* perturbed pose, so it is less exposed than B's counterfactual, but A should still note the risk for M2/M3.

### 4. Unique value (must survive synthesis)
- The **teacher-ceiling hypothesis (H3)** and its measurement **M3** (run π0.5 on the exact 30 Robot-init cells in sim): this is the only hypothesis in either candidate that addresses the "distillation source itself fails" mechanism, and it is the one hypothesis A cannot close from existing data. B omits it entirely.
- The **capacity/quantization hypothesis (H6) closed with data already in hand**: Turbo-216M worse (18<20) refutes the capacity sub-mechanism; board 20 ≥ sim 19 refutes the int8-precision sub-mechanism. This pre-empts the PI's obvious "is it just our small/quantized model?" question — valuable and correct.
- The **zero-GPU bundle framing** (M1 init-distance + M2 cross-family base-task overlap + M4 per-family failure-mode/length split), which extracts most of the discriminating signal from the completed g338/g339 panels before spending any compute — directly serving the "information gain per unit cost" directive.
- Correct **thread-coordination notes**: M5 overlaps Codex's open C-0028 (do per-cell board/sim disagreements recur); M3 is a *different* panel from C-0026 (teacher/216M on crossed-Object cells), so it does not duplicate that work.

### 5. Clarity
Strong: leads with a summary, defines "Robot-init cell / base task / training-init distribution / first chunk" up front, carries units and baselines, and states uncertainty plainly. The main readability cost is length and the slightly over-strong "M1 moves four hypotheses at once" headline (see fixable weakness above).

---

## Candidate B

### 1. Fatal flaws
None. The five hypotheses (familiar-start under-correction, arm-posture/clearance limit, horizon exhaustion, intrinsic scene difficulty, single-run variance) are mechanistically distinct, include boring explanations, and the proposed within-scene paired counterfactual is a valid and clean causal test. No method/architecture change proposed.

### 2. Evidence problems
None. B uses only in-bundle observations and tags them correctly: BCall 20 / sim 19 / Turbo 18 on Robot-init and Turbo's lower Camera 17/30 (latest_results.md); 33 of 38 board failures after-lift (selection_line_queue.md); the Language-panel repeat 22→24 as evidence that run-to-run variance is non-trivial (latest_results.md, E-0017); and the documented centimetre-scale init-pose drift between matched runs (selection_line_queue.md, P-REACH). All verified against the files. No citations, so no fabrication risk.

### 3. Fixable weaknesses
- **Incomplete relative to C-0027's own enumerated alternatives.** C-0027 explicitly lists "sensitivity to initial-pose shift versus shared task difficulty, **capacity, distillation or quantization**." B covers init-shift (three variants), task difficulty, and variance — but has **no teacher/distillation-source hypothesis, no capacity hypothesis, and no quantization hypothesis**. The teacher-ceiling omission is the most consequential: it is a substantive, mechanistically-distinct explanation (the student inherits a ceiling the teacher cannot beat) that cannot be read off existing data. B should also have noted that the Turbo-216M and board≥sim numbers already bear on capacity/quantization rather than leaving them unaddressed.
- **The headline measurement costs compute where A gets a proxy for free.** B's 180-episode (30 scenes × 2 poses × 3 draws) within-scene counterfactual is the gold-standard separator of init-effect from scene difficulty, but A's M2 (cross-family base-task overlap) extracts a correlational version of the same contrast from the already-collected 210-cell logs at zero GPU. Under the "information-gain-per-cost" directive, B's proposal should be positioned as the *decisive confirmation after* the free analysis, not as the first thing to run.
- **The teacher comparison inside C-0031 is orphaned.** C-0031's distinguishing prediction invokes "the student under-corrects more than a successful π0.5 teacher," but B's proposed measurement is frozen-float-BCall only and never runs the teacher — so that prediction has no test in B's plan.
- **Pre-assigns ledger IDs (C-0031…C-0035) to not-yet-existing hypotheses.** next_free_claim_id is C-0031, so these are plausible, but presenting hypotheses as if they were already-logged claims can confuse an outside reader; A's neutral H1–H6 labeling is cleaner for a generation stage.

### 4. Unique value (must survive synthesis)
- The **within-scene nominal-vs-perturbed-start counterfactual** (hold scene, instruction, object poses, policy-noise draw and timing fixed; change only the start) — the cleanest single way to separate "init perturbation causes the failure" from "these scenes are just hard," which A only approximates correlationally.
- The **arm-posture / joint-limit mechanism (C-0032)** and its **"issued command vs. realized approach" measurement**: the case where the policy commands correctly but the arm physically cannot execute (reduced clearance / near a joint limit). A has no clean equivalent — A's measurements are all outcome/distance/overlap/failure-mode based, none inspect command-vs-realized motion.
- The **reset-reconstruction caveat**: "a matching reset identifier alone is insufficient" because the project has seen centimetre-scale init drift between matched runs. This is a real precondition check that affects *both* candidates' proposals and should gate any paired-start analysis.

### 5. Clarity
Clear and concise prose with well-structured tables; each hypothesis is explained and each measurement concretely operationalized (restore both poses, 3 draws, classify into no-lift / lift-no-place / placement). The main clarity cost is the ledger-ID pre-assignment noted above.

---

## Head-to-head
A is more useful for the immediate next step on three counts: it covers **every** alternative C-0027 itself names (including the teacher-ceiling and capacity/quantization mechanisms B omits), its highest-value measurement is **zero-GPU** (retrospective analysis of the completed g338/g339 panels) in line with the information-per-cost directive, and it correctly shows the "small/quantized model" explanation is already refuted by data in hand. Its one external citation — the linchpin for its prior-setting — is verified accurate. B is the better *single causal probe* (the within-scene counterfactual) and uniquely contributes the arm-posture mechanism and the reset-reconstruction caveat, all of which should be grafted into the synthesis. The decisive gap is B's missing teacher/distillation hypothesis: it is exactly the one hypothesis that needs fresh compute, so B leaves no path to it.

```verdict
preferred: A        # A | B | tie
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```

---

*Citation verification sources (for A's arXiv:2510.13626, not previously in `refs.jsonl`):*
- [arXiv abstract — LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models](https://arxiv.org/abs/2510.13626)
- [Hugging Face paper page](https://huggingface.co/papers/2510.13626)