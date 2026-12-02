Verified. Now I have everything I need. I did not write any files (S1 output is Markdown to stdout only). Here is my S1 diagnosis for thread T03.

---

# S1 — Diagnose · Thread T03 · claim C-0036 ("record mismatches inflate command-selection errors")

## Summary
C-0036 asks whether some of the apparent errors made by our off-board **instruction canonicalizers** — text models that map a paraphrased command to one of 10 fixed candidate commands before the policy runs — are not genuine model mistakes but bookkeeping faults in how E-0018 stored and scored them (a wrong intended-command "key", a wrong candidate-index mapping, or a mangled saved-prediction string). This is a measurement-validity audit, not a method, and it is essentially **free**: the whole line runs off-board on existing files at ~0 GPU-hours and **0 board-hours**, so it never competes for the single Pi. I propose three diagnostics, all under the 12-GPU-h per-experiment cap [OBS:CHARTER.md §5]. The top one, **P-REC**, is the only one that can both *support and refute* C-0036 and should run first; the other two catch a distinct failure mode and triage the audit but cannot settle the central question alone.

**Scope/graveyard check.** C-0036 is T03's own claim; the sibling mechanism hypotheses C-0031–C-0035 (scene-dependence, embedding scoring, lexical mismatch, role confusion, omitted detail) belong to T02, so I do not touch them except to note cross-thread impact [OBS:STATE.yaml]. None of the graveyard entries G-0001–G-0014 concern the canonicalizer scoring pipeline, so nothing here is a re-proposal [OBS:knowledge/graveyard.jsonl].

**Why this matters now.** The reported selector accuracies — bge-base-en-v1.5 0.79 [0.66, 0.90], Qwen2.5-7B-Instruct as a constrained chooser 0.72, all-MiniLM-L6-v2 0.63, gte-Qwen2-7B-instruct 0.38, all against a 0.95 board-eligibility bar on 360 held-out variants — are the evidence base for C-0029 (the paraphrase-identifiability problem) and gate every downstream explanation T02 is pursuing [OBS:context/latest_results.md]. Auditing test records before trusting an error rate is established practice, not novelty: label/record errors are pervasive in benchmark test sets and systematically *understate* model accuracy [FACT:arXiv:2103.14749][FACT:arXiv:2410.18889]. If even a handful of our ~76 bge-base errors are record artifacts, every mechanism hypothesis downstream is being fit to partly-fictional errors. Clearing that question for ~0 GPU-h is the highest information-gain-per-cost move available to this thread [INFER].

---

## Proposal 1 — P-REC (top): blind independent reconstruction + re-score of E-0018's records

**1. Target.** C-0036 (directly; both prediction and falsifier). Secondary bearing on C-0029 and, through it, T02's C-0031–C-0035.

**2. What is measured.** For each audited item, a *second, independent implementation* (not sharing `rt_gate/analysis/p_canon.py`'s code path [OBS:context/latest_results.md]) reconstructs three records and compares them to what E-0018 stored and scored:
- **(a) source command / key** — the intended canonical command, rebuilt from the LIBERO-Plus Spatial benchmark's own variant → base-task → canonical-command metadata, versus the stored key in the split file;
- **(b) candidate set + index mapping** — the 10 candidate command strings and the index→string map, versus the list/indices `p_canon.py` presented and scored;
- **(c) saved prediction + match rule** — the stored prediction string and the equality test used to call it correct/incorrect, re-derived under exact and whitespace/case/Unicode-NFC-normalized matching.

Primary metric: **number of audited items with ≥1 reconstructed discrepancy**, and among them the **number whose per-item verdict flips** (error→correct or correct→error) once corrected, plus the **corrected per-selector exact-command accuracy** versus the reported value.

**3. Predicted outcome under each competing hypothesis.**

| Measured quantity | If C-0036 true (records inflate errors) | If C-0036 false (errors are genuine) |
|---|---|---|
| Items with ≥1 key/mapping/prediction discrepancy | ≥ 1 | 0 |
| Audited errors whose corrected verdict flips to *correct* | ≥ 1 | 0 |
| Corrected vs. reported per-selector accuracy | changes (rises if errors were inflated) | identical to reported |

The two columns differ, so the experiment is not vacuous [INFER]. (A discrepancy that flips a *correct* item to *error* — a wrong prediction scored right because the key was also wrong — is the opposite direction but is still a C-0036-type record fault and is recorded.)

**4. Smallest setup.** CPU-only reconstruction over existing E-0018 outputs. Primary audit set (highest consequence, smallest size): **all 30 board-panel items** (they drive the "panel X/30" numbers and the deployment-eligibility decision [OBS:context/latest_results.md]) **+ all held-out errors of the selected deployable selector bge-base** (≈ 0.21 × 360 ≈ 76 items [INFER]) **+ 30 randomly drawn bge-base *correct* items as a control** (to estimate the base rate of record faults and catch two-wrongs-cancel cases). Extension if the primary set shows any discrepancy: the **error union across all four selectors** (~250 of 360 [INFER]) and E-0017's 30 off-board MiniLM retrieval records (23/30; 1/8 on wrong retrievals [OBS:context/latest_results.md]). No board use; no model fitting.

**5. Known-answer sanity check.** On a copy of the records, plant synthetic faults — swap one candidate index, alter one key, append whitespace/change case on one prediction string — and confirm the reconstruction flags **exactly** the planted items (no false positives on untouched items) and that a hand-verified clean item round-trips identically. This is the template's "plant a synthetic effect and check the pipeline detects it" [OBS:experiment_template/prereg.md].

**6. Estimated GPU-hours.** ~**0 GPU-h** for reconstruction and re-scoring of saved predictions (pure CPU). Optional confirmatory re-run of the four selectors from source to reproduce predictions: the two small encoders (bge-base, all-MiniLM) are seconds on CPU; the two 7B models (Qwen2.5-7B, gte-Qwen2-7B) on ≤ 390 short prompts ≈ **≤ 0.5 GPU-h total**. **0 board-hours.** Well under the 12-GPU-h cap [OBS:CHARTER.md §5].

**7. What each outcome changes.**
- **≥ 1 discrepancy that flips ≥ 1 verdict:** C-0036 moves `hypothesized → observed`, and `supported` if the audit passes (an audited experiment is required evidence [OBS:knowledge/SCHEMA.md]). Spawn C-0037 ("N of the reported E-0018 errors were record artifacts; corrected bge-base accuracy = Y"). The corrected accuracies feed back into C-0029 and re-base T02's error set. Next stage: **S2** (re-scope the identifiability problem on cleaned numbers) or hand the cleaned set to T02's S1; escalate only in the unlikely event a correction moves a selector across the 0.95 bar.
- **Exact reproduction, no discrepancy on any checked case:** C-0036 moves `hypothesized → refuted` (the `falsified_by` condition is met verbatim [OBS:knowledge/claims.jsonl]). This *strengthens* the attribution of the selector errors to genuine model/benchmark effects, clearing the ground for T02's C-0031–C-0035. Next stage: **T03 merges back / closes**; T02 proceeds.

---

## Proposal 2 — P-INV: invariance re-score (should-be-no-op transforms)

**1. Target.** C-0036, specifically its **candidate-identifier (b)** and **saved-prediction (c)** sub-causes — the scoring-pipeline faults, as opposed to the source-key label fault.

**2. What is measured.** Apply transforms that must not change a correctly-scored verdict and count verdict flips:
- re-present the 10 candidates in a **shuffled order**, tracking the key by content not index, and re-score (a flip exposes an index→string mapping bug, especially for the LLM constrained chooser whose output is an index [INFER]);
- re-score saved predictions under **exact vs. normalized** string equality (a flip exposes a prediction-string match bug);
- **re-run** each selector from the raw source and compare its argmax candidate to the stored prediction (a mismatch exposes a saved-prediction bug).

**3. Prediction table.**

| Measured | If a scoring/mapping fault exists (a C-0036 mechanism) | If the scoring path is sound |
|---|---|---|
| Verdict flips under candidate reordering | ≥ 1 | 0 |
| Verdict flips under prediction-string normalization | ≥ 1 | 0 |
| Stored prediction ≠ re-run argmax from source | ≥ 1 | 0 |

**4. Smallest setup.** Re-run only on the P-REC audit subset (≤ ~150 items), each under ~3 candidate orderings; CPU re-score for normalization. No board use.

**5. Known-answer sanity check.** A toy item with a deliberately mis-mapped index and a normalization-sensitive prediction must flip under the transforms; a clean toy item must stay stable under all three.

**6. GPU-hours.** ≤ **0.5 GPU-h** (dominated by the two 7B selectors on the subset × orderings); **0 board-hours**.

**7. What each outcome changes.** Flips found → supports C-0036 via a concrete pipeline bug **and** flags `p_canon.py` as defective, a cross-thread signal affecting T02 and E-0017/E-0018 (next: feed into C-0037 and notify T02). No flips → the (b)/(c) path is robust and C-0036 narrows to the source-key sub-cause (a), which only P-REC can adjudicate. Note the asymmetry that sets its rank: **P-INV can confirm C-0036 but cannot refute it**, because reordering and normalization never test whether the *key itself* is the wrong command.

---

## Proposal 3 — P-CONC: cross-selector error concordance (triage / consistency adjunct)

**1. Target.** C-0036, as a near-free consistency check and audit-prioritizer; secondary bearing on T02's C-0031/C-0035 (ambiguity).

**2. What is measured.** Pure re-analysis of the four selectors' existing E-0018 predictions: the structure of their error sets — the size of the "all-four-wrong" core, whether errors are nested/graded by model capacity (gte-Qwen2 0.38 ⊂ … ⊂ bge-base 0.79 [OBS:context/latest_results.md]), and the overlap of the all-wrong core with the items P-REC flags as record discrepancies.

**3. Prediction table.**

| Measured | If a record fault makes items unwinnable (C-0036) | If errors are capacity-graded genuine confusion |
|---|---|---|
| All-four-wrong core | disproportionately large; not capacity-graded | nested/graded by capacity |
| Overlap of all-wrong core with P-REC's flagged records | high (well above chance) | ≈ chance |

**4. Smallest setup.** Existing prediction logs only; no re-running.

**5. Known-answer sanity check.** Synthetic error sets with (a) a planted shared record artifact vs. (b) capacity-graded random errors must separate under the concordance statistic; a null set must match the independence base-rate.

**6. GPU-hours.** **0 GPU-h, 0 board-hours.**

**7. What each outcome changes.** It does not change a claim by itself — I am being explicit that **a record artifact and a genuinely scene-ambiguous item (C-0031/C-0035) both produce "all selectors wrong,"** so concordance alone cannot separate them. Its value is to prioritize which items P-REC hand-reconstructs first and to cross-check P-REC's findings. If queue pressure is a concern, it should run as a **secondary analysis inside P-REC rather than as a separate ticket** (queue room is 7, so this is not currently binding [OBS:STATE.yaml]).

---

## Why the top proposal beats the others
**P-REC is the only one of the three that can both confirm and falsify C-0036**, because it is the only one that reconstructs the *source-command key* from the benchmark itself — the sub-cause P-INV structurally cannot reach and P-CONC cannot disentangle from genuine ambiguity. P-INV only probes should-be-no-op transforms, so a clean P-INV result leaves the central question open; P-CONC's "all-wrong" signal is confounded by exactly the scene-ambiguity hypotheses T02 already owns. All three cost essentially nothing, so ranking is by *decisiveness per run*, not price: P-REC answers C-0036 outright and recomputes the corrected accuracies that every downstream T02 claim depends on, whereas P-INV and P-CONC only localize or triage. The efficient plan is to **run P-REC first with P-CONC folded in as a free secondary analysis, and hold P-INV as a targeted follow-up** that fires only if P-REC flags a candidate-index or prediction-string discrepancy worth generalizing across the pipeline.

*(No parking-lot items — all three proposals are inside CHARTER scope on the instruction-grounding / canonicalization line.)*

**Sources (verified this session):**
- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (arXiv:2103.14749)](https://arxiv.org/abs/2103.14749)
- [Are LLMs Better than Reported? Detecting Label Errors and Mitigating Their Effect on Model Performance (arXiv:2410.18889)](https://arxiv.org/abs/2410.18889)