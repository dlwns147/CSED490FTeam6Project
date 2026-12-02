All four of Candidate A's non-ledger citations resolve to real arXiv papers with exact titles and accurate characterizations:
- **arXiv:2610.06235** = "Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies" — confirms "linear probes recover instructed targets... despite rarely determining target selection." ✓
- **arXiv:2509.04996** = "FLOWER: Democratizing Generalist Robot Policies with Efficient Vision-Language-Action Flow Policies" — 950M params, reallocates capacity to the action head. ✓
- **arXiv:2402.08191** = "THE COLOSSEUM: A Benchmark for Evaluating Generalization for Robotic Manipulation" — 14 axes, no robot-init axis, largest drops from distractors/color/lighting. ✓
- **arXiv:2602.18813** = "Habilis-β: A Fast-Motion and Long-Lasting On-Device Vision-Language-Action Model" — PRP/TPH/MTBI metrics, on-device VLA. ✓

No fabrication in A. Candidate B cites no external papers. I've verified every OBS number in both candidates against the experiment files and ledger. Writing the review.

---

# Blind review — Stage S2 (problem discovery), iteration 4

**Summary.** Both candidates are solid, numerically faithful to the bundle, and contain no fatal flaws. Candidate A discovers five well-formed problems spanning several boundaries, follows the S2 template point-for-point, and grounds each in verified literature — including the single highest-leverage question in either document (is the crossed-cell grounding failure a teacher/capacity *ceiling*?). Candidate B discovers three problems with exemplary epistemic discipline — it is the more rigorous document per claim, specifies the cleanest single causal test, and uniquely surfaces a sim-vs-board validity problem that A misses — but it is narrower, omits external literature by design, and does not raise the ceiling question. I verified A's four non-ledger citations by fetching arXiv this session; all are real and accurately described, so A's richer literature grounding carries no fabrication cost. On "most useful for the next step" (deciding whether to keep investing in the C-0019…C-0023 grounding portfolio or pivot), A edges ahead on breadth plus the decisive ceiling test, but B's unique items must survive into synthesis.

---

## Candidate A

### 1. Fatal flaws
**None.** I checked each problem's load-bearing numbers against `gate2_p_mix.txt`, `gate2_trajectories.txt`, `gate1_p_reach.txt`, `selection_line_queue.md`, `latest_results.md`, and the ledger; all reproduce. The window-share decay (0.82→0.56→0.50→0.39→0.24→0.15), the 82 crossed named-starts decomposition (32/14/9/27), the "0 of 188 slotward recoveries," C_plan 0.847/0.813, closed-loop C=0.21 vs 0.02, the π0.5 22.0/16.6→52.6/40.8 figures, Robot-init 20/19/18, and the paraphrase-canonicalizer numbers (0.79/0.72/0.63) are all faithful. Notably, A correctly uses **0/188** for E-0010 and attributes it to `prev/synthesis.md` — avoiding the "0/162 belongs to E-0004" error the synthesis explicitly flags a prior candidate for making.

### 2. Evidence problems
- **B2's a-priori "distillation can't exceed the teacher" argument is imprecise and overstated.** A writes that if the teacher cannot do crossed-cell grounding, "ρ=0 decorrelation is asking a student to exceed its teacher by imitation of relabeled teacher actions — which is the one thing pure distillation cannot guarantee," and that the grounding line "is all the grounding line uses." That underweights the bundle: the grounding recipes (P-CONF/P-MIX/P-PHASE) do **not** imitate π0.5's crossed-cell behavior — they inject a *privileged decorrelated expert* (ExpertP) that reaches the correct named object with 400/400 named-lift fidelity (`selection_line_queue.md`). That privileged-expert stream is precisely a "signal that is not the teacher's behavior," so a teacher ceiling alone would not doom the recipe. The *empirical test* A proposes (run π0.5 and a 216M student on our crossed cells) remains valid and high-value because the **capacity branch** stands on its own; but the framing should be teacher-vs-capacity-vs-recipe with the privileged expert explicitly in the picture, not "pure distillation cannot exceed the teacher."
- **"Tied-weakest" for Robot-init is slightly wrong.** On the board panel Robot-init is **20/30**, strictly below Language **22/30** and every other family (`selection_line_queue.md` Q-Pi39; `latest_results.md` Q-Pi40) — it is the single weakest family, not "tied-weakest." This strengthens B3 rather than weakening it, so it is a harmless misstatement.
- **Citations: no problem found.** Every FACT tag resolves — the five "(ledger-verified)" ones are in `refs.jsonl`, and the four others (2610.06235, 2509.04996, 2402.08191, 2602.18813) I fetched and confirmed as real with exact titles and accurate claims.

### 3. Fixable weaknesses
- B2 should be rewritten to name the privileged-expert stream as the intended non-teacher escape and present the test as separating three ceilings (teacher / 12M-int8 capacity / recipe), which is what its own experiment actually does.
- B2 should note that Q-Pi40 already showed the 216M TurboVLA is only *competitive* on overall panel success — so the capacity test must be run specifically on **crossed-cell grounding**, not overall success, to be informative. A implies this but does not say it outright.
- Change "tied-weakest" to "weakest."

### 4. Unique value (must survive into synthesis)
- **B2 — the teacher/capacity ceiling question.** This is the most decision-relevant item in either document: a ~2–4 GPU-h, zero-training measurement that could redirect or kill several focus claims (C-0019/C-0020/C-0021/C-0023). B does not raise it at all.
- **B1's C_plan "evaluation gap" framing** — that the reset-plan gate measures a quantity (reset-frame choice) that systematically overcounts the deployable quantity (sustained named lift) — is a clean, reusable diagnosis.
- **B3 (Robot-init)** with the COLOSSEUM observation that the benchmark literature omits a robot-init axis — a genuine, cheaply-testable, charter-aligned distribution-shift problem neither the project nor the cited benchmarks have isolated.
- **B5's correct graveyard handling** — framing the unexplained async-delay penalty as the residual open question left by G-0001/G-0002/G-0003 rather than re-proposing them.

### 5. Clarity
Generally good (summary-first, headings, IDs explained on first use). Residual outsider-blockers: "P-XINST," "ρ=0 / UNP head," "g363 traces," and reset specifications like "init 60–64, seed 9500" appear with only partial explanation; the synthesis should gloss these once.

---

## Candidate B

### 1. Fatal flaws
**None.** Every number checks out: E-0013 board C_plan 0.84/0.81 and +0.78/+0.81 gains over ρ=1; the 82-of-100 crossed named-starts and the 32/14/9/27 lift decomposition; the 2%→21% paired switch gain [10,29]; 37/50 vs 50/50 nominal; E-0017 30/24/23 with 4 wins/5 losses and 1/8 wrong-retrieval successes; E-0018 0.79 [0.66,0.90] on 360 off-panel variants; Q-Pi39 −1.0 [−5.7,+3.8] with 13 board-only / 15 sim-only = 28 discordances; the 24/30-vs-22/30 run-to-run variation. B is the more conservative document and makes no claim I could not confirm.

### 2. Evidence problems
- **Essentially none on the numbers.** The only substantive gap is coverage, not accuracy: **B cites no external literature.** S2 item 5 asks for "closest existing work (searched, cited)"; B's "closest work" is always internal (E-0013, Q-Pi39, the canonical-command intervention) plus one matrix pointer, and it explicitly labels external copycat work "an unverified recollection" and ends "External-paper novelty remains unverified." This is honest and carries zero fabrication risk, but it under-delivers on the stage's literature requirement — e.g., B's Q1 (within-episode loss of instruction control) has an exact external antecedent, "Encoded but Not in Control" (arXiv:2610.06235), which B could have used had it searched.

### 3. Fixable weaknesses
- B folds "fundamental vs engineering" and "what would make it a non-problem" into prose rather than giving them as the template's explicit items; they are present (e.g., "fundamental identifiability issue"; "would make benchmark ambiguity a minor explanation") but harder to audit. Make them explicit.
- Narrow breadth (3 problems); adding the ceiling question (A's B2) and a boundary/scale problem would raise its leverage with little extra cost.

### 4. Unique value (must survive into synthesis)
- **Q3 — board/sim surrogate validity.** B's observation that the board−sim *mean* agrees (−1.0) while **28/210 individual cells disagree on a single run each** is a genuine evaluation-methodology problem that A misses entirely (A instead asserts board≈sim as a settled "negative boundary"). Since the whole program gates board experiments on sim, whether sim selects the *right* per-cell failures is load-bearing. This is B's standout contribution.
- **Q1's experimental design is the cleaner causal test.** Replaying the first eligible replan after action 8 under both names while holding both camera views, history, pending actions, and sampled noise fixed, then measuring prompt-induced redirection, is a sharper within-episode test of "does the name still control?" than A's oracle-heading override (A's B1 tests whether *perfect* selection would help motorically; B's Q1 tests whether the *learned* selector still responds). They are complementary and both should carry forward.
- **Q2's blinded human-reader identifiability test** cleanly separates "the paraphrase under-specifies the target (needs the scene)" from "the models are bad at referring expressions" — a question A's B4 raises but does not operationalize as crisply.

### 5. Clarity
Weaker than A for an outsider. The "Summary" is one dense paragraph rather than a conclusion-first lede; Q1's evidence is a wall of percentages; and IDs like "ExpertP," "P-XINST," and "Fboth" and experiments "E-0017/E-0018" are introduced with their role only mid-sentence. The content is precise but the synthesis will need to re-sequence it conclusion-first.

---

## Head-to-head
Both are accurate and flawless on fatal grounds; the choice is coverage-and-leverage vs. depth-and-discipline. **A is more useful for the next step**: it raises the one question that could redirect or kill the entire grounding portfolio for a few zero-training GPU-hours (the teacher/capacity ceiling, B2), delivers four more well-formed and literature-grounded problems, and follows the S2 template exactly — and its literature, which I independently verified, is clean. B is the more rigorous single-problem document and contributes two items A lacks (the sim-validity problem Q3 and the cleaner within-episode replay design), which the synthesis must preserve. A wins on breadth and decisiveness; B's uniques are non-negotiable keepers.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```