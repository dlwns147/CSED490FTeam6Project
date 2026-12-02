problems reduce to three downstream-use questions from E-0023's results.

## Convergent

**E-0023 key verification.** The command key E-0018 used to grade each selector's choice is independently verified as the correct benchmark canonical command for all 390 LIBERO-Plus Spatial variants: identity confirmed 390/390, key mismatches 0, text mismatches 0, unresolved identifiers 0. This establishes that no key-induced false error is possible in the panel stratum; any false error in the held-out stratum must arise from a non-key cause (decode, saving, or association error). [OBS:experiment/exec_report.md]

**E-0023 panel re-scoring.** Re-scoring the four selectors' saved board-panel choice strings against the verified key reproduces E-0018's aggregate board-panel counts exactly: bge-base-en-v1.5 at 24/30, Qwen2.5-7B-Instruct at 22/30, all-MiniLM-L6-v2 at 22/30, gte-Qwen2-7B-instruct at 14/30, with 0 items flipping verdict and 0 verified false errors. This is a re-scoring of saved strings against the verified key; it is not independent verification that each saved string was the selector's original decoded output. [OBS:experiment/exec_report.md]

**Incomplete reconstruction — C-0036 stays hypothesized.** E-0018 archived only the final chosen-command string for the 30 board-panel cells per selector and nothing for the 360 held-out cells. Of 1560 total selector decisions (4 selectors × 390 variants), 120 have a saved choice string, 0 are independently decoded, and 1440 are unresolved. Per the prereg decision rule, an incomplete reconstruction with zero verified false errors keeps C-0036 hypothesized: error inflation is neither demonstrated nor excluded. [OBS:experiment/exec_report.md] [OBS:experiment/prereg.md]

**Audit status — round 1 still failing.** The exec_report was corrected after round-0 audit feedback. Round 1 audit (audit_codex.md, run on the corrected exec_report) is still failing (pass: false) with three blocking issues: (1) the scorer grades the same decoded string against both keys without requiring independent-choice evidence; (2) the benchmark-pin manifest omits the four selector prediction files and lacks contemporaneous run evidence; (3) figures.yaml conflates saved-string flips with verified false-error counts, missing the corrupt-index case in fixture 2. No passing re-audit is supplied. [OBS:experiment/audit_codex.md] [OBS:experiment/audit_feedback.md]

**poc.md prediction-direction discrepancy corrected.** The poc.md initially showed a prediction direction inconsistent with the prereg (which specifies "direction: above, threshold: 0"). The exec_report and poc.md summary have been updated to reflect "prediction not met (no verified false error found)," consistent with the prereg direction (0 found is not above 0). [OBS:experiment/poc.md] [OBS:experiment/exec_report.md]

**Board-panel sensitivity.** A single-item correction to a 30-cell panel result changes the panel score by ±1/30 ≈ ±3.3 percentage points; a single-item correction to the 360-item held-out result changes it by ±1/360 ≈ ±0.3 percentage points. The 30-variant board panel (Q-Pi39) is therefore more sensitive to individual record errors than the held-out set for any downstream gate decision. [INFER]

**Three downstream uses of E-0018 records.** Both candidates identify the same three downstream uses: (1) the E-0017 board comparison (which tested Raw, Canonical, and Retrieved instruction arms for the deployed 12M BCall policy on the Pi 5 + Hailo-8L), (2) the held-out eligibility decision (whether any selector exceeds 0.95 exact-command accuracy on 360 held-out variants), and (3) the C-0029 reader study (which tests whether a human reader can recover the intended command from text alone). Whether and how E-0018 record faults affect each use is distinct and must be checked separately. [OBS:candidates/A.md] [OBS:candidates/B.md]

## Divergent

**From A — Per-stratum sensitivity analysis.** Candidate A provides a structured decomposition showing that the E-0017 board-panel 30-cell all-MiniLM-L6-v2 result (23/30 robot-episode successes, failing a gate that requires ≥26 AND net ≥4 over the Raw arm at 24/30) is more sensitive than the held-out 360-item accuracy numbers. This decomposition is correct after the board-gate arithmetic is corrected (see Conflicts) and adds precision to the downstream-use analysis. [OBS:candidates/A.md]

**From A — Non-monotone model-size observation (descriptive only).** E-0018's held-out results show bge-base-en-v1.5 (approximately 110M parameters) at 79% outperforming Qwen2.5-7B-Instruct at 72% and gte-Qwen2-7B-instruct at 38%, a non-monotone ordering by parameter count. This is a descriptive observation; the four selector configurations differ in architecture, training, and scoring method, so a causal model-size effect cannot be established from this comparison. The observation is consistent with C-0032 (similarity scoring misses encoded command distinctions) and C-0034 (selectors confuse spatial relational roles) and feeds T02 (scope: C-0029), not T03 directly. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

**From B — Exact eligibility arithmetic.** The 95% board-eligibility threshold requires 342 correct choices out of 360 held-out variants per selector. For bge-base at approximately 79% (approximately 284 correct), reaching 342 would require correcting 58 items — a systematic mismatch, not incidental ones. For all-MiniLM-L6-v2 at approximately 63% (approximately 225 correct), the gap is 117 items. These are large gaps that key-induced errors alone cannot plausibly close. However, since all 1440 held-out decisions are unresolved (no archived outputs), decode and saving errors remain unknown and the corrected accuracy is undetermined for each selector. The eligibility bound must be applied separately to each selector's 360 held-out stratum; pooling panel and held-out decisions is incorrect. [OBS:candidates/B.md]

**From B — poc.md discrepancy as a process catch.** Candidate B flagged the prediction-direction discrepancy in poc.md as a potential automation error: a positive verified-false-error count returned from a future complete reconstruction could be misclassified if the reporting system reads against a negative prediction. This is now corrected; the flag is noted as a cross-check to apply to future experiments. [OBS:candidates/B.md]

## Conflicts

| Disagreement | Facts | Cheapest resolving action |
|---|---|---|
| **A claims that correcting 1–3 E-0018 board-panel records could flip the E-0017 MiniLM gate.** The E-0017 Retrieved arm (all-MiniLM-L6-v2) scored 23 successful robot episodes out of 30; Raw scored 24/30; the gate requires ≥26 robot-episode successes AND net ≥4 over Raw, so the Retrieved arm needs 28 successes — 5 more than its observed 23. Off-board key corrections to the selector's command-accuracy score do not change robot-episode outcomes already measured on the board. The board-side mismatch question — whether the Retrieved arm delivered a wrong command to the robot for some board cells — requires item-level comparison of delivered instructions and episode goals, which is a separate analysis. [OBS:context/latest_results.md] [OBS:reviews/review_of_A.md] | Gate arithmetic is settled by available results (no measurement needed). Board-side delivered-instruction check requires comparing E-0017 board rollout logs against verified E-0018 command keys; cost 0 GPU-h, ~0.5 h analysis. |
| **A claims a 30-item human-reader pilot can establish a text-only ceiling below 95%.** Even one genuinely ambiguous item in a 30-item study leaves 29/30 = 96.7% correct, which is above 95%. A pilot of this size can flag items for further study but cannot establish a binding ceiling below 95%. [OBS:reviews/review_of_A.md] [INFER] | Mathematical argument settles this for 30 items (no measurement needed). A larger study on 360 held-out items would provide a tighter ceiling estimate. |
| **Archive-availability framing.** A treats the zero-mismatch key result as establishing that records are "intact and consistent," implying partial availability supports a partial conclusion. B correctly requires that refuting C-0036 demands complete independent reconstruction (all 1560 decisions) with zero verified false errors AND a passing audit; incomplete coverage with zero verified false errors establishes only the absence of key-induced false errors in the checked domain. | B's framing is correct per the prereg's independence requirement. No measurement needed. |

## Dropped

- **CP-1 (temporal threshold of name-use loss, A):** Out of T03 scope; this question is owned by C-0025 and targeted by E-0020 in the main thread. [OBS:reviews/review_of_A.md]

- **CP-2 (minimum viable dose for name-conditioning exceeds motor-forgetting threshold, A):** Fatal flaw (review_of_A.md): supervision comparisons mix dose changes with recipe changes; existing results do not establish whether any feasible operating point satisfies both conditions. Out of T03 scope in any case (main thread, C-0006 / C-0019). [OBS:reviews/review_of_A.md]

- **CP-3 as an established structural "inverse scaling" causal finding (A):** Fatal flaw (review_of_A.md): the four selector configurations differ in architecture, training, and scoring method; the comparison cannot isolate a model-size effect. The non-monotone ordering survives as a descriptive observation (Divergent — From A) but not as a causal structural claim. [OBS:reviews/review_of_A.md]

- **CP-4 as originally stated (A):** Fatal flaw (review_of_A.md): board gate requires 28 Retrieved robot-episode successes (5 above the observed 23) and off-board key corrections do not change already-measured robot outcomes. The board-side mismatch question is real but requires a different analysis, retained in corrected form in the Ranked shortlist. [OBS:reviews/review_of_A.md]

- **CP-5 (init-offset gradient vs. threshold for Robot-init family, A):** Out of T03 scope; this problem is owned by T01 (scope: C-0027 and child hypotheses C-0037–C-0044). [OBS:reviews/review_of_A.md]

- **CP-6 as stated (A):** Fatal flaw (review_of_A.md): 30-item reader pilot cannot establish a text-only ceiling below 95% (see Conflicts). [OBS:reviews/review_of_A.md]

- **Incorrect link between CP-2 (supervision-dose question) and E-0020/E-0021:** A incorrectly claimed that E-0020 or E-0021 tests the closed-loop motor-retention verdict for phase-partitioned training. E-0020 targets C-0025 (whether the name steers after motion starts) and E-0021 targets C-0026 (teacher and baseline on crossed cells). The incorrect linkage is removed per check_feedback.md item 5. [OBS:check_feedback.md] [OBS:STATE.yaml]

- **Pooled panel-plus-held-out eligibility range (A):** Per check_feedback.md item 4, eligibility bounds must be applied separately to each selector's 360 held-out decisions; pooling them with the 30 board-panel variants conflates different denominators. [OBS:check_feedback.md]

## Ranked shortlist

All surviving problems have cost ≈ 0 GPU-h; ranking is by significance × probability / cost.

**1. Board-side mismatch check (B, within T03 scope).** Did any mismatch in E-0018 records affect what E-0017 actually tested — specifically, did the Retrieved-arm board run deliver a wrong command to the deployed policy or score any episode against a wrong goal? This differs from off-board key correctness (which E-0023 verified). Item-level comparison of (a) the command logged in each E-0017 Retrieved-arm board rollout, (b) the episode goal used to score it, and (c) the verified source command for that variant would answer this. Finding a mismatch cannot flip the E-0017 gate (which requires 28 successes, 5 above the observed 23) but would change the interpretation of what the board comparison measured. Significance: highest within T03 scope, as it concerns measured deployment evidence. Probability: moderate (E-0017 and E-0018 were run on shared resources and records at similar times). Requires passing E-0023 audit before using verified records. Cost: 0 GPU-h, ~0.5 h analysis. [OBS:candidates/B.md] [INFER]

**2. Per-selector eligibility bound under partial coverage (B, within T03 scope).** The 95% threshold requires 342/360 correct per selector. Because all 1440 held-out decisions are unresolved, corrected accuracy is undetermined: bge-base's gap to threshold is ~58 items; all-MiniLM's ~117; Qwen2.5-7B's ~83; gte-Qwen2-7B's ~206. Key-induced errors are excluded (keys verified), but decode and saving errors remain unknown. A fresh re-run of E-0018 that archives per-item held-out predictions would supply the missing data. Significance: medium (eligibility decision affects the T02 research direction; reversal is unlikely given the gap). Cost: 0 GPU-h once audit passes. [OBS:candidates/B.md] [INFER]

**3. Reader-study membership and scoring check (B, feeds T02).** The C-0029 reader study (testing whether a human reader can recover the intended command from text alone) may sample from E-0018's error set or use E-0018's records to assign scores. If sampling was independent of selector verdicts and the study keys are verified, the dependency is absent. Cost: 0 GPU-h, ~0.5 h analysis. Explicitly deferred to after E-0023 audit passes. [OBS:candidates/B.md] [INFER]

**4. Paraphrase-training data split check (from check_feedback.md).** The 240/120/30 train/held-out/panel split (spatial_lang_split.json, prepared for the Q-Pi31 recipe) used E-0018 source records. If E-0018 misidentified a source command for some variants, the split might allocate variants incorrectly, distorting error-analysis statistics. Policy training labels (teacher actions) are unaffected. Significance: low (affects only error-analysis interpretation). Cost: 0 GPU-h, ~1 h analysis. Explicitly deferred to after E-0023 audit passes. [OBS:check_feedback.md] [INFER]

## Knowledge updates

E-0023's reconstruction updates the evidential state of C-0036 but does not change its status (remains hypothesized). No new claims are added. The graveyard is unchanged.

```claims-jsonl
{"op":"update","id":"C-0036","status":"hypothesized","notes":"E-0023 (iter 16): scoring keys independently verified for 390/390 variants by stable id (0 key mismatches, 0 text mismatches); panel saved-string re-scoring reproduces aggregate counts (bge-base-en-v1.5 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B-instruct 14/30) with 0 items flipping verdict and 0 verified false errors under incomplete coverage (120/1560 decisions have saved strings, 0 independently decoded, 1440 held-out unresolved); exec report corrected after round-0 audit; audit round 1 (audit_codex.md) still failing with 3 blocking issues (pass: false); no passing re-audit supplied; poc.md prediction-direction discrepancy corrected.","falsified_by":"Complete independent reconstruction of all 1560 selector decisions with zero verified false errors AND a passing audit refutes C-0036 for the audited E-0018 runs; incomplete coverage with zero verified false errors under the current reconstruction does not exclude the mechanism for the 1440 unresolved held-out decisions."}
```

---

~~~brief
**What changed.** E-0023 (the forensic reconstruction of historical command-selection scores, testing C-0036) returned an incomplete result — the scoring keys were verified correct for all 390 variants, but the original selector choices cannot be recovered from E-0018's archives — so C-0036 (record mismatches inflate command-selection errors) remains hypothesized.

**Question.** In E-0018, the off-board evaluation testing four text models on LIBERO-Plus Spatial paraphrases against ten candidate robot commands, did a mismatch in the archived records cause any correct choice to be counted as an error?

**Result.** The answer key is correct for all 390 variants (0 key mismatches, verified by stable identifier). Re-scoring the saved board-panel picks under the verified key reproduces E-0018's original counts exactly — bge-base-en-v1.5 at 24/30, Qwen2.5-7B-Instruct at 22/30, all-MiniLM-L6-v2 at 22/30, gte-Qwen2-7B-instruct at 14/30 — with 0 items flipping and 0 verified false errors. But E-0018 archived only the chosen-command string for board-panel cells and nothing for the 360 held-out cells, so 1440 of 1560 decisions are unresolved and no choice was independently confirmed as the selector's original output. The hypothesis stays open.

**Why we think so.** The key verification is a deterministic check from stable benchmark identifiers, verified as correct. The panel re-scoring is not independent verification of original outputs. The audit round 1 for E-0023 is still failing (three blocking issues); no passing audit is supplied.

**What would prove it wrong.** A complete independent reconstruction of all 1560 decisions — requiring a fresh re-run of E-0018 to supply held-out predictions — with zero verified false errors and a passing audit would refute C-0036 for these runs.

**Disagreements.** Both models agree on the core finding. One model proposed several boundary-exploration problems outside T03's scope (temporal threshold of name-use loss, dose-boundary capacity argument, init-offset gradient) and two fatally flawed claims (gate-flip from few corrections, reader-pilot ceiling below 95%); all were dropped from this synthesis.

**Next.** S8 to record E-0023's limits (incomplete reconstruction, failing audit); 0 GPU-hours. The key decision at S8 is whether a fresh E-0018 rerun (to archive held-out predictions) is worth pursuing to resolve C-0036.
~~~

---

The E-0023 audit round 1 is still failing (three blocking issues remain despite the exec_report correction after round 0); no passing re-audit is supplied. E-0023 is in this thread's mine_pending, satisfying the S8 guard. After the S2 problem discovery is complete, the natural step is S8 to record E-0023's limits and decide whether re-running E-0018 (to supply held-out predictions) would make C-0036 testable, or whether C-0036 should be parked as untestable from the current E-0018 archives.

```vote
next: S8
focus: [C-0036]
reason: "E-0023 found no verified false errors in 120 panel decisions but left all 1440 held-out decisions unresolved and audit round 1 still failing; go to S8 to record these limits and decide whether a fresh E-0018 rerun (to archive held-out predictions) would make C-0036 testable."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "E-0023 audit round 1 (audit_codex.md) is still failing with 3 blocking issues after the exec_report was corrected following round 0; the PI should confirm whether a third audit round is planned or whether the incomplete-reconstruction result is accepted as the final outcome for E-0023."
```