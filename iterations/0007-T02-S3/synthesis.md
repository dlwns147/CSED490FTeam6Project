The best tested text selector recovered 79% of intended commands on 360 LIBERO-Plus Spatial paraphrases, below the 95% threshold for board testing. No matched human judgments were reported, so the selector score leaves open how often the wording uniquely identifies the command. [OBS:context/latest_results.md] The most informative next measurement is to give independent readers the same paraphrase and ten choices, then ask which choices fit before asking for their best choice. A correct guess and a uniquely justified answer have different scientific implications. [INFER]

## 1. Convergent

**C-0029 (whether the intended command is identifiable from text alone)** matters on the board. In E-0017 (the board comparison of three instruction forms), the same frozen policy succeeded on 30/30 cells with the intended training command, 24/30 with the original paraphrase, and 23/30 with a command retrieved by MiniLM, with one episode per cell per arm. Only 1/8 incorrect retrievals led to success. These results establish the value of supplying the intended command on those cells. They leave the causes of individual retrieval errors unresolved. [OBS:context/latest_results.md] [INFER]

In E-0018 (off-board selection among ten canonical commands), the reported exact-command accuracies on 360 off-panel paraphrases were 79% for bge-base, 72% for Qwen2.5-7B as a constrained chooser, 63% for all-MiniLM, and 38% for gte-Qwen2-7B. The paraphrases can change how an object is described, while the candidate commands distinguish spatial relations. The aggregate scores contain no item-level evidence that separates a misunderstood description from a reversed relation. [OBS:context/latest_results.md] [INFER]

Both candidates retain four possibilities. Some descriptions may need a scene fact. On textually resolvable items, a selector may mishandle either an equivalent object description or the relation connecting objects. Finally, a scoring discrepancy may account for some apparent errors. These mechanisms can occur on different items in the same panel. [SPEC]

**Highest discrimination per graphics-processing-unit (GPU) hour.** Use three independent readers on each of the original 360 off-panel items. Give each reader the original paraphrase and all ten candidate strings in randomized order. Blind readers to the task identifier, benchmark key, selector output, robot outcome, and one another’s answers. Collect the complete compatible set, allowing “none,” a forced best choice, and the phrase that justifies the judgment. Use the original inputs without a glossary for this first pass. The cost is **1,080 reader–item judgments, zero GPU-hours, and zero board-hours**. Reader time per judgment is unknown. [INFER]

The primary item score is **unanimously unique recovery**: all three readers independently mark the keyed command as their sole compatible choice. Report its fraction over all 360 items alongside reader–reader agreement, forced-choice accuracy, key inclusion among several choices, and split judgments. Break results down by base task, bge-base correctness, and the later 240-training/120-test partition. Keep the separate 30-cell board panel distinct and cluster uncertainty by base task. The 95% threshold governs selector eligibility. Human recovery and image effects are measurements with their own uncertainty. [OBS:context/latest_results.md] [INFER]

## 2. Divergent

| Source | Contribution retained from review |
|---|---|
| A | **C-0032 (information retained in frozen embeddings)** separates the text representation from the rule that ranks commands. Test a prespecified alternative score on held-out items with the same embeddings and all ten choices. Recovery would demonstrate usable information and open a low-compute scoring option. One unsuccessful probe only bounds that rule. [INFER] |
| A | Inspect saved selector outputs for recurring candidate substitutions, including inverse relations, before commissioning new model runs. This costs approximately zero GPU-hours if item-level outputs are available. Use the patterns to select controlled comparisons. Identical wrong choices can arise from different misunderstandings. [INFER] |
| A | A stronger unaided text reasoner and a separate description-to-name glossary probe give complementary comparisons. Reasoner success alone cannot distinguish composition from a weak scoring rule. A glossary that restores plain matching on held-out items would identify a narrower lexical opportunity. Also retain sampling variability and selector configuration as audit checks. [INFER] |
| B | **C-0035 (distinguishing detail omitted)** predicts that several commands fit even when the matching scene is visible. Readers must identify a valid referent for each interpretation. A source key can be correctly recorded and still designate just one of several admissible answers. Such items could be evaluated for compatibility with a set of commands. [SPEC] |
| B | For lexical errors, compare a reader-verified noun-phrase substitution with an equally substantial edit elsewhere. For relational errors, reverse target and landmark roles while preserving vocabulary, and verify that both correct answers occur among the ten choices. These contrasts identify which change affects the selector. [INFER] |
| B | For unanimous non-key choices, reconstruct the source task, candidate identifiers, saved prediction string and score. A reproducible discrepancy identifies a scoring error. For ambiguous items, first verify that a corresponding image exists and clearly shows the relevant objects. [INFER] |

## 3. Conflicts

| Disputed inference | Cheapest resolving action and cost |
|---|---|
| A’s primary reader condition includes a glossary. B’s condition measures recovery from the selector’s original inputs. | Measure unaided recovery first. On reader-qualified items, test the glossary separately and report the change. The primary pass costs 1,080 judgments. The glossary comparison costs additional annotation and approximately zero GPU-hours for plain matching. The results log does not document an existing glossary. [OBS:context/latest_results.md] [INFER] |
| A interprets persistent image-assisted disagreement as label noise. B allows missing detail, and the reviews also identify occlusion and reader error. | On selected ambiguous items, compare fresh blinded image readers with fresh blinded text-only readers on the **same** items. This controls for increased agreement on a second sample selected for initial disagreement. Record the change in unanimously unique recovery and the visual fact or alternative referents readers identify. Trace unanimous non-key cases to source. These checks cost reader and record-inspection time, zero GPU-hours with existing images, and no board time. Image availability is unverified. [INFER] |
| A assigns a high prior to a weak similarity score. The chooser’s failure also admits a compositional explanation, and the selector ranking does not isolate either cause. | On reader-unique errors, compare a held-out scoring probe at fixed embeddings and candidates with valid role-reversal pairs. Saved-score analysis requires approximately zero GPU-hours. Frozen-selector inference cost depends on the number of pairs and is unmeasured. [INFER] |

## 4. Dropped

- **Invalid primary inference.** Glossary-assisted success cannot establish identifiability from the original wording. Scene-based candidate restriction likewise changes the available information and is excluded from the fixed-embedding comparison. Both interventions remain interpretable as separately labeled conditions. [INFER]
- **Invalid artifact verdict.** Persistent disagreement with a key is insufficient to diagnose label noise. A script crash followed by a rerun on the same data and prompt provides no direct evidence of a wrong identifier, an unstable ranking, or an incorrect score. [OBS:context/latest_results.md] [INFER]
- **Unsupported causal attributions.** The 7-billion-parameter chooser’s vocabulary knowledge was never independently tested. Five lexical cases among eight simulation-reproducible *policy* failures provide indirect motivation only. Neither a saved wrong choice nor the canonical-command board gain identifies the cause of a selector error. [OBS:context/latest_results.md] [INFER]
- **Unsupported precision and scope.** The log reports an interval of 66–90% around bge-base’s 79% estimate without specifying its construction here. Its width cannot be attributed to a small panel from this record. Reader difficulty also cannot establish an absolute ceiling for every text method or an in-budget robot policy. No fabrication or graveyard duplicate was identified, and no direction is killed. [OBS:context/latest_results.md] [INFER]

## 5. Ranked shortlist and discrimination table

The ranking gives priority to tests that change the interpretation of the benchmark or reuse existing outputs. Priors express plausibility before the proposed measurements. Each row gives a predicted signature on affected items, so several rows can hold across the panel. [INFER]

| Rank and hypothesis | Prior and reason | Original text → clear matching image | Distinguishing test and falsifying outcome | Implication if borne out |
|---|---|---|---|---|
| 1. **C-0031, scene-dependent reference** | Medium. A description can depend on object location, but ordinary word meaning may suffice. [INFER] | Several choices fit the text. Image readers converge on the key more often than fresh text-only readers and identify the resolving fact. [SPEC] | Unique unaided recovery on suspected cases, or persistent alternatives despite clearly visible decisive relations, defeats the scene explanation on those cases. [INFER] | Separate scene-grounded reference from text-only recovery. [INFER] |
| 2. **C-0032, frozen-embedding scoring failure** | Medium. The commands are confusable, but differences between selectors do not show where information was lost. [INFER] | Readers uniquely identify the key without an image. [SPEC] | On identical frozen embeddings, test held-out accuracy against the original similarity rule. Recovery toward 95% supports the scoring explanation. A precise shortfall excludes the proposed rule as a route to eligibility. [INFER] | A different scoring rule could use the existing representation. [INFER] |
| 3. **C-0033, lexical mismatch** | Medium for selective wording sensitivity, lower for a glossary closing the entire gap. The board comparison concerns the downstream policy. [INFER] | Readers can justify the key from text. An image adds little on these items. [SPEC] | Simplifying only the referring phrase should restore more keyed choices than the matched control edit. No selective recovery weakens the mechanism. Separately test whether glossary substitution plus plain matching reaches 95%. [INFER] | Quantify robustness to equivalent descriptions and the scope of a glossary. [INFER] |
| 4. **C-0034, relational composition failure** | Medium. Relations distinguish the options, but no role-specific error counts are available. [INFER] | Readers identify the key and distinguish a valid reversal without an image. [SPEC] | With familiar nouns, the selector repeats its choice or chooses the inverse when roles reverse. Reliable tracking on qualified error pairs and no excess inverse choices weaken this account. A stronger text reasoner is a secondary comparison. [INFER] | Evaluate relational grounding independently of vocabulary. [INFER] |
| 5. **C-0035, omitted distinguishing detail** | Low. No supplied example demonstrates two interpretations valid in a clear scene. [INFER] | Multiple choices persist, with reproducible referents for at least two interpretations. [SPEC] | A specific phrase or visible fact that uniquely eliminates each alternative falsifies omission on that item. An unclear view is inconclusive. [INFER] | Report admissible-command sets where justified. [INFER] |
| 6. **C-0036, answer-key or scoring mismatch** | Low for a specific mismatch. One rerun is documented, with no demonstrated scoring fault. [OBS:context/latest_results.md] | Readers may converge on the same non-key command with either input. A correctly saved answer may also have received an incorrect score. [SPEC] | Reconstruct the association and reproduce the discrepancy. Exact reconstruction of the original key and score excludes a mismatch for the checked record. Compare corrected scores and task-clustered uncertainty before attributing any aggregate gap to artifacts. [INFER] | Correct affected records and reassess selector comparisons. [INFER] |

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0031","kind":"hypothesis","title":"Scene facts resolve ambiguous references","statement":"Some LIBERO-Plus Spatial paraphrases permit multiple canonical commands from text alone because choosing the intended command requires locating the described object in the matching scene.","status":"hypothesized","evidence":[],"parents":["C-0029"],"predictions":["On items initially admitting at least two commands, fresh readers given a clear matching image more often unanimously identify the key as the sole compatible command than fresh text-only readers, and identify the resolving scene fact."],"falsified_by":"A unique textual justification for the key or reproducible alternatives that survive a clear view of the relevant scene facts defeats the proposed scene dependence on the checked item.","source":"both"}
{"op":"add","id":"C-0032","kind":"hypothesis","title":"Similarity scoring misses encoded command distinctions","statement":"On some human-resolvable LIBERO-Plus Spatial paraphrases, frozen selector embeddings retain command distinctions that the original similarity ranking fails to recover.","status":"hypothesized","evidence":[],"parents":["C-0029"],"predictions":["A prespecified alternative score evaluated on held-out items with identical embeddings and all ten candidates improves exact-command accuracy over the original ranking; 95% is the separate threshold for board eligibility."],"falsified_by":"A precise nonpositive held-out gain excludes recovery by the tested alternative score, while an upper accuracy bound below 95% excludes eligibility for that rule alone.","source":"A"}
{"op":"add","id":"C-0033","kind":"hypothesis","title":"Equivalent object descriptions disrupt command selection","statement":"On some uniquely text-resolvable LIBERO-Plus Spatial paraphrases, changing how the object is described causes a frozen selector to rank an incorrect command first.","status":"hypothesized","evidence":[],"parents":["C-0029"],"predictions":["Reader-verified simplification of the object phrase restores more correct choices than an equally substantial meaning-preserving edit outside the phrase.","If a deterministic description glossary suffices for eligibility, substitution followed by plain matching reaches at least 95% held-out exact-command accuracy."],"falsified_by":"No selective recovery with adequate precision on qualified selector errors defeats the tested lexical explanation, and accuracy below 95% falls short of eligibility for the glossary rule.","source":"both"}
{"op":"add","id":"C-0034","kind":"hypothesis","title":"Selectors confuse spatial relational roles","statement":"Some tested text selectors fail on uniquely recoverable LIBERO-Plus Spatial commands because they miscompose the described target and its spatial relation to a landmark.","status":"hypothesized","evidence":[],"parents":["C-0029"],"predictions":["On verified pairs with familiar nouns and both reversed-role answers present among the ten choices, selectors repeat a choice or systematically choose the inverse even though readers correctly switch."],"falsified_by":"Reliable tracking of both role assignments on matched error cases together with no excess inverse choices defeats the tested role-confusion explanation.","source":"both"}
{"op":"add","id":"C-0035","kind":"hypothesis","title":"Paraphrases omit a distinguishing scene detail","statement":"Some LIBERO-Plus Spatial paraphrases omit a distinction needed to select one command even when readers can see the relevant objects and landmarks.","status":"hypothesized","evidence":[],"parents":["C-0029"],"predictions":["Independent readers identify at least two compatible commands on the same clear scene and provide a valid referent for each interpretation."],"falsified_by":"A reproducible phrase or visible fact that eliminates every alternative and leaves only the keyed command falsifies omission on the checked item.","source":"B"}
{"op":"add","id":"C-0036","kind":"hypothesis","title":"Record mismatches inflate command-selection errors","statement":"Some apparent LIBERO-Plus Spatial selector errors arise from a mismatch between the source command, scored candidate identifier, or saved prediction.","status":"hypothesized","evidence":[],"parents":["C-0029"],"predictions":["Independent reconstruction finds at least one specific record discrepancy and correcting it changes the affected item score."],"falsified_by":"Exact reproduction of the source command, candidate mapping, prediction string and original score excludes a record mismatch on the checked cases.","source":"both"}
```

```threads
threads:
  - problem: C-0002
    key_hypothesis: C-0003
    key_solution: C-0021
    why: "The audited reset-frame effect gives the proposed slot-position penalty a matched behavioral baseline."
  - problem: C-0024
    key_hypothesis: C-0014
    key_solution: C-0023
    why: "Comparing prompt responses on expert and student approach states tests the coverage explanation behind learner-state relabeling."
  - problem: C-0027
    key_hypothesis: null
    key_solution: null
    why: "The ledger records weak performance under perturbed initial poses without a corresponding mechanism or solution claim."
  - problem: C-0029
    key_hypothesis: C-0031
    key_solution: null
    why: "Independent readers can establish where scene information resolves a command before the project selects a remedy."
```

~~~brief
**What changed.** We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible.

**Question.** When a text selector chooses the wrong robot command, could a reader uniquely recover the intended command from the same wording and ten choices?

**Result.** We don’t know yet. The best selector recovered 79% of commands across 360 paraphrases, below the 95% threshold for board testing. Both models recommend asking readers to mark every compatible choice before giving their best answer. This separates a correct guess from a uniquely justified choice.

**Why we think so.** A reported board comparison found 30 successes in 30 trials with the intended command and 24 in 30 with raw paraphrases. That shows the command matters on those trials. The proposed explanations for selector errors rest on reasoning only.

**What would prove it wrong.** If readers uniquely recover the key from the wording on selector errors, missing scene information cannot explain those cases. If several choices still fit a clear image, readers should identify a valid referent for each.

**Disagreements.** One model included a glossary in the primary test and interpreted persistent image disagreement as label noise. The proposed comparison measures glossary assistance separately and checks suspected key errors against source records.

**Next.** Collect three blinded judgments per item, or 1,080 judgments, using zero graphics-processing-unit hours and zero board-hours. Verify image availability before the follow-up.
~~~

~~~research-md
# Grounding robot instructions on Raspberry Pi 5 — research overview

## Problem

A robot policy distilled from π0.5 uses a 9.5-million-parameter, 8-bit vision encoder on a Hailo-8L accelerator and a 12-million-parameter action head. Two instruction failures matter for deployment. When familiar objects exchange positions, the robot often reaches toward the usual slot. When a familiar command is paraphrased, the robot may receive the wrong command even before movement begins.

## What is established

C-0001 (board calibration), tested in audited experiment E-0001 (fresh Spatial evaluation), reports 81.9% family-weighted success on 210 cells, one episode per cell. Board performance was 1.0 percentage point below float simulation, with an interval from 5.7 points below to 3.8 above. The result was inconclusive against the prespecified performance floor.

C-0003 (name-directed plans at reset), tested in audited experiments E-0002 (paired versus unpaired instructions) and E-0003 (decision-frame weighting), finds that breaking the usual slot association and emphasizing early decision frames together improved the first eight actions. Across three seeds, directed switches occurred on 41–54% of fresh frames versus 0–6% with slot-consistent data at the same weighting. At ordinary weighting, matched within-scene name pairs added less than the tested ten-point margin.

E-0004 (mixed expert supervision) retained standard placement on 50/50 trials but gained only two percentage points in closed-loop switching over the slot-consistent control. E-0007 (expert-only fine-tuning) reduced standard placement to 16–32% versus 100% for the deployed baseline on 50 trials per arm. These audited results distinguish early target selection from successful execution.

## Current hypotheses

C-0029 (paraphrase identifiability) remains open mechanistically. E-0017 (board instruction comparison) reported 30/30 successes with the intended command, 24/30 with raw wording and 23/30 with retrieval. E-0018 (off-board command selection) reported at best 79% exact recovery on 360 paraphrases against 95% required for board testing. These are reported measurements. Human recoverability remains unknown.

Six explanations remain hypothesized. C-0031 (scene-dependent reference) predicts a clear image resolves competing readings. C-0035 (omitted detail) predicts readers can still demonstrate two valid referents. C-0033 (lexical mismatch) predicts selective recovery after simplifying the object phrase. C-0034 (relational role confusion) predicts errors when target and landmark roles reverse. C-0032 (embedding scoring failure) predicts a different score can recover choices on held-out frozen representations. C-0036 (record mismatch) requires a reproducible discrepancy in the source key or score.

For crossed objects, E-0010 (corrected-history training mixture) reported that 82 of 100 crossed trials began toward the named object and only 32 of those produced a named first lift. This single-seed simulation lacks a passing audit. Changing eligibility across approach windows limits conclusions about individual reversals. E-0009 (three-seed history correction) reported stronger reset switching with unresolved provenance. E-0013 (hardware reset replay) reported switch rates of 84% and 81% across two layouts, within 0.8 percentage points of float on tested frames.

C-0019 (separate heading and motor supervision), C-0021 (slot-position penalty) and C-0023 (learner-state relabeling) remain proposed solutions with speed-matched, zero-penalty and expert-state controls, respectively. C-0020 (heading composition) and C-0022 (later-frame weighting) remain open questions.

## Tried and dropped

Expert-only training lost motor competence. Camera-frame correction and the quantization derivative test failed. The style-matched reference teacher missed the named object, destination prediction failed qualification, and auxiliary target-position supervision left behavior unchanged. Feature-exchange, destination-intervention, tangent-response and coarse identity probes lacked resolving power. One-step solving showed a board success cost in the point estimate, deadline scheduling lacked a predictive timing signal, and shifted labels missed the tested delay benefit. The principal investigator closed hybrid board/server execution.

## Open questions and next step

First collect 1,080 independent text judgments on the 360 paraphrases, with no glossary and zero graphics-processing-unit or board-hours. Compare fresh text-only and image-assisted readers on ambiguous cases where matched images qualify.

The main thread’s cheapest grounding check is a paired name change at the first executable replan, roughly one graphics-processing-unit hour if inputs survive. Matched π0.5 and TurboVLA crossed-object baselines remain unmeasured. E-0006 (reported deployment-timed Spatial comparison) put the small head 2.9 points above the 216-million-parameter TurboVLA on 210 cells. Initial-pose sensitivity, recurrence of 28 board/simulation disagreements, and the 9–11-point moving-belt delay cost remain unresolved.
~~~