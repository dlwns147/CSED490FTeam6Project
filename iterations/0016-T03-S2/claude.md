I now have a complete picture. Let me produce the S2 problem discovery output.

---

# S2 Problem Discovery — Thread T03 / Iteration 16
## Boundary Exploration Lens

**Summary.** This thread (T03) owns C-0036: the hypothesis that record mismatches in the off-board command-selection evaluation (E-0018) inflate apparent error rates. Applying the boundary exploration lens, I examined all accumulated experimental results to find where the instruction-grounding and command-selection pipeline breaks down structurally. The clearest new finding from this lens is that text-based canonicalization scaling fails non-monotonically — 7-billion-parameter (7B) models perform worse than 110-million-parameter (110M) models on the benchmark's spatial-relation disambiguation task — implying that parameter count is not the operative resource for crossing the 95% board-eligibility threshold. I also trace the specific downstream results that change if E-0023 finds record mismatches in E-0018, since the board-panel score is sensitive to even one or two corrections. Confidence in the scaling-failure finding is high (direct experimental evidence from E-0018); other candidates below are moderate (require a cheap new check) to low (specification of a speculative boundary).

---

## T03 Scope: Downstream Dependencies of E-0018 Records

Before listing candidates I address the specific task from the previous iteration's vote: tracing which downstream conclusions reuse the same records so any audited correction can propagate.

**E-0018 structure.** E-0018 tested four text selectors on 390 LIBERO-Plus Spatial language variants: 360 held-out variants and a 30-variant board panel. The archived records per item are: (a) the paraphrase text, (b) the ten candidate command strings, (c) the selector's output, and (d) the saved prediction and binary verdict. [OBS:context/latest_results.md]

**Downstream uses, ordered by sensitivity:**

1. **E-0017 Retrieved arm (board; 23/30 MiniLM retrievals, gate ≥26/30).** E-0017 used the same all-MiniLM-L6-v2 model on the same 30 Language-family board cells. If E-0018's MiniLM records contain false errors on those 30 cells, the same scoring script applies to E-0017's retrieval records. The Retrieved arm failed its gate by 3 items. A verified false error on even one of those 3 disagreeing items would flip the E-0017 verdict from "gate fails" to "gate passes." [OBS:context/latest_results.md] [INFER]

2. **C-0029 status ("no method reaches 0.95").** The claim that all tested selectors fall below board-eligibility [OBS:knowledge/claims.jsonl] relies on bge-base at 0.79 held-out. Correcting individual items shifts accuracy by ±(1/360) ≈ ±0.3 points per item. Crossing 0.95 from 0.79 requires correcting approximately 58 items — plausible only if there is a systematic mismatch, not incidental ones. The claim is robust to small-count corrections. [INFER]

3. **Paraphrase training data split.** The spatial_lang_split.json (240/120/30 train/held-out/panel) was prepared for the Q-Pi31 recipe. If E-0018 records misidentified the source command for some variants, the error analysis (which paraphrases are hard) could be distorted. The policy itself was trained on π0.5's executed actions under each paraphrase, not on the selector's choice, so the policy training labels are unaffected; the analysis of model errors would update. [OBS:context/latest_results.md] [INFER]

4. **Board eligibility decision.** The conclusion "retrieval is not the deployable fix" is based on E-0018's failing the 0.95 threshold. As noted under C-0029, small-count corrections cannot cross this threshold from 0.79 for bge-base. The E-0017 board panel (30-item) is the more sensitive downstream result. [INFER]

**Working conclusion.** The E-0017 MiniLM board-panel score is the most action-sensitive downstream dependency. Any verified false error on the board panel should trigger an immediate check of the E-0017 Retrieved arm's item-level records. The held-out 360-item accuracy numbers are robust to low-count corrections.

---

## Candidate Problems

### CP-1 (kind: question) — Temporal threshold of instruction-signal loss during closed-loop execution

**Statement.** The observation that name-conditioned plans are not sustained through replanning (C-0005: 0 slotward-start episodes recover; C-0013: recent motion substitutes for the name) and the open question C-0025 (does the name steer after motion starts) motivate a more specific boundary question: at which control step or replanning window does the name signal drop to chance level, and is this transition a sharp threshold or a smooth decay?

**Evidence.** C-0005 (supported): on crossed cells, UNP ρ=0 initiates toward the named object in 32% of first windows (steps 0–8), but later windows show 22/19/24% (not monotone) — the per-window data already exist in the P-MIX trajectory analysis (g357 dumps) [OBS:knowledge/INDEX.md] [OBS:context/selection_line_queue.md]. C-0013 (hypothesized) ascribes this to recent motion as a name substitute. The running experiment E-0020 targets C-0025 (whether the name steers after motion) but does not directly measure the step at which influence crosses chance. [OBS:STATE.yaml] [INFER]

**Scientific significance.** If name influence decays over a few replanning windows, the problem is about the temporal receptive field of the instruction signal — a training-data coverage question (at which steps in a training episode was the name the informative signal?). If name influence drops sharply at a specific step (e.g., after the gripper reaches a threshold proximity to any object), it is an architectural constraint: the visual feature of object proximity may dominate the name signal beyond that point. The distinction determines whether the fix is data-distributional (cover more replanning scenarios) or architectural (change how instruction and visual features compete). [INFER]

**Fundamental vs. engineering.** The sharp-vs.-smooth question is fundamental: a sharp threshold would locate a specific architectural constraint; a smooth decay would indicate a data-coverage deficit that can be gradually improved.

**Closest existing work.** C-0013 and C-0025 in the ledger address the mechanism and the basic question. The step-resolved temporal characterization is not addressed by any existing claim or any verified paper in the literature list. The copycat-agent analysis (arXiv:2010.14876, "Fighting Copycat Agents in Behavioral Cloning from Observation Histories," verified in refs.jsonl [OBS:knowledge/literature/refs.jsonl]) addresses spurious cues in observation history but not the temporal threshold of instruction override.

**Uncertainty.** This becomes a non-problem if E-0020 finds that the name never steers after motion starts even at step 1, in which case the question collapses to an absence of name-use rather than a threshold.

**Cheapest experiment.** Using the existing g357 state/feature dumps from P-MIX (which include per-step trajectory data), compute the per-window heading-toward-named fraction for all 8-step windows across all crossed-cell episodes, separately for initially name-directed and slot-directed starts. No new rollouts needed. If the per-window named-heading fraction on initially named-directed episodes shows a step-change at a specific window, that locates the threshold. Estimated cost: ~0 GPU-h (analysis only). [SPEC]

---

### CP-2 (kind: problem) — The minimum viable dose for name-conditioning may always exceed the motor-forgetting threshold within the BCall architecture

**Statement.** C-0003 (supported) establishes that both a decorrelated training distribution (ρ=0) and a minimum decision-frame supervision dose are necessary for name-conditioned reaching. The boundary question not addressed by C-0003 is: within the 12M BCall architecture, is there any dose level that simultaneously achieves name-conditioning (C_plan ≥ 0.60) and motor retention (nominal placement ≥ 90%)? The P-PHASE result (gate 1 fails: C_plan 0.37/0.46 at 12.5% dose, motor-retained) and the expert-only result (C_plan 0.52/0.44 at 50% dose, motor collapsed) together define a range where neither end achieves both.

**Evidence.** C-0003 (supported): 50% dose reaches C_plan 0.52/0.44 but causes motor forgetting (P-CONF-2 verdict: 177/200 timeouts) [OBS:knowledge/INDEX.md]; P-PHASE gate 1 at 12.5% dose reaches C_plan 0.37/0.46 with motor retained but gate failed; P-MIX at 12.5% reaches C_plan 0.34/0.10 [OBS:context/selection_line_queue.md]. No intermediate dose (between 12.5% and 50%) has been tested. [INFER]

**Scientific significance.** If the minimum viable dose for name-conditioning is always above the motor-forgetting threshold for a 12M head, the architecture cannot solve the name-conditioning problem without structural change — not more data, not better training, but a different separation of name-use and motor-execution pathways. This is a capacity boundary of the current approach, not an optimization difficulty. [INFER]

**Fundamental vs. engineering.** Both. The existence of a gap between the name-conditioning threshold and the motor-forgetting threshold is fundamental (a consequence of how the 12M head represents both instruction-conditioning and low-level motor control in the same weights). The engineering question is whether the two thresholds can be separated (e.g., by gradient routing or parameter isolation), which is downstream.

**Closest existing work.** C-0006 (hypothesized: BCall's pre-close supervision re-teaches the slot) and C-0019 (hypothesized: factorize heading and motor profile) address potential recipes for navigating this tradeoff. The boundary question — does any point in the feasible recipe space satisfy both conditions simultaneously — is not directly answered by any existing experiment or claim.

**Uncertainty.** This becomes a non-problem if P-PHASE gate 2 (closed-loop sim, running in the queue as E-0020 or E-0021) passes with both name-conditioning and motor retention — which would establish a feasible operating point at 12.5% dose and pre-close phase partitioning.

**Cheapest experiment.** Fit a 4-point dose grid (5%, 15%, 25%, 50%) with ρ=0 and the P-PHASE pre-close partitioning. Using the existing g354 bank, no new data collection. Measure C_plan and nominal placement for each dose. Estimated cost: ~2 GPU-h. [SPEC]

---

### CP-3 (kind: problem) — The 10-command spatial-relation-only structure creates a discriminative floor that scales inversely with text-model generality

**Statement.** All 10 candidate commands in LIBERO-Plus Spatial differ only in the spatial relation (e.g., "in front of," "to the left of"), while natural paraphrases change the referring expression (the object description) rather than the spatial relation itself; any method that conflates the two (by embedding the full sentence as one vector) will be systematically confused; the E-0018 results show a non-monotone pattern with model size (MiniLM-22M: 0.63, bge-base-110M: 0.79, Qwen2.5-7B: 0.72, gte-Qwen2-7B: 0.38), suggesting that larger general-purpose models are penalized by their sensitivity to the referring expression while smaller specialized embedders are less so.

**Evidence.** E-0018 reported held-out exact-command accuracy: bge-base 0.79, Qwen2.5-7B 0.72, all-MiniLM 0.63, gte-Qwen2-7B 0.38 [OBS:context/latest_results.md]. The accuracy is non-monotone with parameter count. The E-0018 reading in the results log explains: "the variants change the referring expression while the 10 commands differ only in the spatial relation, so similarity- and choice-based canonicalization confuses relations." [OBS:context/latest_results.md] [INFER]

**Scientific significance.** This reveals a specific failure mode of benchmark design: when the discriminative information is in one dimension (spatial relation) but the surface form varies in another dimension (the referring expression), general-purpose sentence embeddings may become *less useful* at larger scale because they better encode the referring expression (which dominates sentence similarity and is irrelevant for disambiguation). A specialist spatial-relation extractor would behave differently from any of the tested methods. The boundary question is whether any existing spatial-relation extraction method crosses 95%. [INFER]

**Fundamental vs. engineering.** Both. The structural difficulty is fundamental (the discriminative dimension is orthogonal to what sentence embeddings measure). Whether a spatial-relation-specialist model can cross 95% is an engineering question.

**Closest existing work.** C-0032 (hypothesized: similarity scoring misses encoded command distinctions), C-0033 (hypothesized: equivalent object descriptions disrupt selection), and C-0034 (hypothesized: selectors confuse spatial relational roles) in the ledger address specific failure modes. The boundary exploration lens adds a structural argument: the general-purpose scaling failure is not about insufficient parameters but about the wrong representational inductive bias for this task. VIMA (arXiv:2210.03094, "VIMA: General Robot Manipulation with Multimodal Prompts," verified [OBS:knowledge/literature/refs.jsonl]) addresses spatial instruction following with multimodal prompts but does not directly address the disambiguation problem from pure text under referring-expression variation.

**Uncertainty.** This becomes a non-problem if the non-monotone scaling reflects insufficient instruction-tuning of the gte-Qwen2 model rather than a fundamental size-inverse penalty, or if a spatial-relation extraction specialist closes the gap. The gte-Qwen2 failure (0.38) may partly reflect a prompt-design issue (the script bug was noted in E-0018 [OBS:context/latest_results.md]).

**Cheapest experiment.** Categorize the bge-base errors from E-0018 by type: (a) referring-expression substitution only (the paraphrase changes how the target object is described but preserves the spatial relation), vs. (b) spatial-relation paraphrase (the spatial relation is described differently). Measure whether (a)-type errors are more common. This is text annotation of existing data. Zero GPU-h. [SPEC]

---

### CP-4 (kind: problem) — Board-panel record sensitivity for C-0036: even one false error on the 30-panel records for MiniLM would flip the E-0017 gate

**Statement.** The active experiment E-0023 is testing whether record mismatches in E-0018 caused correct selector choices to be scored as failures. The specific boundary: the E-0017 Retrieved arm (MiniLM) scored 23/30 on the board panel against a gate of ≥26/30 (net ≥4 over Raw at 24/30). A single false error on one of the 7 panel items where MiniLM scored incorrectly would not flip the gate; but if the 23/30 MiniLM panel score itself reflects a false error (an item MiniLM got "wrong" that it actually got right), the corrected score might be 24/30 — still failing the gate. The gate is failed by exactly 3 items, so only 3 simultaneous corrections to MiniLM's panel score could flip the gate.

**Evidence.** E-0017 verdict: Retrieved 23/30, net −1 vs. Raw 24/30 [OBS:context/latest_results.md]. Gate: ≥26/30 AND net ≥4 over Raw. E-0023 is running [OBS:STATE.yaml]. The synthesis from iteration 9 identifies "the availability of the underlying per-item records is unknown" as the key uncertainty [OBS:prev/synthesis.md]. [INFER]

**Scientific significance.** This is partly a methodological point: for evaluations with low per-item n (30 board cells) and a threshold gate (≥26/30), the binary gate is more sensitive to small-count mismatches than a continuous accuracy metric over 360 items. The board-panel result, not the held-out accuracy, is what determines the deployability conclusion. [INFER]

**Fundamental vs. engineering.** Engineering / methodological.

**Closest existing work.** None in the literature list. Standard reproducibility concerns in NLP benchmarking (not verified in this session).

**Uncertainty.** If E-0023 finds complete per-item records and zero false errors, the board-panel result stands and the E-0017 verdict is confirmed. If E-0023 finds false errors only on the 360 held-out variants (not the 30-panel variants), the held-out accuracy updates but the board-panel conclusion holds.

**Cheapest experiment.** E-0023 is already running. No additional cost needed. The analysis should separately report board-panel mismatches and held-out mismatches. [OBS:STATE.yaml]

---

### CP-5 (kind: question) — Does the Robot-init family gap reflect a threshold in init-offset distance or smooth degradation?

**Statement.** BCall succeeds on 20/30 Robot-init cells on the board (and 19/30 in float simulation); C-0039 (hypothesized) predicts that failure probability rises monotonically with init-offset distance from the training distribution; the boundary exploration question is whether this relationship is smooth (suggesting uniform data augmentation) or has a hard threshold above which failure probability jumps sharply (suggesting a well-defined operating envelope).

**Evidence.** C-0027 (observed) and C-0039 (hypothesized): Robot-init is the weakest family for both BCall and TurboVLA (20/30 and 18/30 respectively) [OBS:knowledge/claims.jsonl]. C-0040 (hypothesized) offers an alternative: the same base tasks are intrinsically hard, independent of init distance [OBS:knowledge/claims.jsonl]. C-0042 (hypothesized) notes that 20/30 vs. 22/30 for neighboring families is within binomial noise [OBS:knowledge/claims.jsonl]. The LIBERO-Plus paper (arXiv:2510.13626, verified, [OBS:knowledge/literature/refs.jsonl]) characterizes the perturbation generation but does not report within-family offset-distance analysis.

**Scientific significance.** A hard threshold would have immediate deployment safety implications: the system has a defined pose-tolerance, beyond which failure probability is high regardless of the task. Smooth degradation would instead suggest that additional init-pose coverage in training data reduces failures proportionally across all offset magnitudes. The two cases require different interventions and have different risk profiles for real deployment. [INFER]

**Fundamental vs. engineering.** The existence of a threshold is fundamental; smooth degradation is engineering.

**Closest existing work.** C-0039 (hypothesized) is the closest. T01 and T04 threads are exploring the Robot-init gap from other angles. No existing experiment has plotted failure rate vs. init-offset distance.

**Uncertainty.** If the 30 Robot-init cells all use a fixed perturbation magnitude (not a continuous distribution of offsets), this question cannot be answered from the existing data alone.

**Cheapest experiment.** From the g339 board logs, extract the initial joint configuration for each of the 30 Robot-init cells and compute the offset magnitude relative to the nominal initial configuration (Euclidean distance in joint-angle space or Cartesian gripper distance). Plot success (1/0) vs. offset magnitude. Zero new rollouts if g339 per-episode init states are logged. [SPEC]

---

### CP-6 (kind: question) — What is the information-theoretic ceiling for text-only command canonicalization, and is it above or below 95%?

**Statement.** Some LIBERO-Plus Spatial paraphrases may be genuinely ambiguous from text alone — meaning even a perfect human reader, given only the paraphrase and the 10 candidate commands, cannot reliably identify the intended command. If such paraphrases exist, they set a text-only ceiling below 100% that may be below 95%, making the board-eligibility threshold unreachable for any text-only canonicalizer regardless of model size.

**Evidence.** C-0031 (hypothesized): "Some LIBERO-Plus Spatial paraphrases permit multiple canonical commands from text alone because choosing the intended command requires locating the described object in the matching scene" [OBS:knowledge/claims.jsonl]. C-0035 (hypothesized): "Some paraphrases omit a distinction needed to select one command even when readers can see the relevant objects and landmarks" [OBS:knowledge/claims.jsonl]. The human reader study described in C-0031's predictions has not yet been conducted [OBS:prev/synthesis.md]. [INFER]

**Scientific significance.** If the text-only ceiling is below 95%, the conclusion "policy-side paraphrase training is the deployable fix" follows not from the failure of current models but from a fundamental property of the benchmark's paraphrase design. This would settle the T02/T03 research agenda: no amount of larger or better-tuned text models can cross the threshold, so the investment should go entirely to policy-side training or scene-conditioned canonicalization. If the ceiling is above 95%, the gap to current models (bge-base at 0.79) is solvable with the right model. [INFER]

**Fundamental vs. engineering.** Fundamental. The information-theoretic ceiling is a property of the paraphrase design, not of any model.

**Closest existing work.** C-0031 and C-0035 (hypothesized) in the ledger are the closest. The T02 thread (scope: C-0029) is investigating the identifiability question. The boundary exploration lens surfaces CP-6 because it is a maximum-performance ceiling — a hard boundary that all text-only methods share.

**Uncertainty.** If human readers consistently identify the intended command across all 390 variants, the ceiling is 100% and the problem is model capability, not fundamental ambiguity.

**Cheapest experiment.** Blinded reader study on the 30 board-panel variants: two or three independent readers receive each paraphrase and the 10 candidate command strings (no scene image) and pick the intended command. Report inter-reader agreement and agreement with the benchmark label. Zero GPU-h, approximately two hours of human time. Already proposed in C-0031's predictions [OBS:knowledge/claims.jsonl].

---

## Ranking

Ranked by (significance × probability it is real) / cost-to-verify:

**1. CP-6 (human-reader information floor):** Zero GPU-h cost (a brief human study); if even a few board-panel paraphrases are ambiguous from text, the entire canonicalization research direction is settled as "not text-solvable." Significance is the highest of the six candidates because a binding ceiling below 95% changes the conclusion for every selector method. Probability is moderate — C-0031 and C-0035 provide theoretical grounds and the absence of a human study means this remains open.

**2. CP-3 (scaling-failure structure):** Direct evidence from E-0018 (non-monotone with model size) makes this high probability. Significance is high: it identifies the specific representational mismatch (spatial-relation vs. referring-expression axes) and predicts that only a spatial-relation-specialist would help. Cost is very low (text annotation of existing E-0018 failures). Partly complements T02 scope but adds the structural argument.

**3. CP-1 (temporal threshold of name-use loss):** High probability (C-0005 trajectory data already exist); the per-window analysis of g357 is free. Significance is high because a step-resolved threshold would locate the architectural constraint. Partly addressed by C-0025 and E-0020 but the step-resolution is new.

**4. CP-5 (init-offset gradient vs. threshold):** Very low cost if g339 init states are logged; high significance for deployment safety. Probability depends on whether C-0040/C-0042 explains the gap first. Addresses a gap in C-0039's current formulation.

**5. CP-2 (minimum viable dose boundary):** Well-grounded in C-0003 and experimental data; moderate cost (~2 GPU-h for a dose grid); significance is moderate because the upstream P-PHASE/P-DOSE experiments are still running and may resolve this without a dedicated dose sweep.

**6. CP-4 (E-0018 record sensitivity):** E-0023 is already running and directly addresses this. No additional work. Significance is bounded — the held-out accuracy result is robust; the board-panel MiniLM gate is the sensitive downstream target. Rank is low only because action is already in progress.

---

~~~brief
**What I looked at.** I applied the boundary exploration lens to the full set of experimental results for threads T02 (paraphrase command identifiability) and T03 (record mismatch audit), and checked which downstream results depend on the records currently being audited in experiment E-0023.

**Main finding.** The most striking structural result from boundary exploration is that text-based canonicalization in this project fails non-monotonically with model size: a 110-million-parameter sentence embedder (bge-base) outperforms two 7-billion-parameter language models (Qwen2.5-7B and gte-Qwen2-7B). This reversal suggests the benchmark's discriminative structure — 10 commands differing only in spatial relation while natural paraphrases change the object description — is at odds with what larger general-purpose models learn to encode. A spatial-relation specialist might behave differently from any tested method, but we don't know yet whether that would cross the 95% threshold needed for deployment.

**E-0018 record dependencies.** The most action-sensitive downstream result is the board-panel score of the simplest retrieval model (all-MiniLM-L6-v2): the board test of that model failed its deployment gate by exactly 3 items. If E-0023 finds false errors on those same 30 board-panel items, the gate decision would update. The held-out accuracy numbers for all four selectors change gradually with individual corrections and are robust to small counts.

**Key open boundary questions.** (1) Is there an instruction text that no human reader can resolve from text alone? If so, that sets a hard ceiling below the 95% deployment threshold for all text-only methods. The cheapest check is a two-reader, two-hour study on the 30 board-panel variants — no computing needed. (2) Does the Robot-init family failure rate change smoothly with the magnitude of the initial pose offset, or is there a hard threshold? If a threshold exists, BCall has a defined pose tolerance with deployment safety implications. This can be checked with no new rollouts by analysing the existing board logs. (3) At what step in an approach episode does the instruction stop influencing the robot's choice? The trajectory logs from past experiments already contain the data needed to measure this.

**What we expect from E-0023.** The experiment is running. Regardless of its outcome, the board-panel records for the retrieval model are the most critical items to check first, because they determine the most sensitive downstream conclusion.
~~~

---

## References

Papers cited in this output are drawn from the project's verified literature list (refs.jsonl, all marked `"verified": true` from prior sessions; not independently fetched this session):

- arXiv:2010.14876 — "Fighting Copycat Agents in Behavioral Cloning from Observation Histories" (Wen et al.)
- arXiv:2510.13626 — "LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models"
- arXiv:2210.03094 — "VIMA: General Robot Manipulation with Multimodal Prompts"