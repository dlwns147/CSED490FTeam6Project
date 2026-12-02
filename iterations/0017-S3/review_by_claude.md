I've reviewed the candidate against the charter, the ledger (`claims.jsonl`, `graveyard.jsonl`), `STATE.yaml`, the E-0022 prereg, and its scorer/eval code. Here is my cross review.

## Summary

The candidate is a solid, honest S3 answer with no fatal flaws and no citation risk (it makes zero external paper citations, so there is nothing to fabricate). It restates the five focus hypotheses as competing accounts of two distinct targets — the crossed-cell Object name-following failure (C-0013/0015/0016/0017) and the per-cell board–simulation disagreement on Spatial (C-0028) — builds a clean discrimination table, and nominates one measurement. Two parts are genuinely valuable and should survive: (a) a **correct** variance identity that turns the board–sim repeat test into a quantitative estimator, and (b) an **accurate, code-verified** critique that the running E-0022 diagnostic diverges from its own preregistration in ways that bear directly on two of the focus hypotheses. The main weaknesses are scope/judgment, not correctness: the nominated "single highest-value measurement" touches only one of the five focus claims, one sibling hypothesis is silently dropped, and one experiment is over-labeled as "audited."

## 1. Fatal flaws
None. I checked each key numeric claim against the ledger and found them faithful:
- "1 of 20 paired board trials" matches C-0002 (`correctly directed first-lift switches 1/20 pairs`).
- "82 of 100 … only 32 of those 82 first lifted it," correctly flagged **unaudited**, matches C-0018's notes (`Of 82 crossed named starts, 32 first lifted named`).
- "28 of 210 cells … 13 board, 15 sim" matches C-0028; "−1.0 [−5.7, +3.8]" matches C-0001.
- "0 of 162 slotward starts recovered" matches C-0005 (`0/162 across arms`).

The mechanisms are genuinely distinct (motion-substitution vs. slot-proximity vs. represented-but-unused identity vs. seed inflation), a "boring" hypothesis is present in each target (C-0017 seed variance; run-to-run variation), and no method/architecture change is proposed — all as the stage required.

**The variance identity is correct.** For independent per-cell Bernoulli episodes with board/float success probabilities p_B, p_F, the cross-system disagreement is D_BF = p_B + p_F − 2p_Bp_F and the within-system disagreements are D_BB = 2p_B(1−p_B), D_FF = 2p_F(1−p_F). Then D_BF − ½(D_BB + D_FF) = p_B² + p_F² − 2p_Bp_F = (p_B − p_F)². I verified the algebra; it holds. This cleanly justifies the "excess disagreement over within-system repeats" estimator and the claim that it detects stable cell differences even when board-favoring and sim-favoring cells cancel in the headline mean.

## 2. Evidence problems
- **"E-0004 (the audited mixed-supervision rollout)."** The candidate labels E-0004 as audited (twice: the C-0013 section, and E-0001 as "audited calibration"). C-0005's ledger entry (evidence E-0004) does not state an audit, and `STATE.yaml` explicitly flags audit status as unsettled elsewhere (`E-0009's audit is failing on provenance`; a prior request to `confirm E-0010's audit`). The candidate is careful to call E-0010 "unaudited," which makes the asymmetric "audited" on E-0004/E-0001 look like an unsupported qualifier rather than a checked fact. The underlying 0/162 number is fine; only the audit descriptor is unsupported. Fixable: drop "audited" unless an audit record is located.
- The C-0016 support cites E-0014 via `[OBS:knowledge/graveyard.jsonl]`. This is legitimate — G-0014 records exactly the "name-dependent readout with behaviour unchanged" dissociation, and the candidate uses it as precedent, not as a revival of the graveyarded LUPI solution. No graveyard violation.

## 3. Fixable weaknesses
- **The nominated single measurement covers only one of five focus claims.** The candidate's "highest discriminative power per GPU-hour" pick — fresh stratified Spatial repeats for C-0028 — does nothing to discriminate C-0013/0015/0016/0017, and by its own discrimination table the repeat column does not even separate the timing from the computation hypothesis (both predict a recurring excess; only the crossover does). The candidate justifies deferring the crossed-cell hypotheses to the already-running E-0020/E-0022, which is a reasonable marginal-information argument, but the answer should state plainly that it is picking the best measurement for *one* target and explicitly deferring the other four claims, so the PI is not left thinking one measurement resolves the focus.
- **C-0014 (coverage) is dropped without mention.** C-0014 ("prompt-directed steering weakens where the student leaves expert coverage") is a sibling mechanistic hypothesis for the same crossed-cell failure (shared parent C-0005) and is mechanistically distinct from the four the candidate lists. It is not in the focus set and is being tested by E-0022, but omitting it silently from a "competing hypotheses" answer reads as incompleteness. One line noting it is handled by E-0022 would fix this.
- **The identity assumes i.i.d. Bernoulli repeats within each system.** If board repeats are sequentially correlated (thermal drift, state carry-over), D_BB is biased and the estimand shifts. The candidate partially guards this ("run board episodes sequentially," "verify the physical reset") but should state the independence assumption and the failure mode explicitly.

## 4. Unique value (should survive into synthesis)
- **The (p_B − p_F)² excess-disagreement estimator**, plus the stratified design (keep original discordant cells in both directions, prespecify a concordant sample, weight strata by original frequency, keep the selecting run out of the repeat statistic). This converts a vague "are disagreements repeatable" question into a quantitative, task-clustered estimate that survives cancellation in the mean.
- **The E-0022 prereg/code mismatch, which I verified in the code.** The candidate claims the running coverage diagnostic cannot cleanly separate the motion-substitution (C-0013) and slot-proximity (C-0015) hypotheses. Checking `experiment/code/score_e22.py` and `rt_eval_e22.py` against `experiment/prereg.md`:
  - The scorer uses only the **first** executable action (`disp1(r['qA'][s][0], …)`, commented "first-action commanded planar displacement"), whereas the prereg (line 39) requires "the net newly executable pre-close chunk." The capture stores the full ≤8-step window, so the net-chunk scoring is possible but not done. **Confirmed.**
  - The matcher (`matched()`) filters only on `ang` (bearing separation, built at lines 781/808), but the prereg (lines 39, 41) requires matching on "bearing separation **and** incoming direction." Incoming direction is not matched. **Confirmed.**
  - The `incoming` field is `_ee − ee0`, i.e. displacement from the **reset** end-effector pose (line 817, `ee0` defined line 660), not recent motion direction — so after a turn it diverges from "recent history," exactly as the candidate states. **Confirmed.**
  These are accurate and directly consequential: without opposing-recent-history matched poses, neither the scorer's regression nor the source comparison can separate C-0013 from C-0015. This is the most valuable finding in the answer.
- **The schedule↔implementation crossover design** for C-0028 (replay recorded board and float request/arrival schedules into the *same* frozen inference implementation) to separate execution-timing from quantized-inference causes of per-cell disagreement.

## 5. Clarity (for the synthesis to rewrite, not fatal)
- The opening paragraph conflates two unrelated targets (the Object crossed-cell problem on a retrained policy vs. the frozen-BCall Spatial board–sim problem) in one dense block, then only later notes "C-0028 … concerns a different policy comparison and benchmark." State the two-target split up front.
- Define D_BF / D_BB / D_FF in words at first use ("the probability that two independent episodes disagree, across systems / within board / within float") before the formula.

```verdict
fatal: []
fabrication_suspected: []
unique_value:
  - "Correct identity D_BF - 1/2(D_BB+D_FF) = (p_B-p_F)^2 making the board-sim repeat test a quantitative excess-disagreement estimator, with a stratified design that detects stable cell differences even when board/sim advantages cancel in the mean."
  - "Code-verified E-0022 prereg/scorer mismatch: scorer uses only the first executable action (prereg wants the net pre-close chunk) and matches on bearing separation but not incoming direction; the capture's `incoming` field is displacement-from-reset not recent motion. This limits E-0022's ability to separate C-0013 (motion substitution) from C-0015 (slot proximity)."
  - "Schedule<->implementation crossover (replay recorded board and float timing schedules into one frozen inference implementation) to separate execution-timing from quantized-inference causes of per-cell board-sim disagreement."
```