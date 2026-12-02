Now I have all the material I need. Let me write the Phase C synthesis.

---

# Phase C Synthesis — Thread T03, Iteration 16, Stage S2

**Summary.** This synthesis covers two independent S2 problem-discovery outputs for thread T03, whose scope is C-0036 (the hypothesis that record mismatches in the off-board command-selection evaluation, E-0018, inflate apparent selector-error rates). Candidate A applied a boundary-exploration lens across the broader instruction-grounding pipeline and proposed six candidate problems; Candidate B traced three downstream-dependency questions about what E-0023's reconstruction audit must settle. The cross-reviews found four fatal flaws in A's proposals and none in B's. E-0023 ran during this iteration and found all 390 E-0018 scoring keys correct (zero key mismatches), but the audit failed on five blocking issues because the reconstruction never independently decoded the original selector choices; C-0036 therefore remains hypothesized. I am confident that key-level mismatches are excluded; whether the saved panel strings are the selectors' actual original outputs is unresolved and cannot be inferred from the key-verification step alone.

---

## 1. Convergent

Both candidates identify the board panel (30 items, used for E-0017) as the most action-sensitive stratum for C-0036: a per-item change shifts panel accuracy by ±3.33 percentage points but shifts held-out accuracy by only ±0.28 points. The E-0017 retrieved-instruction arm (all-MiniLM-L6-v2 retrieval, same frozen policy, Raspberry Pi board execution) scored 23 successful robot episodes out of 30, failing the ≥26-successes gate by 3 items; the deployability conclusion for that arm is therefore more sensitive to per-item corrections than the held-out bge-base-en-v1.5 accuracy of 79% [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:context/latest_results.md].

Both candidates observe that per-item output records for the 1,440 held-out decisions (360 variants × 4 selectors) were never archived by E-0018, making individual held-out verdicts irrecoverably unresolved regardless of archive quality [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment/exec_report.md].

**E-0023 partial result (available as of this iteration):** All 390 E-0018 scoring keys are verified correct from the bddl source (key_correct = 390, key_mismatch = 0, bddl base conflicts = 0). The 30 board-panel saved prediction strings from the archived panel_*.json files reproduce the original E-0018 verdicts exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B-instruct 14/30. Key-level mismatches are therefore excluded as a cause of apparent selector errors. However, the independent decoding of the 120 board-panel choices — whether each saved prediction string was the selector's actual original output — was not completed: E-0023 compared saved strings to verified keys but never inventoried the original ranking files or chooser response logs. The E-0023 audit (Codex) failed on five blocking issues. C-0036 remains hypothesized under the preregistration's incomplete-coverage rule [OBS:experiment/exec_report.md] [OBS:experiment/audit_codex.md] [OBS:experiment/prereg.md].

---

## 2. Divergent

**D1 — Step-resolved temporal threshold of instruction-signal loss (A only, CP-1, surviving review)**

Candidate A notes that the per-window heading-toward-named fraction in P-MIX crossed-cell trajectories (g357 state/feature dumps from prior experiments) could be computed at zero GPU cost and would add step-resolution to C-0025 ("Does the name still steer after motion starts?"): whether the name signal drops at a specific replanning window (suggesting an architectural constraint) or decays gradually (suggesting data-coverage deficit) distinguishes the nature of the problem. The analysis requires no new rollouts [OBS:context/selection_line_queue.md] [INFER]. This check is not in T03's scope; it belongs to the main thread's C-0025.

**D2 — Init-offset gradient versus threshold for Robot-init (A only, CP-5, surviving review)**

Candidate A notes that extracting the initial joint configurations from the g339 board logs for the 30 Robot-init cells and plotting success vs. offset magnitude would reveal whether the Robot-init family fails smoothly with distance from the nominal start or at a hard threshold — the two cases require different interventions and have different deployment-safety implications [OBS:knowledge/claims.jsonl] [INFER]. Cost is ~0 GPU-h if initial states are logged in g339. This falls under T01's scope (C-0039) rather than T03's.

**D3 — Three-way downstream decomposition of C-0036 audit (B only, fully surviving review)**

Candidate B provides the main structural contribution of this iteration: tracing C-0036's audit result into three distinct downstream uses, each with different sensitivity. (1) *Board evaluation* (E-0017): a verified false error on a board-panel item would change whether the retrieved-instruction arm's outcome was correctly attributed to the selector's choice; critically, an off-board scoring correction does not change the measured robot episode outcome — the delivered command and its success were separately measured. (2) *Eligibility threshold*: 95% eligibility requires 342 correct choices out of 360; with the best selector at 79% (≈284/360), the gap is ≈58 items, far more than any plausible record-mismatch count could cover. (3) *Reader-study membership*: if the reader study planned for C-0029 and C-0031 sampled items using E-0018's selector errors as criteria, corrected verdicts would change which paraphrases were included [OBS:candidates/B.md] [INFER].

**D4 — Exact eligibility arithmetic (B only, surviving review)**

Candidate B states that 95% board eligibility requires 342 correct choices out of 360, and that if each selector's upper bound (verified_correct + unresolved) falls below 342, archive uncertainty cannot change the ineligibility conclusion. For bge-base, 24/30 panel choices are verified and 360 held-out choices are unresolved; the corrected count could range from 24 to 384 out of 390 total — but the held-out unresolvability is due to E-0018 never saving per-item outputs, not to key errors [OBS:candidates/B.md] [OBS:experiment/exec_report.md] [INFER].

**D5 — poc.md prediction direction discrepancy (B only, surviving review)**

Candidate B flagged that poc.md lists the prediction as "predicted < 0" while the locked preregistration specifies "direction: above, threshold: 0." For this run, verified_false_error_count = 0 is correctly interpreted as "not met" under either direction, so the discrepancy did not change the binary outcome. However, it must be corrected before E-0023 is re-run so a future positive result is not misclassified by the automated reporting system [OBS:candidates/B.md] [OBS:experiment/poc.md] [OBS:experiment/prereg.md] [INFER].

---

## 3. Conflicts

| Conflict | Cheapest resolving action and cost |
|---|---|
| **A's CP-4** claimed that correcting 1–3 MiniLM board-panel records could flip the E-0017 gate. The review showed this conflates the off-board selector accuracy (how many saved strings matched the key, scored by E-0018) with the board robot outcome (how many robot episodes succeeded under the retrieved instruction, measured by E-0017). The board gate requires ≥26 robot successes AND net ≥4 over Raw (24/30); the Retrieved arm had 23 measured robot successes; to flip the gate the board would need to have been run with a corrected command, not merely a re-scored archived label. The review settled this by clarifying what a "correction" entails. | No measurement needed — the review settled this. |

---

## 4. Dropped

| Item | Source | Reason |
|---|---|---|
| CP-2: Minimum viable dose exceeds motor-forgetting threshold (capacity-boundary claim) | A | Fatal flaw (review): existing supervision comparisons change source, phase, and weight of training simultaneously, so a dose sweep cannot isolate a capacity boundary; the claim that "no recipe satisfies both name-conditioning and motor retention" is unsupported by any controlled experiment; ongoing experiments (E-0020/E-0021) may resolve this without a dedicated sweep. |
| CP-3: Inverse-with-model-size scaling as a named problem | A | Fatal flaw (review): the four tested selector configurations differ in architecture, training objective, and choice mechanism, not only parameter count; the gte-Qwen2-7B-instruct result (0.38) may reflect a prompt-design script bug noted in E-0018; counting error types without denominators cannot establish which type has a higher error rate. The CP-3 unique value — prioritizing board-panel records for record-reuse tracing — is retained under Convergent. |
| CP-4: Board-panel gate sensitivity as framed | A | Fatal flaw (review): conflates off-board scoring corrections with board robot outcomes; the gate calculation was wrong (the Retrieved arm needs ≥28 successes because the gate requires both ≥26 successes AND net ≥4 over Raw at 24). The unique value — prioritizing board-panel records for independent decoding — is retained under Convergent. |
| CP-6: Text-only ceiling below 95% from a 30-item reader pilot | A | Fatal flaw (review): even one unavoidable reader error on 30 items yields 96.7%, so the pilot cannot establish a ceiling below 95%; reader disagreement flags items for review but cannot estimate the ceiling on the separate 360-item held-out set. |

---

## 5. Ranked Shortlist

1. **Fix and re-run E-0023 with independent choice decoding (0 GPU-h, ~2 h elapsed).** The five audit blocking issues have concrete code-level remedies: (a) inventory the original ranking files or chooser response logs; (b) report 1,440 unresolved held-out decisions per selector rather than inferring a bound from key counts; (c) pin benchmark revision and enforce unique stable identifiers; (d) implement the planted-wrong-index and identifier-permutation sanity fixtures; (e) fix the figures to label saved-string re-scoring separately from independent decoding. Once these are addressed and the audit passes, the 120 board-panel choices can be compared to independently decoded originals, directly testing C-0036 for those decisions.

2. **Interpret E-0023's partial result through B's three-way decomposition (0 GPU-h).** Key-level mismatches are now ruled out for all 390 variants — this can be formally entered for each downstream use: (a) the board evaluation keys were correct, so any false error would arise only at the choice-encoding level; (b) the 95% eligibility threshold remains out of reach regardless of choice-level corrections, given the ≈58-item gap; (c) the reader-study dependency on E-0018 records needs to be checked via identifier matching before that study's sample is used.

3. **Suggest step-resolved name-signal analysis to the main thread (D1, 0 GPU-h).** The g357 trajectory data are available. The main thread should check whether adding step-resolution to C-0025 is worth a free analysis.

4. **Suggest init-offset gradient analysis to T01 (D2, 0 GPU-h).** If g339 initial states are logged, plotting success vs. offset magnitude would address C-0039's threshold question.

---

## 6. Knowledge Updates

```claims-jsonl
{"op":"update","id":"C-0036","status":"hypothesized","notes":"E-0023 partial result (iter 16): all 390 E-0018 scoring keys verified correct from bddl source (key_correct=390, key_mismatch=0, bddl_base_conflicts=0); 30 board-panel saved prediction strings reproduce original E-0018 verdicts exactly (bge-base 24/30, Qwen 22/30, MiniLM 22/30, gte-Qwen2 14/30); key-level mismatches are excluded as a cause of apparent selector errors. Choice-level independent decoding unresolved: original selector raw output files not inventoried; 1440 held-out decisions unresolvable (never archived by E-0018). E-0023 audit failed on 5 blocking issues; C-0036 remains hypothesized under the incomplete-coverage rule. poc.md prediction direction discrepancy (listed as < 0, prereg specifies direction: above) must be corrected before re-run."}
{"op":"add","id":"C-0045","kind":"question","title":"Original E-0018 selector raw outputs exist","statement":"Whether the original E-0018 selector raw output files (rankings, response strings, or chooser log) are archived in the project repository in a form that allows independent decoding of each of the 120 board-panel choices, beyond the saved prediction strings already in panel_*.json.","status":"open","evidence":[{"type":"experiment","ref":"E-0023"}],"parents":["C-0036"],"predictions":["If original output files exist and are parseable, running the corrected E-0023 reconstruction (with the five audit-required fixes) would determine whether any of the 38 panel apparent mismatches represent a wrong saved string versus a genuine selector error; zero resolved mismatches would refute C-0036 for the board panel."],"falsified_by":"If no original output files beyond panel_*.json are found for any of the four selectors (bge-base, Qwen2.5-7B-Instruct, all-MiniLM-L6-v2, gte-Qwen2-7B-instruct), independent choice decoding is impossible for all 120 board-panel decisions, and C-0036 cannot be tested on those decisions; the held-out 1440 decisions are unresolvable in any case since E-0018 never archived them.","source":"B"}
```

---

~~~brief
**What changed.** The E-0023 reconstruction audit (which re-scores the E-0018 off-board text-selector evaluation to check for record mismatches behind the C-0036 hypothesis) confirmed that all 390 benchmark scoring keys are correct and the board-panel saved strings reproduce the original selectors' scores exactly, but the five code-audit blocking issues mean that whether those saved strings are the selectors' actual original outputs remains unknown, and C-0036 (record mismatches inflate command-selection errors) stays unresolved.
**Question.** Did any mismatch in the original E-0018 selector records — the benchmark's intended command, the scored candidate identifier, or the saved prediction string — cause a correct selector choice to be scored as a failure?
**Result.** Key-level mismatches are excluded: the benchmark source commands match the stored scoring keys for all 390 paraphrase variants, and the board-panel scores for the four selectors (24, 22, 22, and 14 out of 30 correct) reproduce the original reported numbers exactly. Whether the saved panel strings match the selectors' actual original output rankings could not be determined because the original output files were not inventoried and the sanity tests for wrong-index fixtures were not implemented — both are engineering problems in the audit code, not a failed scientific finding.
**Why we think so.** The key-verification result is supported by the completed and sanity-tested portion of E-0023, which the executor confirmed passed. The choice-level result is unknown by the design of the preregistration, which assigns incomplete reconstruction with zero verified false errors to the hypothesized outcome.
**What would prove it wrong.** If the corrected E-0023 (with independent decoding of the original ranking files) finds that at least one of the 38 apparent board-panel mismatches represents the selector's true original choice marked wrong, C-0036 would be supported for those cases.
**Disagreements.** One model proposed several boundary questions — an inverse-scaling failure in model size, a text-only ceiling below 95% from a 30-item reader study, a minimum-viable-dose capacity boundary — that the cross-review killed as unsupported by existing data or mechanistically wrong. The surviving boundary questions (step-resolved name-signal loss in existing trajectory logs, init-offset gradient in existing board logs) are free to check but belong to other threads.
**Next.** Fix the five blocking code issues in E-0023 and re-run the independent decoding on the 120 board-panel decisions; zero GPU-hours, estimated two hours of elapsed time.
~~~

---

## Vote

E-0023 is T03's mine_pending experiment. It ran and produced a verifiable partial result (key verification for all 390 variants), but the audit failed on five blocking issues that require code changes before the independent-decoding step can be accepted. The surviving S2 boundary questions (D1 temporal threshold, D2 init-offset gradient) belong to other threads. No new T03 experiments were proposed by either candidate that survived review. The most important remaining uncertainty for C-0036 is whether the saved panel strings are correct original choices, which only the corrected E-0023 can answer. There is no productive new problem-discovery or hypothesis-formation work left in T03 at this time — B's surviving downstream-dependency questions are interpretations of E-0023's result, not independent new experiments. The correct next stage for T03 is S8 to formally process and document E-0023's partial results (key-level mismatches excluded; choice-level unresolved), with the understanding that the five audit blocking issues must be resolved before the reconstruction is accepted as evidence for or against C-0036.

```vote
next: S8
focus: [C-0036, C-0045]
reason: "Process E-0023's partial result for C-0036 (record mismatch hypothesis): all 390 E-0018 scoring keys verified correct and board-panel scores reproduced exactly, but independent decoding of original selector outputs is incomplete due to five audit-failure blocking issues — S8 formally documents what was established (key-level mismatches excluded) and what remains open (choice-level, 120 board-panel decisions unresolved)."
est_cost_gpu_h: 0
unresolved_fatal: ["E-0023 audit failed: original selector raw output files not inventoried so independent choice decoding was not performed; wrong-index and identifier-permutation sanity fixtures not implemented; held-out unresolved decisions underreported as a key-mismatch bound rather than a per-selector decision count."]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "E-0023 passed execution and sanity tests but failed the Codex audit on five blocking issues. poc.md lists the prediction direction as 'predicted < 0' while the preregistration specifies direction: above, threshold: 0 — please correct before the next run. The executor needs to address the five blocking issues and re-run before S8 analysis is meaningful."
```