# Chapters

Newest first. A chapter is the iterations one digest summarizes. [← research status](../HISTORY.md)

<a id="chapter-3"></a>
## Chapter 3: Current chapter (no digest yet)

_iterations 16–20_

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0020](../iterations/0020-T04-S1/) | S1 diagnose · T04 | – | – | – |
| [0019](../iterations/0019-T02-S1/) | S1 diagnose · T02 | – | – | – |
| [0018](../iterations/0018-T01-S3/) ⚠ | S3 hypotheses · T01 | The low score on perturbed-start cells is now organised into a clear set of competing explanations split into "what goes wrong before the robot first lifts an object" and "what goes wrong after it lifts one", and we found that most failures happen after a lift. | D | +C-0045,C-0046,C-0047,C-0048,C-0049; 1 synthesis rejected |
| [0017](../iterations/0017-S3/) ⚠ | S3 hypotheses | We now have a way to measure whether individual Raspberry Pi and simulation disagreements recur, even when their average success rates are close. | S2 | +C-0050,C-0051,C-0052; 1 synthesis rejected |
| [0016](../iterations/0016-T03-S2/) ⚠ | S2 find problems · T03 | E-0023 (the forensic reconstruction of historical command-selection scores, testing C-0036) returned an incomplete result — the scoring keys were verified correct for all 390 variants, but the original selector choices cannot be recovered from E-0018's archives — so C-0036 (record mismatches inflate command-selection errors) remains hypothesized. | – | 1 synthesis rejected |

<details><summary><b>0018</b> · S3 hypotheses → D · T01 · brief</summary>

**What changed.** The low score on perturbed-start cells is now organised into a clear set of competing explanations split into "what goes wrong before the robot first lifts an object" and "what goes wrong after it lifts one", and we found that most failures happen after a lift.

**Question.** Why is the perturbed-initial-robot-pose family the weakest on the board (20 of 30 placements, versus 22 of 30 on the paraphrased-command family, one run per cell), and is that ranking even stable?

**Result.** We will label each saved failure trace by the first thing that went wrong — never lifted, lifted the wrong object, lifted the intended object then dropped it in carry, released it too early, held it stuck away from the goal, or still held it heading for the goal when time ran out — and also check whether a valid placement was simply scored as a failure. This costs no accelerator time if the recordings were saved; if they were not, it needs re-running the 30 board cells with extra logging (up to about twelve board-hours on the single Pi, which runs one job at a time).

**Why we think so.** This is reasoning over existing board logs, not a tested result. At least five of the ten perturbed-start failures followed some lift. We do not yet know which object was lifted or whether it was still held at the deadline.

**What would prove it wrong.** If most failures turn out to have never lifted anything, or if the same scenes fail at the same stage from the normal start too, the "perturbed start causes the loss" story is wrong.

**Disagreements.** One model emphasised the before-lift reach errors; the other emphasised the after-lift carry and release errors, including a stall in goal-directed transport. Both are kept.

**Next.** Run the no-accelerator trace screen, then a frozen-policy continuation from the exact cutoff to tell "ran out of time" apart from "stuck short of the goal"; the paired normal-versus-perturbed simulation (about four to six accelerator-hours) and the board repeat (up to twelve board-hours) are already queued.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0017</b> · S3 hypotheses → S2 · brief</summary>

**What changed.** We now have a way to measure whether individual Raspberry Pi and simulation disagreements recur, even when their average success rates are close.

**Question.** Do the same scenes reliably favor one system? Separately, when a reach returns to an object's usual slot, did the policy follow its recent motion or the nearby slot?

**Result.** Repeat the same scenes independently on both systems and compare disagreement across systems with disagreement within each. For grounding, compare two reaches arriving at the same pose from opposite directions, including a hand close to the usual slot but moving away. Change the object name under each history.

**Why we think so.** The calibration recorded 13 board-only successes and 15 simulation-only successes in 210 scenes tested once per system. The repeat comparison follows from probability theory. The motion and proximity mechanisms are reasoning only. An earlier single-seed simulation reported 82 named starts in 100 crossed trials, of which only 32 first lifted the named object.

**What would prove it wrong.** A precisely positive excess between systems would rule out run variation alone. Reliable name-directed reversals under opposing histories would weaken motion substitution.

**Disagreements.** One model prioritizes fresh board evidence. The other prioritizes replaying later approach decisions, whose saved inputs have yet to be verified.

**Next.** Check historical episode runtimes and one late record per layout at zero new rollout cost. Use those checks to size sequential board repeats and the matched-history simulation.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0016</b> · S2 find problems → … · T03 · brief</summary>

**What changed.** E-0023 (the forensic reconstruction of historical command-selection scores, testing C-0036) returned an incomplete result — the scoring keys were verified correct for all 390 variants, but the original selector choices cannot be recovered from E-0018's archives — so C-0036 (record mismatches inflate command-selection errors) remains hypothesized.

**Question.** In E-0018, the off-board evaluation testing four text models on LIBERO-Plus Spatial paraphrases against ten candidate robot commands, did a mismatch in the archived records cause any correct choice to be counted as an error?

**Result.** The answer key is correct for all 390 variants (0 key mismatches, verified by stable identifier). Re-scoring the saved board-panel picks under the verified key reproduces E-0018's original counts exactly — bge-base-en-v1.5 at 24/30, Qwen2.5-7B-Instruct at 22/30, all-MiniLM-L6-v2 at 22/30, gte-Qwen2-7B-instruct at 14/30 — with 0 items flipping and 0 verified false errors. But E-0018 archived only the chosen-command string for board-panel cells and nothing for the 360 held-out cells, so 1440 of 1560 decisions are unresolved and no choice was independently confirmed as the selector's original output. The hypothesis stays open.

**Why we think so.** The key verification is a deterministic check from stable benchmark identifiers, verified as correct. The panel re-scoring is not independent verification of original outputs. The audit round 1 for E-0023 is still failing (three blocking issues); no passing audit is supplied.

**What would prove it wrong.** A complete independent reconstruction of all 1560 decisions — requiring a fresh re-run of E-0018 to supply held-out predictions — with zero verified false errors and a passing audit would refute C-0036 for these runs.

**Disagreements.** Both models agree on the core finding. One model proposed several boundary-exploration problems outside T03's scope (temporal threshold of name-use loss, dose-boundary capacity argument, init-offset gradient) and two fatally flawed claims (gate-flip from few corrections, reader-pilot ceiling below 95%); all were dropped from this synthesis.

**Next.** S8 to record E-0023's limits (incomplete reconstruction, failing audit); 0 GPU-hours. The key decision at S8 is whether a fresh E-0018 rerun (to archive held-out predictions) is worth pursuing to resolve C-0036.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<a id="chapter-2"></a>
## Chapter 2: Diagnosing pose and language failures

_iterations 6–15_

**Chapter title.** Diagnosing pose and language failures

**In one paragraph.** The briefs and ledger show two benchmark weaknesses moving toward controlled tests. On LIBERO-Plus Spatial, the deployed policy completed 20 of 30 trials with perturbed arm starts and 22 of 30 Language trials, with one board run per case. The loop designed tests for whether starting pose causes failures and whether readers need scene information to recover paraphrased commands. The only new empirical findings in the briefs come from a selector-record reconstruction whose audit remains unresolved.

**Learned.** E-0023 (historical selector-score reconstruction) reported that all 390 paraphrase answer keys matched the benchmark task definitions. Regrading the 30 saved board-panel choices per selector reproduced the reported scores for all four selectors. Independent original choices were missing for all 1,560 selector decisions, so C-0036 (whether record mismatches inflated selector errors) remains open. The reconstruction has yet to pass audit.

**Tried and dropped.** No research direction was dropped in the supplied briefs.

**Direction changes.** The starting-pose work split into a same-scene simulation comparison and repeated board runs against the Language family. Two queued diagnostics compare the π0.5 teacher’s behavior and opening commands with the distilled policy’s. Shared failures would establish behavioral overlap. Establishing that the student learned the error from the teacher would require evidence from the supervision records.

**Open questions and next.** We don’t know yet whether start pose causes the board deficit. The cheapest next check is to inspect saved poses and traces before running the paired simulation and board repeats. We also don’t know which paraphrases uniquely specify a command. The next step is a blinded text-only reader panel, followed by a matched-image comparison on cases where multiple commands fit. The queued object-grounding tests still lack verified outcomes on steering after motion starts, which policies lift and place the named object, and whether steering weakens away from expert examples.

**Needs your attention.** E-0023 remains blocked after two audit fix rounds and needs your decision. Two non-blocking queue reviews are pending. E-0026 (image-assisted reader panel) points to a starting-pose experiment for its text-ambiguity labels. E-0027 (paired teacher rollouts) and E-0028 (opening-command comparison) need decision rules that require the comparisons needed to establish selective teacher failure or a shared opening-command error.

_Iterations 6–15 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0015](../iterations/0015-S7/) ⚠ | S7 run experiment · T03 | We now know the answer key E-0018 scored against was correct, but we **cannot** say whether bad records inflated its selector errors, because E-0018 never saved the evidence needed to check. For all 390 LIBERO-Plus Spatial paraphrases, the command each selector's pick was compared against exactly matches the benchmark's own canonical command, checked by tracing each item's stable id to its exact task definition (0 mismatches). Re-grading the 30 saved board-panel picks per selector reproduces E-0018's scores exactly. But confirming a "false error" (a correct pick scored wrong) needs a second, independent record of what each selector actually chose, and E-0018 saved none — so the hypothesis C-0036 ("bad records inflated the errors") stays open: neither shown nor ruled out. | S8 | E-0023 audit FAIL (2 fix) |
| [0014](../iterations/0014-T04-S1/) ⚠ | S1 diagnose · T04 | Thread T04 moves from an open question ("does the teacher also fail under init shift?") to two preregistered diagnostic experiments and a free prerequisite records check, with explicit guard rails on what behavioral co-failure can and cannot establish. | S1 | prereg E-0027; prereg E-0028; 1 synthesis rejected |
| [0013](../iterations/0013-T01-S1/) | S1 diagnose · T01 | We turned the low score for perturbed arm starts into two tests, one for the cause and one for whether the board ranking repeats. | S3 | prereg E-0024; prereg E-0025 |
| [0012](../iterations/0012-S7/) ⚠ | S7 run experiment | E-0022 full 40-job capture relaunched after partial capture (8/40 tasks) was cleared; sanity known-answer controls all 4 PASS (opposed→switch, duplicate→zero, sub-floor→non-hit, feature self-match→0). | S8 | E-0022 audit FAIL (2 fix) |
| [0009](../iterations/0009-T03-S1/) | S1 diagnose · T03 | We narrowed the diagnosis to one audit that can show whether the original evaluation counted correct choices as errors. | S2 | prereg E-0023 |
| [0008](../iterations/0008-T02-S1/) ⚠ | S1 diagnose · T02 | We identified that E-0026 (image-assisted reader panel) should focus on C-0031 and C-0035 — the two mechanistic hypotheses about scene-dependent reference and persistent omission — rather than the broader embedding-scoring angle, to yield sharper falsification conditions before reader results arrive. | S1 | prereg E-0026; 1 synthesis rejected |
| [0007](../iterations/0007-T02-S3/) | S3 hypotheses · T02 | We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible. | S1 | +C-0031,C-0032,C-0033,C-0034,C-0035,C-0036 |
| [0006](../iterations/0006-T01-S3/) ⚠ | S3 hypotheses · T01 | We now have a structured set of competing explanations for why the robot's weakest robustness family is "Robot-init" (scenes where only the arm's starting pose is perturbed), instead of one unexplained weakness; nothing new was measured this round. | S1 | +C-0037,C-0038,C-0039,C-0040,C-0041,C-0042,C-0043,C-0044; 1 synthesis rejected |

<details><summary><b>0015</b> · S7 run experiment → S8 · T03 · brief</summary>

**What changed.** We now know the answer key E-0018 scored against was correct, but we **cannot** say whether bad records inflated its selector errors, because E-0018 never saved the evidence needed to check. For all 390 LIBERO-Plus Spatial paraphrases, the command each selector's pick was compared against exactly matches the benchmark's own canonical command, checked by tracing each item's stable id to its exact task definition (0 mismatches). Re-grading the 30 saved board-panel picks per selector reproduces E-0018's scores exactly. But confirming a "false error" (a correct pick scored wrong) needs a second, independent record of what each selector actually chose, and E-0018 saved none — so the hypothesis C-0036 ("bad records inflated the errors") stays open: neither shown nor ruled out.

**What was run.** E-0023 re-checked E-0018's command-selection scoring with no model re-run (0 GPU). It rebuilt the correct answer for every paraphrase from the benchmark task files, compared it to E-0018's answer key, and re-graded the four selectors' saved board-panel picks. To count a false error it now requires two separate records — how E-0018 scored the item, and an independent record of the selector's original choice — and marks the item "unresolved" when the second is missing.

**Result.** Answer key correct for 390/390 variants. Board-panel accuracy reproduces exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B 14/30. Zero verified false errors — but this zero is "cannot be checked", not "checked and none found": 0 of all 1,560 selector decisions have the independent original-choice record needed, so every one is unresolved. The prereg predicted even one verified false error would support the idea; none could be verified either way.

**Checks.** The known-answer test passed (33/33). The decisive new check: a correct pick stored under a corrupted index is counted as exactly one verified false error **when** its independent original choice is supplied, and "unresolved" (zero) **when** that choice is withheld — the grader no longer credits a false error without the evidence for it.

**Caveats.** This corrects the earlier version, which figured and counted the zero as a demonstrated result. E-0018 saved only the final chosen-command text for the 30 panel cells — no raw ranking, candidate index, or per-item verdict — and nothing for the 360 held-out cells. So corrected held-out accuracy and whether any selector crosses the 95% deployment bar are undetermined, and even on the panel a mis-decoded or misfiled pick could not be detected. We reproduce the totals from the current saved files and link them to E-0018's own run logs, but cannot prove byte-identity with what E-0018 scored at the time. The one bookkeeping quirk (these tasks numbered one lower than the LIBERO-Plus catalog) is established and affects no score.

_E-0023 executed by claude. Codex audit: FAILED after 3 round(s); compute 0 GPU-h (measured). Interpretation happens in S8._

</details>

<details><summary><b>0014</b> · S1 diagnose → S1 · T04 · brief</summary>

**What changed.** Thread T04 moves from an open question ("does the teacher also fail under init shift?") to two preregistered diagnostic experiments and a free prerequisite records check, with explicit guard rails on what behavioral co-failure can and cannot establish.

**Question.** Does the π0.5 teacher — the model whose rollouts supplied BCall's distillation targets — also fail on the same LIBERO-Plus Spatial Robot-init cells where BCall scores 20 out of 30, and do both models share the same first-chunk under-correcting heading error from perturbed starts?

**Result.** Two experiments are preregistered: (1) a behavioral overlap and within-scene nominal-start comparison for the teacher on the 30 Robot-init cells, costing 0–8 GPU-h depending on whether a planned teacher simulation has already completed; (2) a cheap open-loop first-chunk command comparison — querying teacher and student commands from identical reset states without running full episodes — costing 0.3–0.5 GPU-h. A free CPU records check (whether the teacher's distillation labels covered perturbed starts) is a prerequisite that determines how to interpret both experiments.

**Why we think so.** The proposals are grounded in the structure of the problem and in prior board runs establishing BCall's per-cell outcomes; no teacher results on these cells exist yet, so both experiments are designs, not findings.

**What would prove it wrong.** If the teacher succeeds all ten BCall board failures from perturbed starts (experiment 1), inherited behaviour is refuted on this panel and the gap is student-specific. If both models emit target-directed first chunks from perturbed starts (experiment 2), the under-correction signature is absent and later failure modes become the priority.

**Disagreements.** Both models agreed on the core design and on the key limitation that shared failure does not prove supervision causality. The main resolved difference was experiment ordering, settled by conditioning on g360 completion status.

**Next.** Records check (free, CPU only), then run both preregistered experiments; total estimated cost 1–9 GPU-h. While they run, advance T04 to S3 to sharpen the mechanistic distinction between inherited policy brittleness and training-coverage gap, so the thread has a prepared interpretation for each outcome.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0013</b> · S1 diagnose → S3 · T01 · brief</summary>

**What changed.** We turned the low score for perturbed arm starts into two tests, one for the cause and one for whether the board ranking repeats.

**Question.** Does changing the arm’s starting pose cause the placement losses, and does the deployed policy consistently perform worse on these scenes than on the Language family?

**Result.** The deployed policy completed 20 of 30 placements with perturbed starts, compared with 22 of 30 Language placements in the same board evaluation, with one run per cell. Compare nominal and perturbed starts in identical simulated scenes and record the opening commands, actual gripper motion, and which object lifts.

**Why we think so.** This design is based on reasoning and existing logs. At least five of the ten perturbed-start board failures followed some lift. We don’t know yet which objects lifted or where those failures began. The cheapest check is to inspect the saved traces.

**What would prove it wrong.** A precise, small pose difference with the same scenes repeatedly failing at the same stage would undermine a material pose penalty. Comparable opening motion followed by later losses would undermine an opening-reach explanation.

**Disagreements.** One model prioritized screening the existing records. The other prioritized the paired simulation. They also differed on measuring ranking repeatability in simulation or on the board.

**Next.** Check the saved starts and traces without accelerator compute, then run the paired simulation for an estimated four to six graphics processing unit hours. Repeat both board families within twelve board-hours.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0012</b> · S7 run experiment → S8 · brief</summary>

**What changed.** E-0022 full 40-job capture relaunched after partial capture (8/40 tasks) was cleared; sanity known-answer controls all 4 PASS (opposed→switch, duplicate→zero, sub-floor→non-hit, feature self-match→0).

**What was run.** Full-scale capture of 40 tasks across all layouts to test experiment E-0022, comparing scorer behavior against known-answer controls after prior partial run failed.

**Result.** Sanity checks all 4 PASS; 40/40 tasks submitted and running; awaiting completion for scoring and final metrics.

**Checks.** Known-answer gate: opposed→switch (PASS), duplicate→zero (PASS), sub-floor→non-hit (PASS), feature self-match→0 (PASS). No deviations from prereg observed.

**Caveats.** Experiment still running; final metrics.json and results not yet available; GPU compute time pending job completion.

_E-0022 executed by claude. Codex audit: FAILED after 3 round(s); compute 0 GPU-h (self_reported). Interpretation happens in S8._

</details>

<details><summary><b>0009</b> · S1 diagnose → S2 · T03 · brief</summary>

**What changed.** We narrowed the diagnosis to one audit that can show whether the original evaluation counted correct choices as errors.

**Question.** In E-0018 (the off-board text-selector evaluation), did a mismatch between the benchmark’s intended command, the model’s original choice, and the saved records make any correct choices look wrong?

**Result.** Both models recommend reconstructing the scores item by item for all four selectors. The best reported selector, bge-base, matched the intended command on 79% of 360 held-out paraphrases in its reported run, against a 95% threshold for board testing. The audit also checks the 30 board-panel paraphrases separately.

**Why we think so.** The results log reports aggregate scores. The proposed diagnosis is based on reasoning alone, and we don’t know yet whether independent records of the original choices survive. The cheapest check is to inventory the archived outputs, candidate lists, and scoring records.

**What would prove it wrong.** Complete reconstruction with zero falsely recorded errors would rule out record mismatch as a source of apparent errors in these runs.

**Disagreements.** One model favored complete coverage from the start. The other favored beginning with a subset and expanding if it found a defect.

**Next.** Inventory and reconstruct the records, with up to two hours of elapsed time as a planning estimate, zero graphics processing unit hours, and zero Raspberry Pi time.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0008</b> · S1 diagnose → S1 · T02 · brief</summary>

**What changed.** We identified that E-0026 (image-assisted reader panel) should focus on C-0031 and C-0035 — the two mechanistic hypotheses about scene-dependent reference and persistent omission — rather than the broader embedding-scoring angle, to yield sharper falsification conditions before reader results arrive.

**Question.** Which of the competing mechanisms (scene-dependent reference resolution vs. persistent omission despite clear scenes) better explains the residual errors in paraphrase-to-command mapping, and what controlled experiments would distinguish them?

**Result.** A preregistered image-assisted reader panel (E-0026) on ambiguous items with rendered 3D scenes, comparing text-only vs. text+image readers across fresh model instances, designed to measure whether scene information resolves reference ambiguity (supports C-0031) or whether ambiguity persists despite visual clarity (supports C-0035).

**Why we think so.** The embedded predictions (C-0032, C-0034, C-0033) motivated case selection but were insufficient to isolate mechanism. E-0026 adds a direct manipulation — scene visibility — with strong controls: invariance checks on text-unique items, planted resolution and preservation items, and requirement that readers name the same scene fact to count as resolution. This reduces confounding from reader disagreement or image quality issues.

**What would prove it wrong.** (1) If fresh text-only readers drop below 0.70 on previously-confirmed text-unique items, the reader panel itself regresses. (2) If planted controls fail (resolution control < 0.80 image-arm unique-key rate, or preservation control < 0.80 multi-compat in both arms), the protocol cannot resolve ambiguity by design. (3) If both C-0031 and C-0035 show weak evidence (Δ ≤ 0.0 or residual multi-compat < 0.20), neither mechanism is supported and we return to S1.

**Disagreements.** None — the vote is unanimous on E-0026 design and the C-0031/C-0035 focus.

**Next.** Execute E-0026 (estimated ≤ 3 GPU-h, ≤ 6 wall-clock h after E-0024 completes) to test whether scene information resolves reference ambiguity. Sharpen mechanistic predictions of C-0031 and C-0035 in parallel (0 GPU-h, S3 work) so falsification thresholds are precise before results arrive.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<details><summary><b>0007</b> · S3 hypotheses → S1 · T02 · brief</summary>

**What changed.** We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible.

**Question.** When a text selector chooses the wrong robot command, could a reader uniquely recover the intended command from the same wording and ten choices?

**Result.** We don’t know yet. The best selector recovered 79% of commands across 360 paraphrases, below the 95% threshold for board testing. Both models recommend asking readers to mark every compatible choice before giving their best answer. This separates a correct guess from a uniquely justified choice.

**Why we think so.** A reported board comparison found 30 successes in 30 trials with the intended command and 24 in 30 with raw paraphrases. That shows the command matters on those trials. The proposed explanations for selector errors rest on reasoning only.

**What would prove it wrong.** If readers uniquely recover the key from the wording on selector errors, missing scene information cannot explain those cases. If several choices still fit a clear image, readers should identify a valid referent for each.

**Disagreements.** One model included a glossary in the primary test and interpreted persistent image disagreement as label noise. The proposed comparison measures glossary assistance separately and checks suspected key errors against source records.

**Next.** Collect three blinded judgments per item, or 1,080 judgments, using zero graphics-processing-unit hours and zero board-hours. Verify image availability before the follow-up.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0006</b> · S3 hypotheses → S1 · T01 · brief</summary>

**What changed.** We now have a structured set of competing explanations for why the robot's weakest robustness family is "Robot-init" (scenes where only the arm's starting pose is perturbed), instead of one unexplained weakness; nothing new was measured this round.

**Question.** Why does the deployed policy — a 9.5-million-parameter 8-bit vision encoder plus a 12-million-parameter action head, together "BCall" — succeed on only 20 of 30 Robot-init scenes on the robot (19/30 in simulation), its worst family?

**Result.** Eight mechanistically distinct explanations: the starting pose itself causes the failures (a faulty opening motion, a reach/clearance limit, or starts outside what training covered); the scenes are just hard; the episode times out; single-run luck; the larger teacher model it was distilled from fails the same way; or the small/quantized model. The one measurement that separates "the pose" from "the scene" is to change only the start pose while holding the scene fixed and compare outcomes.

**Why we think so.** Reasoning and prior results only. One verified benchmark paper reports perturbed robot starts as a general weakness across such models, and our robot, simulation and a larger baseline agree — but no audited experiment has yet isolated the cause here.

**What would prove it wrong.** If the same scenes fail just as often from the normal start, the pose is not the cause.

**Disagreements.** One model judged the free retrospective analyses sufficient and the small/quantized-model and single-run explanations already excluded; the other model and both reviews held that only new within-system and within-scene measurements can settle them — the latter view is adopted.

**Next.** A free check of which start poses and training records exist, then a within-scene paired simulation; a repeatable effect earns a sequential robot run at deployment timing. The simulation, repeats and continuations each need new runs; exact compute is set at preregistration.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

<a id="chapter-1"></a>
## Chapter 1: Iterations 1–5

_iterations 1–5_

**From reset plans to sustained grounding**

**In one paragraph.** The chapter began with a board failure: when the requested object occupied the other object’s usual slot, the deployed policy correctly switched its first lift in only 1 of 20 paired trials. The loop designed tests for whether the object name still steers the gripper after motion starts and whether larger policies share the failure. It also narrowed two separate questions about perturbed starting poses and paraphrased instructions. The new tests have no reported outcomes in the supplied records.

**Learned.** C-0003 (name-directed planning at reset) is supported by audited experiments. In the tested recipes, steering improved when training broke the association between the named object and its usual slot and emphasized early decision frames. C-0018 (steering across the approach) has weaker support. In one unaudited simulation run, 82 of 100 crossed trials started toward the named object, and 32 of those 82 first lifted it. C-0028 (repeatability of board–simulation disagreements) remains open. The two systems disagreed on 28 of 210 benchmark cases with one run per system per case.

**Tried and dropped.** E-0007 (expert-only fine-tuning) was dropped after an audited experiment found 16–32% standard placement success versus 100% for the frozen deployed policy.

**Direction changes.** The grounding work shifted from scoring plans at reset to replaying decisions after motion starts. The language work split into a blinded reader study and an audit of whether saved records were scored against the correct command.

**Open questions and next.** E-0020 (moving-command replay) tests whether changing only the object name redirects the next executable command. E-0021 (matched policy comparison) measures named lifts and placements for the π0.5 teacher and the 216-million-parameter TurboVLA on the same scenes. E-0022 (expert coverage) compares steering on matched student and expert approaches. For perturbed starts, the cheapest check is to inventory saved poses before comparing nominal and perturbed starts in the same scenes. For paraphrases, the best reported selector recovered 79% of 360 commands against a 95% board-testing threshold. We don’t know yet what readers can recover from text alone. The plan is to collect three blinded judgments per item, check image availability, and reconstruct the historical scores in E-0023 (selector record audit).

**Needs your attention.** Nothing.

_Iterations 1–5 · written by codex from the checked briefs._

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0005](../iterations/0005-S1/) ⚠ | S1 diagnose | We now have a test for when the object name stops steering the robot and a separate comparison for which policies share the failure. | S3 | prereg E-0020; prereg E-0021; prereg E-0022; graveyard G-0014 |
| [0004](../iterations/0004-S2/) ⚠ | S2 find problems | Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably. | S1 | +C-0018,C-0024,C-0025,C-0026,C-0027,C-0028,C-0029,C-0030; 1 synthesis rejected |
| [0003](../iterations/0003-S5/) ⚠ | S5 adversarial review | – | S2 | – |
| [0002](../iterations/0002-S4/) ⚠ | S4 solution | – | S5 | +C-0019,C-0020,C-0021,C-0022,C-0023; 1 synthesis rejected |
| [0001](../iterations/0001-S3/) | S3 hypotheses | – | S7 | +C-0011,C-0012,C-0013,C-0014,C-0015,C-0016,C-0017 |

<details><summary><b>0005</b> · S1 diagnose → S3 · brief</summary>

**What changed.** We now have a test for when the object name stops steering the robot and a separate comparison for which policies share the failure.

**Question.** Once the gripper starts moving, does changing the requested object redirect its next command? Do the π0.5 teacher and the larger TurboVLA policy lift and place the requested object on those same scenes?

**Result.** The first experiment restores a moving decision and changes only the name. It scores the first action that can reach the robot after previously queued actions finish. Repeating the comparison just before closure can reveal a later wrong turn.

**Why we think so.** In one unaudited simulation, 82 of 100 crossed trials began toward the named object. Only 32 of those 82 produced a named first lift. Those counts motivate the experiment. The proposed explanations rest on reasoning only.

**What would prove it wrong.** If the expert reliably redirects one action on the same states and the student produces identical commands under both names, the student shows no name control at those tested decisions. If the expert also gives ambiguous commands, the one-action test is inconclusive.

**Disagreements.** The models differ on whether one action reveals the choice and how much trajectory correlations explain. We will measure both one-action and eight-action responses.

**Next.** Check one saved record per layout. Replay should take about one graphics processing unit hour, capped at three with new capture. The larger-model comparison is estimated at two to four additional hours, with no board time.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0004</b> · S2 find problems → S1 · brief</summary>

**What changed.** Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably.

**Question.** Without proposing methods, which problems in the on-board instruction-grounding and deployment work are most worth testing next?

**Result.** The top question is whether changing only the object name on a state the robot reaches *after it has begun moving* redirects its next command. Next is a matched behavioral baseline of the π0.5 teacher and the larger 216-million-parameter TurboVLA baseline on the exact "crossed" trials (the named object sits in the other object's usual place), to see whether the name-following failure is shared across bigger models. The language gap is split into whether a person can even identify the intended command from a paraphrase versus whether small text models can.

**Why we think so.** In an active single-seed, not-yet-audited simulation the head starts toward the named object on 82 of 100 crossed trials but only 32 end in lifting it; on the real board its 8-step reset plans steer to the correct named object on 0.84 and 0.81 of paired instructions in the two layouts (a fixed-frame hardware replay). The closed-loop lift result is simulated, not deployed.

**What would prove it wrong.** If a prompt swap on the same reproduced state leaves the next command unchanged, the name no longer controls there; if repeated runs show board and simulation disagree only as much as a system disagrees with itself, there is no board-specific failure to chase.

**Disagreements.** One model treated board and simulation as equivalent; the other found 28 of 210 cells disagreed on a single run each — a sub-one-GPU-hour pilot resolves it. The claim that the crossed-cell failure is a hard ceiling is not established and was removed.

**Next.** Replay the first eligible post-reset decision under both names (≈ 1 GPU-hour if saved inputs survive), then run the teacher and 216M baselines on the crossed cells (≈ 2–4 GPU-hours, no training).

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

⚠ = worth a second look (disagreement, kill, failed audit, rejected synthesis or claim, guard note, human input).
