I have read the charter, directives, process, state, the full ledger/graveyard/literature, the previous S2 synthesis and its decision, the context logs, and every E-0010 artifact, and I verified the load-bearing numbers in both candidates against the raw result files. Here is my blind review.

---

# Phase B — Blind review (Stage S1 "Diagnose", iteration 5, thread `main`, focus C-0025 / C-0026)

**Summary.** Both candidates are factually sound, stay inside the "diagnose, don't fix" mandate, respect the per-experiment caps and the graveyard, and converge on the same two top experiments (a held-state prompt-swap replay for C-0025, and a teacher/216M baseline on the crossed cells for C-0026). I found **no fatal flaws and no fabricated citations in either** — every number I spot-checked is correct, and A's three literature citations are all present as `verified:true` in the ledger. The candidates differ in emphasis: A extracts strictly more discriminative power from the shared top experiment (it separates the four competing sub-mechanisms C-0013/14/15/16 via a zero-cost regression and a representation decoder, and adds a cheap, well-motivated third diagnostic D3), while B is cleaner prose and contributes two sharp methodological catches A lacks (the placement scorer is validated only on nominal "A-prompt" rows, and a single moving action may be too short a horizon to reveal target choice at all).

---

## Candidate A

### 1. Fatal flaws
None. A proposes only measurements (it says so explicitly: "None are methods or fixes — all three only measure"), the mechanism it builds on (reset-plan name selection that does not convert to a named lift) is the ledger's own C-0024/C-0018 observation, and its discrimination tables show genuinely different predictions per hypothesis, so no proposal is "worthless" in the stage's sense.

### 2. Evidence problems
All of A's load-bearing numbers check out: the UNP (`hmu`) head's 82/100 named-directed first windows → 32 named lifts / 14 slot / 9 other / 27 none [OBS:experiment/results/gate2_trajectories.txt]; the reset-plan gate C_plan 0.847 / 0.813 with crossed-cell H 0.949 / 0.930 on the init 35–49 panel [OBS:experiment/results/gate1_p_reach.txt]; the closed-loop switch C 0.21 vs 0.02, +0.19 [0.10, 0.29], nominal 0.74 vs 1.00 [OBS:experiment/results/gate2_p_mix.txt]; the board HEF C_plan 0.84 / 0.81 [OBS:context/latest_results.md]; the `--trace 1` logging in `g363/` [OBS:experiment/results/g363.jobs]. The three cited papers are all real and ledger-verified: copycat arXiv:2010.14876, DAgger arXiv:1011.0686, and the shortcut-prior arXiv:2611.32206 (A correctly uses the last only as context and does not quote its provenance-unresolved figures). Two minor slips, neither invalidating:
- **Checkpoint over-attribution.** A cites `checkpoint_md5.txt` for all three checkpoints, but that file lists only the two *trained* heads (`t2_obj_hmix_r1.pt`, `t2_obj_hmix_unp.pt`); the frozen baseline `t2_obj_dagger3bcall.pt` is not in it (though it demonstrably exists — it is the `--init_ckpt` in `g363.sh` and is scored in `gate1_p_reach.txt`). A's own summary line is actually precise ("the two trained checkpoints exist"); the D1 §4 citation is the loose one.
- **Reset-anchor sanity expects the wrong panel's number.** A's sanity check (ii) says the reset-chunk machinery applied to the gate-2 episodes (init 60–64) "must recover ... C_plan ≈ 0.85 / 0.81" — but 0.847/0.813 is the init 35–49 panel value, not a measured init 60–64 value. It should be *approximately* similar (same head, fresh resets), but stating it as the known target is imprecise.

### 3. Fixable weaknesses
- **Collinearity in the mechanism regression (D1c).** Regressing the toward-named margin on slot-distance, incoming-motion·slot cosine, coverage-distance and time is the right idea, but during an approach these regressors are correlated (as the gripper nears the slot, slot-distance falls *and* incoming motion aligns with the slot *and* the state drifts off the expert manifold). "The dominant regressor names the mechanism" can therefore be confounded; A should pre-register a collinearity/variance-inflation check or an orthogonalization, not just "standardized coefficients with task-clustered bootstrap intervals."
- **The identity decoder (D1d) needs re-qualification and should cite G-0014.** A reuses "P-USE's core-cell readout," but that decoder was qualified on reset-frame core cells and found non-informative on the board (G-0004); its accuracy on mid-approach replan states is unknown and must be re-qualified there before "high decoder accuracy" can mean anything. A also misses that G-0014 (just graveyarded this iteration: an auxiliary privileged target-position readout that was "name-dependent but behaviour unchanged") already supplies partial evidence for exactly C-0016 and should be connected.
- **Balanced panel for the within-episode trajectory (D1b).** A says it reports "N and eligibility per index" within the same episodes, which is the correct fix for the changing-eligible-set confound, but it should state explicitly that the per-index margin is read on episodes eligible at *every* index (a balanced panel), or the index trend can still be driven by composition.

### 4. Unique value (should survive into synthesis)
- **Discrimination of the four name-blind sub-mechanisms at ~zero extra cost (D1c + D1d).** This directly fulfils C-0025's second prediction ("a per-step toward-named regression ... discriminates the motion-substitution, coverage and slot-proximity mechanisms at zero rollout cost") and the S1 mandate to discriminate competing hypotheses — B's version explicitly cannot (see B §1-equivalent).
- **A genuine third diagnostic D3 (coverage premise).** Querying the privileged expert (ExpertP, 400/400 named fidelity on its own bank [OBS:context/selection_line_queue.md]) on the *learner-visited* approach states to ask whether the name-faithful supervision signal even exists where the student actually goes — this tests the premise of C-0014 and of the C-0023 relabeling idea for ~0.3–1 GPU-h, and is not in B.
- **Full within-episode trajectory of name control across all chunk indices** (B only compares reset vs first replan).
- **Complete ledger-consequence routing (point 7) per branch**, mapping each outcome to the specific claims promoted/refuted and the next stage.

### 5. Clarity (for the synthesis to fix, not fatal)
A glosses many IDs well inline, but a cold reader would stall on unexpanded jargon: **HEF** (never expanded — it is the Hailo int8 NPU feature format), **OSC scaling**, the `xinst 0,B / 1,A` notation, and dataset tags (`g345`, `g353`, `g354 bank`, `g363`). A's summary says "the one paper referenced (arXiv:2611.32206)" but the body references three papers — an internal miscount worth correcting.

---

## Candidate B

### 1. Fatal flaws
None. B proposes two measurements only, both in-scope, and its predicted-outcome tables discriminate (its proposal-1 table has three distinct rows including an explicit "assay-limitation" null row). Not giving a third proposal is allowed ("up to 3") and is not a flaw.

### 2. Evidence problems
Clean. B cites no papers, so it carries zero fabrication risk. Its two quantitative claims are both correct: 82/100 → 32/14/9/27 [OBS:experiment/results/gate2_trajectories.txt], and the placement scorer "agreed with the environment success flag on 298 of 300 A-prompt rows" [OBS:experiment/results/gate2_p_mix.txt]. Its cost figures are tagged `[SPEC]`, appropriately hedged, and its caution that the trace manifest "requests traces, but does not establish that both views, sampled noise, and queue contents survive" is accurate — the same real risk A also flags.

### 3. Fixable weaknesses
- **Thinner discrimination in the name-blind branch.** B's proposal-1 table concedes that if steering is already weak, "C-0013 (recent motion), C-0014 (poor coverage), and C-0015 (slot attraction) remain competing explanations because all three can produce this pattern" — i.e., B's design answers *whether* the name still steers but defers *which mechanism* to a later S3. Given this is the Diagnose stage, adding A's zero-cost regression would let the same rollout discriminate them now.
- **Primary metric horizon ambiguity.** B scores "the first new planar command" as primary and relegates the net 8-action chunk to a secondary outcome, while itself warning that a single action may confound phase with horizon versus the 8-action reset score. Picking the single-action command as primary makes B's own stated horizon-power worry bite harder; matching the 8-action horizon at both reset and replan (as A does) would avoid it.
- **No third proposal.** Not required, but B leaves the cheap coverage-premise question (A's D3) and the mechanism regression on the table, so it returns less decision-relevant information per the same saved data.

### 4. Unique value (should survive into synthesis)
- **The placement scorer is validated only on nominal "A-prompt" rows.** B's sharpest contribution: "the historical identity-aware placement score agreed with the environment success flag on 298 of 300 A-prompt rows, and that check does not validate B-prompt scoring." The entire C-0026 baseline rests on correctly scoring *named* placement on crossed (B-prompt) scenes, so B's prescription — relabel an identical trajectory and confirm the credit flips — is a necessary control that A omits.
- **Explicit assay-power humility.** B treats "even a qualified expert queried under both names produces tiny or common initial actions" as a real possible outcome, and prescribes leaving C-0025 *open* (not concluding "name-blind") if the expert cannot reveal the target in one action. This is the correct interpretation of a null and is better framed than A's "the assay is broken" phrasing.
- **Cross-system schedule verification for the baseline.** B insists on matching the 8-action interval, 2-step delay, scaling and horizon across π0.5/TurboVLA/BCall and "verify that each model supports that schedule and record the realized schedule" — a comparability control A states less explicitly.

### 5. Clarity (for the synthesis to fix, not fatal)
B reads more accessibly for an outsider (it spells out "GPU-hour" and "216-million-parameter," and describes the head as "trained with a decorrelated expert stream" rather than by tag). Residual jargon an outsider would still trip on: "crossed" layouts, "replan," "slot occupant," "flow noise," and the `0,B`/`1,A` cell labels, none of which are defined on first use.

---

## Head-to-head

Both nail the same two top experiments; the tie-breaker is which gives the synthesis more decision-relevant information per GPU-hour, which is the stage's own criterion. **A wins on substance**: on the pivotal C-0025 question it discriminates the four competing sub-mechanisms within one ~0-cost pass (B explicitly cannot and defers to S3), and it adds a genuine, cheap third diagnostic (D3, the coverage premise behind C-0014/C-0023). **But two of B's catches must survive into the synthesis**: the placement scorer is unvalidated on B-prompt/crossed rows (a real threat to C-0026), and the single-action horizon may lack the power to reveal target choice at all (govern how a C-0025 null is read). The ideal next step is A's structure with B's scorer-validation and expert-horizon-power controls grafted in.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```