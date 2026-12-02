I now have everything I need. Let me write the cross-review.

---

## Cross-review of candidate.md — Thread T03, Stage S2 (Problem Discovery)

**Summary.** The candidate identifies three downstream questions that the running E-0023 audit (which reconstructs historical selector scores to test C-0036, the hypothesis that record mismatches inflate command-selection errors) must answer before the thread's results can be applied elsewhere. The core logic is sound and the citation check passes: all five cited papers are real and correctly titled. The main weaknesses are structural omissions (the fundamental-vs-engineering argument is missing for two of three problems, and the ranking omits probability estimates) and an underemphasized data-integrity flag about a prediction-direction discrepancy in poc.md. No fatal flaws were found.

---

### 1. Fatal Flaws

None. The three problems — (1) whether a record mismatch reached the board evaluation, (2) whether the partial archive can change the eligibility verdict, and (3) whether the reader study used contaminated records — are real downstream dependencies of C-0036. The core logic correctly traces the cascade: a false error in E-0018 (the off-board selector evaluation that scored bge-base-en-v1.5 at 79%, Qwen2.5-7B-Instruct at 72%, all-MiniLM-L6-v2 at 63%, and gte-Qwen2-7B-instruct at 38%) would affect what the board comparison tested, what the eligibility decision establishes, and which paraphrases the reader study analyses. None of the central claims is mechanistically wrong or contradicted by the bundle.

---

### 2. Evidence Problems

**Citation arXiv:2608.07895 — verified.** I searched for this paper (August 2026). It is real: "Auditing Instruction-Trajectory Mismatches in Multimodal Robot Demonstrations," accepted in IEEE RA-L. The title is correctly given. However, the candidate's characterisation of its relevance is imprecise: that paper audits *training data* to detect episodes where the robot's physical behaviour did not match the labeled instruction, using a multimodal probabilistic fusion detector. The mismatch in C-0036 is a *scoring-record* mismatch — a command key, candidate index, or saved prediction that disagrees with the independent reconstruction — which is a different kind of error. The candidate correctly notes the gap ("That work leaves open whether this evaluation's recorded choice, delivered instruction, and scored goal agree"), but this means the citation is a weak closest-work reference, not a resolution of it. This is not fatal, but the citation should not be tagged `[FACT]` as if it actively supports the problem statement; it documents adjacent work.

**Citation arXiv:1607.02665 — verified, relevance weak.** I confirmed this is "Classifier Risk Estimation under Limited Labeling Resources" (Kumar and Raj, PAKDD 2018). Its content is about *active stratified sampling* to reduce variance when estimating held-out classifier accuracy with few labels. The candidate cites it as "studies performance estimation with limited labels." That framing implies it addresses how to interpret historical records with missing provenance, which it does not. The paper's techniques require the ability to draw new label samples; here the missing evidence is the historical model output, which a new annotation cannot recover (the preregistration correctly states this). The citation is real but mismatched to the problem. A reviewer reading this in isolation would draw the wrong analogy.

**Citations arXiv:2103.14749 and arXiv:2209.03392 — verified, relevance appropriate.** "Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks" (Northcutt et al., 2021) correctly supports the claim that confirmed corrections can change selector rankings. "Investigating Reasons for Disagreement in Natural Language Inference" (Jiang and de Marneffe, TACL 2022) is relevant to the annotation-disagreement framing of the reader study. Both are correctly titled and attributed.

**No in-session search evidence for four of five citations.** The preregistration rule requires citing only papers located via in-session search/fetch. The candidate's output contains no search calls, making three of the five citations (excluding arXiv:2510.13626, which is in the ledger from prior iterations) potentially rule-violating. Since I checked them and they are all real and mostly correctly described, this is a process irregularity, not a fabrication. It should be corrected in the synthesis: the LIBERO-Plus paper (arXiv:2510.13626) is the only citation that is both required and already verified in the system.

---

### 3. Fixable Weaknesses

**W1 — Missing "fundamental vs. engineering" argument for Problems 2 and 3.** The stage template requires arguing this distinction for every candidate problem. Problem 1 is correctly classified ("engineering issue with consequences for the interpretation of the board evidence"). Problems 2 and 3 carry no such argument. For Problem 2 (whether partial coverage can settle the eligibility decision), the distinction matters: if the 95% threshold is a research-design choice, the question is about measurement precision rather than scientific principle. For Problem 3 (reader-study membership), the question is whether the reader study tests identifiability or only tests consistency with a contaminated key — that is a measurement-validity issue, which is fundamental if the goal is to establish what text alone can determine.

**W2 — Ranking does not estimate probability that each problem is real.** The stage instructions say to rank by "(significance × probability it is real) / cost-to-verify." Since all three problems have cost ≈ 0 GPU-h, the ranking reduces to significance × probability. The candidate ranks them by significance alone ("bears directly on measured deployment behavior," "bounds are cheap to compute," "depends on whether the study reused the verdicts"). This is a reasonable signal ordering, but the probability dimension — which requires asking how likely a mismatch actually happened — is omitted. For example, Problem 1 (board mismatch) is ranked highest but its probability is lowest, since E-0017 is a separate experiment with 24/30 raw, 30/30 canonical, and 23/30 retrieved episodes, suggesting no gross error. Problem 2 (eligibility reversal) has the most structure available from the existing numbers (79% vs. 95% is a 57-correction gap; the bounds could be computed without running E-0023). Stating these probabilities would sharpen the ranking.

**W3 — poc.md prediction direction discrepancy is underemphasised.** The candidate correctly observes that poc.md records "predicted < 0" while the locked preregistration specifies "direction: above, threshold: 0." This is a data-integrity problem that could cause the automated outcome-reporting system to interpret E-0023's results incorrectly regardless of the actual counts. The note appears as a trailing paragraph after the ranking, outside the structured problem sections, with no proposed action. This warrants at minimum a note to the PI (a non-blocking escalation) and ideally a correction to poc.md before the experiment finishes.

**W4 — IDs are not explained on first use.** The stage's writing standard says "Explain every ID the first time it appears in a document." E-0017 is introduced as "the Raspberry Pi comparison of raw, canonical, and retrieved instructions," which is adequate. E-0018 is introduced as "the off-board selector evaluation," adequate. But E-0023 (the running reconstruction audit) is referenced in the first paragraph without its purpose being stated. A fresh reader would not know what E-0023 does or why it is relevant until the preregistration link is followed.

---

### 4. Unique Value

**U1 — Three-way downstream decomposition is the main contribution.** The candidate clearly shows that C-0036's audit result feeds into three distinct downstream uses — the board evaluation (E-0017), the eligibility decision, and the reader study (C-0029) — and that the correction direction (false error vs. false credit) matters differently in each. This decomposition is not in the previous synthesis, which focused only on the audit design itself.

**U2 — Exact eligibility arithmetic (342/360).** The candidate states that the 95% threshold requires 342 correct choices out of 360, and notes that if every selector's upper bound (K + U, where K is verified correct and U is unresolved) falls below 342, archive uncertainty cannot change the ineligibility conclusion. This is a precise, actionable formulation that can be computed immediately from the audit's coverage counts.

**U3 — poc.md prediction discrepancy catch.** Even though it is underemphasised, flagging the wrong prediction direction in poc.md is a genuinely valuable find. If E-0023 returns a positive count, the automated reporting would read it as confirming a negative prediction and potentially misclassify the outcome.

---

### 5. Clarity

**C1 — E-0023 not explained on its introduction.** The first sentence refers to "the audit that reconstructs historical selector scores" and "the supplied experiment report," but does not name E-0023 as the running reconstruction experiment targeting C-0036 until several sentences later.

**C2 — Implicit dependency chain between sections.** The three problems are listed independently, but they form a cascade: a board mismatch (Problem 1) would be an instance of the same record errors that Problem 2 and 3 assess in a wider corpus. The reader would benefit from one sentence at the top of the ranking that explains this relationship explicitly.

**C3 — poc.md note breaks the document structure.** The prediction discrepancy note appears after the ranking section with no heading and no cross-reference to the affected sections. It should either be a named Problem 4 within the structured list or a clearly marked "Flags" block.

---

```verdict
fatal: []
fabrication_suspected: []
unique_value: [
  "Three-way downstream decomposition of C-0036 audit into board evaluation, eligibility threshold, and reader-study membership",
  "Exact eligibility arithmetic: 342/360 upper bound to frame what partial coverage can settle",
  "poc.md prediction direction discrepancy (predicted < 0 vs. prereg direction: above) flagged"
]
```