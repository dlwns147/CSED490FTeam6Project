I have now verified the synthesis against every source: both candidates, both reviews, the charter/directives/process, the full claims ledger, the graveyard, the reference ledger, the context logs, and the raw E-0010 result files (including the `g363.jobs` manifest, `g363.sh`, `checkpoint_md5.txt`, and the prev-iteration synthesis/decision). I have enough to render the Phase C' faithfulness check.

---

# Phase C' — Synthesis faithfulness check (iteration 5, Stage S1 "Diagnose", thread `main`)

**Summary.** I checked whether the Stage-S1 synthesis faithfully merges candidates A and B and respects reviews R1 and R2 — not whether I would have decided differently. It does. Every substantive proposal from both candidates is either carried into one of the three preregistrations or dropped with a stated reason; the two fatal flaws and the one fabrication suspicion raised by R1 are all addressed (not ignored); no speculation was promoted to fact and no claim was moved to `supported`/`refuted` without evidence; the five conflicts are each turned into a concrete resolving action with a cost; and the three preregs are complete, within the per-experiment caps, and runnable as written. Every load-bearing number I spot-checked against the raw files is correct. The PI brief is complete, hedged, and free of IDs/tags/A-B labels. I found no real faithfulness or validity problem, so I **approve**. My confidence is high; the one nit I note below ("crossed" used in the brief without a one-line gloss) is style, not a validity defect, and does not warrant rejection under the stage rule.

## 1. Dropped items — all have a stated reason
I traced each candidate's substantive content into the synthesis:
- **A's three diagnostics** become the three preregs: the held-state prompt-swap replay (A's D1 → prereg 1), the teacher/TurboVLA crossed-cell baseline (A's D2 → prereg 2), and the coverage-premise query on learner-visited states (A's D3 → prereg 3).
- **A's mechanism regression** (regress the toward-named margin on slot-distance, incoming motion, coverage distance, time) is retained but downgraded to exploratory association-finding in prereg 1's Metrics; the over-strong "largest coefficient names the mechanism" verdict is explicitly dropped in §4 with the review reason.
- **A's identity decoder for C-0016** (requested identity decodable but weak on action) is preserved as a question in §2 but the specific reuse of the graveyarded P-USE readout (G-0004, the exchanged-feature identity assay that failed board qualification, revive only at ≥95% per-layout accuracy) is dropped in §4 with that reason, and the connection to G-0014 (the auxiliary privileged target-position supervision that left behaviour unchanged) is added — exactly R2's request.
- **B's methodological catches** all survive: the placement scorer validated only on nominal A-prompt rows (prereg 2's known-answer scorer test under both names), the single-action horizon-power worry (prereg 1's ExpertP qualification gate and the "leave the horizon open" decision branch), cross-system schedule verification (prereg 2's smoke-test + native-schedule fallback), and the synthetic slotward-queue control (prereg 1's controls).
- **Paper-based support** (A's three `FACT`-tagged citations) is dropped in §4 with the correct reason: all three are present in the reference ledger but were not fetched this session, so per the citation rule no refs/matrix block is emitted and no fabrication is alleged. I confirmed arXiv:2010.14876 (copycat), arXiv:1011.0686 (DAgger), and arXiv:2611.32206 (instruction-shortcut prior) are all `verified:true` in `knowledge/literature/refs.jsonl`.

Nothing substantive is dropped silently.

## 2. Distortion / strengthening / misattribution — none found
I verified the load-bearing numbers against the raw result files:
- "82 of 100 crossed trials began toward the named object; 32 named lift, 14 slot, 9 other, 27 none" — matches `gate2_trajectories.txt` exactly (hmu crossed first-window headings: 22+10 named→named = 32; 4+10 = 14 slot; 4+5 = 9 other; 12+15 = 27 none; 42+40 = 82 named-directed).
- "272 eligible reset frames; 84.7% and 81.3% under both names in the two layouts" — matches `gate1_p_reach.txt` ("frames eligible 272"; hmu C_plan 0.847 / 0.813).
- "closed-loop switch 21% vs 2% for the slot-consistent control; standard placement 37/50 vs 50/50 for frozen BCall" — matches `gate2_p_mix.txt` (hmu C 0.21, hmr1 C 0.02; hmu nominal 0.74 = 37/50, bcall 1.00 = 50/50).
- "298 of 300 A-prompt rows" and "ExpertP 400/400 named fidelity on its own bank" — match `gate2_p_mix.txt` and `selection_line_queue.md` respectively.
- The "teacher acts every five steps, zero delay; TurboVLA deploys in twelve-action synchronous groups" framing in conflict #4 matches the Q-Pi40 card (π0.5 native E5 zero-delay; TurboVLA E12 synchronous).

No `[SPEC]` was turned into `[FACT]`; cost estimates stay `[SPEC]`, the simulation is repeatedly flagged "unaudited," and the C-0025 ledger update keeps the claim `open`. Source attributions in the Divergent table (A vs B) are correct, and the review citations line up with the actual R1/R2 text.

## 3. Conflicts — resolved by action, not argument
All five rows in §3 pair a disagreement with a cheapest resolving action and a cost: one-vs-eight action horizon (score both from the same forward passes), whether trajectory regressions can distinguish mechanisms (inspect predictor overlap/variance inflation/matched subsets first), whether expert fidelity diagnoses coverage (measure student reversal and expert label validity separately), common-vs-native timing and panel size (smoke-test the common schedule, report native separately if incompatible), and whether saved traces support cheap replay (inspect one record per layout before committing). None is settled by rhetoric.

## 4. Review-flagged fatal flaws and fabrication — all addressed
R2 reported no fatal flaws and no fabrication. R1 reported two fatal flaws and one fabrication suspicion against A; the synthesis handles each:
- **R1 fatal #1 (correlated regressors cannot identify a unique cause):** addressed. The dominant-coefficient causal verdict is dropped (§4), the regression is retained only as exploratory with a mandated collinearity/overlap check (prereg 1 Metrics; conflict #2), and the C-0025 ledger note states plainly that "correlated predictors cannot identify a unique mechanism without matched variation or intervention."
- **R1 fatal #2 (privileged-expert fidelity measures the wrong policy for coverage):** addressed, and corrected in the right direction. Prereg 3 now measures the **student's** paired prompt reversal for C-0014 (coverage) and uses ExpertP only to check label validity for the C-0023 relabeling prerequisite, and it explicitly notes that C-0020 (whether the learned donor head supplies name-dependent headings) must query that learned head directly — exactly R1's correction.
- **R1 fabrication_suspected ("100 crossed trace files per head" vs a 20-path manifest):** addressed proportionately. I confirmed from `g363.jobs` that per head the crossed cells (xinst `0,B` and `1,A`) occupy **20 output `.json` paths × 5 episodes = 100 crossed episodes**, not 100 files; A conflated episodes with files. The synthesis adopts the precise reading in §4 ("20 crossed output paths per head, five episodes each; it does not certify 100 files or their contents"), confirms the checksum file lists only the two trained heads, and designs prereg 1 to inspect the actual saved records (and capture prefixes if inputs are missing) rather than relying on the unverified count. It neither ignores the concern nor over-escalates an imprecision that R2 did not consider fabrication.

## 5. Machine-readable blocks and queue admission
- The `claims-jsonl` block is valid JSON, targets an existing id (C-0025), and only updates `status:"open"` and `notes` — no improper `supported`/`refuted`. The `next_free_claim_id` (C-0031) is untouched because S1 adds no new claims, which is correct for a design stage.
- All three `predictions` blocks are valid YAML with metric/direction/threshold/group/why (prereg 1: `first_action_switch_fraction`, above 0.5, two layouts; prereg 2: four vs-BCall differences, above 0; prereg 3: two C-0014 contrasts, above 0).
- **Runnability:** each prereg declares `Depends on: none` (only existing E-0010 artifacts and documented frozen models), stays within caps (prereg 1 ≤3 GPU-h, prereg 2 ≤6 GPU-h, prereg 3 ≤1 GPU-h; board time zero in all three — the 4.4–8.9 board-hour TurboVLA leg is correctly deferred as a separate future measurement), and carries a known-answer/sanity test (synthetic opposed-queue controls and factual-replay tolerance in prereg 1; the both-names scorer test in prereg 2; the zero-distance and synthetic-switch controls in prereg 3). The single-seed limitation is acknowledged explicitly in each (these are replays/queries over existing checkpoints, so the template's "≥3 seeds" does not apply, and uncertainty comes from a 20,000-draw task-cluster bootstrap). All three are admissible.

## 6. Readability and the PI brief
The synthesis body glosses every ID and term on first use (`replan`, `crossed`, `standard placement`, `ExpertP`, `BCall` as the deployed 12M head, C-0011/12/13/14/15/16/20/23, G-0004, G-0014) and avoids the jargon the reviews flagged (it writes "controller scaling" not "OSC," and never uses "HEF"). The **brief** has all expected sections, is in English (`human_language: en`), contains no evidence tags, JSON, or A/B labels ("The models differ…"), gives numbers with their baselines, and is honest about uncertainty ("In one unaudited simulation…", "The proposed explanations rest on reasoning only", and a correctly framed null). The one nit: the brief uses "crossed trials" without a one-line definition, which the prior iteration's brief did provide — but "crossed" is a project domain term (the charter's own position-swap focus), not an ID or abbreviation, so it does not meet the stage's reject bar.

## 7. Research overview
Correctly **absent**. The process rewrites the research overview only in S3/S4/S8; this is S1, so no `research-md` block is required, and item 7 ("if present") does not apply. `RESEARCH.md` already exists and is not due for rewrite here.

---

The synthesis is a faithful, non-overstated merge that incorporates the reviews' corrections (including both of R1's fatal flaws and the fabrication concern) and emits three complete, admissible preregs. I approve it.

```verdict
approved: true
issues: []
```