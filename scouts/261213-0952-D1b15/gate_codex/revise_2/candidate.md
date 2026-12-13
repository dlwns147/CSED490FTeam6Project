# Re-gate of K1 — LAST REPAIR (author's revision; the repair block lists what changed and why)

## K1

- **title:** Matched-teacher-cost contest for training a 21M flow student on LIBERO-10: continuation-ranked targets against the strongest action-label recipe (PAD-style mixed rollouts)
- **root_question:** Original decision: for a capacity-limited student, should distillation labels be the teacher's action, or the candidate chunk that does best when the teacher continues from it? The rival that makes this matter is the action-label family, i.e. FastOPD, Multi-Teacher OPD and PAD's mixed-rollout schedule (arXiv:2612.14407). It predicts that more or better-placed action labels are the whole story. Primary question: at equal teacher GPU-seconds, does selecting among candidate chunks by continuation outcome beat the best action-label recipe on Plus-L10 by at least 10 pp?
- **contribution:** If a continuation-ranked recipe wins, edge-student distillation should spend teacher compute on ranking candidates rather than on more action labels. If an action-label recipe wins, continuation ranking is retired for this student. The value-realizability account (arXiv:2607.29617) is then left untested by a robot result, not refuted.
- **source_type:** bridge (our observation × a paper's account)
- **source:**
  - E-0032 audited hold, 105 Plus-L10 cells: base 58.1, C 60.0, R 58.1; π0.5 recovered from only 48 of 119 student failure states. Removing it removes the deficit and the incumbent.
  - arXiv:2607.29617 gives the design principle (target the value, not the policy). Removing it leaves a bare "filter by rollout" method.
  - PAD (arXiv:2612.14407, read this stage): the strongest action-label comparator, with a β-mixed schedule that adds up to +4.1 pp on clean L10 and +12.6 pp on its Plus comparison.
  - AggreVaTe (Ross & Bagnell 2014; cited from the gate, not opened by me) is the nearest published method.
  - Dropped as decoration: arXiv:2610.18011 and README 62.9 vs 81.0. Neither changes the test now.
- **first_pass:** Stage-1 entry 1, repaired after the gate. New in this repair:
  - The comparator is now PAD-lite, a mixed-rollout action-label recipe at equal teacher GPU-seconds.
  - T5 (AggreVaTe over teacher samples) and Sc (student-continuation ranking) are added as arms.
  - The go/no-go statistic is replaced with a split-half ranking test.
  - Costs are repriced.
- **thesis:** D1 (L10 recovery) and frontier Goal A2/D3. It opens the question of whether edge students need continuation-ranked targets.
- **hypothesis (method contest first, cause second):**
  - V: the candidate pool is the teacher chunk plus 4 student NFE-4 samples. The target is the argmax of teacher-continuation success, with ties going to the teacher chunk.
  - It should beat action labels because the target is a chunk the 12M head can produce, and it is chosen by outcome rather than by agreement with a teacher that fails at 71/119 student failure states.
  - Cause is a secondary read: V − T5 > 0 supports "representable targets". V ≈ T5 supports "filtering bad teacher labels".
  - Quantitative prediction: V ≥ max(C, PAD-lite, T5, Sc) + 10 pp on 210 cells.
  - I considered a second mechanism, hindsight relabelling of the student's own successful rollouts. It is weaker because it adds no teacher information and is essentially RFT, which the gate showed does not stand for any teacher-value rival.
- **rival:**
  - R1 (PAD-lite): action labels from a β: 1→0.5 mixed schedule at equal teacher GPU-seconds.
  - R2 (T5): AggreVaTe over 5 teacher samples.
  - R3 (Sc): student-continuation selection, the cheapest recipe because it needs no teacher at train time.
  - R4: the encoder limit, under which all arms tie.
  - Counterexample, gate world 1: C 60, T5 62, V 71, PAD-lite 74. The WIN clause V − max(…) ≥ 10 fails, so PAD-lite ships and V is retired.
  - Counterexample, gate world 2: V 74, Sc 73, others ≤ 64. WIN fails against Sc. Sc ships as the cheaper qualified recipe.
  - Counterexample, gate world 3: all arms between 58 and 62. KILL fires.
  - No counterexample I could construct satisfies WIN while selecting the wrong recipe, because the max is over every eligible arm.
- **estimand:** Paired difference in sim success on 210 Plus-L10 cells between V and the best of the four rival arms, task-cluster bootstrap (20k draws, seed 20261201).
- **poc:**
  - **Stage A (fits the cap).** About 0.7 GPU-h; this is the decisive first stage.
    - Time 20 teacher continuations to get t (an unverified projection says about 15 s).
    - On about 100 states from C's own rollouts, run 2 independent continuations for each of 5 candidates (4 student samples plus the teacher chunk), about 1,000 continuations.
    - Select the argmax on replicate 1 and score it on replicate 2. The exchangeable null is selection lift 0; the gate's p=0.5 example gives the same null lift of 0, not 46.9%.
    - Go requires a lift ≥ +0.10 on replicate 2. The standard error at 100 states is about 0.05, so this is about 2 SE.
    - Also report the rank agreement of student-continuation against teacher-continuation scores on 50 states. The student-continuation runs are cheap.
    - If the lift is below +0.10 there is no ranking signal; stop and report.
  - **Stage B.** Contingent on Stage A and on N = B·3600/(9t) ≥ 100 branch states at B=3 GPU-h. At t=15 s this gives N=80, so it fails; at t≤10 s it passes.
    - Shared pool of 9 candidates per state (4 student plus 5 teacher samples) feeds V (1 teacher + 4 student), T5 (5 teacher) and Sc (same 5 as V, scored by the student).
    - PAD-lite gets the same teacher GPU-seconds spent as action labels with the mixed schedule. At about 0.12 s per teacher query, 3 GPU-h is about 90k queries. That is more than PAD's own roughly 60k, so it is not under-resourced.
    - C is E-0032's existing checkpoint, re-evaluated.
  - **Stage C.** Evaluate 5 arms × 210 cells.
  - **Cost.** About 14 GPU-h against the 12 GPU-h cap, so about 2 GPU-h over. That is 0.7 for Stage A, 3 for the pool, 3 for PAD-lite teacher time, 1.6 for training, and about 5 for evaluation at 1 GPU-h per 210 cells (itself an unverified candidate figure). The PI should ask the user for about 2 GPU-h more, or drop the Sc arm and its evaluation. A board run is conditional on a sim WIN.
- **win_kill:**
  - **WIN:** V − max(C, PAD-lite, T5, Sc) ≥ +10 pp with a 95% lower bound > 0. Adopt V, then board-confirm against t2_l10_dagger3bcall.
  - **Other recipe wins:**
    - If PAD-lite or T5 is best by that margin, ship it and retire continuation ranking from V.
    - If Sc is within the margin of V and both beat the action-label arms, ship Sc as the cheaper recipe, with no teacher continuations at train time.
    - If T5 ≈ V, retire the representability reading and keep label filtering.
  - **KILL:** the upper bound of V − max(…) is < +10 pp. This retires continuation-ranked targets and the mixed-schedule comparison for this encoder at this budget, scoped to Plus-L10.
  - **Inconclusive:** any interval crossing +10, reported as such, with no adoption and C kept as incumbent.
  - **Margin basis:** about half the 18–21 pp gap to π0.5. A ±9 pp task-clustered half-width comes from the G4b5 K1 screen of board L10 contrasts between near-equal heads. Applying it to sim Plus-L10 is a projection. At that precision, a true effect of 10 pp has about even odds of a lower bound above 0, so the test is decisive only for effects of about 15 pp or more.
- **arithmetic:**
  - **Deployment:** the same 9.5M int8 encoder plus 12M head at NFE 4 in every arm, 27–32 ms per decision, same bytes.
  - **Teacher charge:** about 125 chunk queries per continuation (15 s / 0.12 s, a projection).
  - **Pool cost:** 9N continuations. With N=80 that is 720 continuations, about 3 GPU-h.
  - **PAD-lite:** about 90k queries over 3 GPU-h.
  - **Precision:** 210 cells over 10 task clusters, ±9 pp, borrowed from the G4b5 screen.
  - **Effect size:** none borrowed for V.

```repair
repair:
- {id: "K1", answers: ["strongest action-label recipe (mixed PAD) absent -> PAD-lite arm at equal teacher GPU-seconds, WIN clause is the max over all arms", "student-continuation selector could equal V -> Sc arm added; Sc ships if within margin because it is cheaper", "T5 AggreVaTe over teacher samples (Claude gate) -> T5 arm on the same pool; V − T5 is the cause read", "feasibility statistic exceeds 25% under the null -> Stage A replaced by a split-half selection lift with null 0 and threshold +0.10", "budget (1,500 continuations x 15 s = 6.25 GPU-h) -> repriced: N=B*3600/(9t) with t measured in Stage A; total about 14 GPU-h, about 2 over the cap, PI to ask", "precision borrowed from board discordance -> labelled as a projection from the G4b5 screen; decisive only for effects >= ~15 pp"], changed: "RFT replaced by the contest of PAD-lite, T5, Sc and C. Primary claim is a method contest at equal teacher GPU-seconds; the mechanism is a secondary read from V vs T5. Stage A tests ranking validity beyond the exchangeable null.", dropped: ""}
```

```searches
searches:
- {query: "PAD arXiv:2612.14407 recipe (beta schedule, teacher queries, compute, student size, value selection)", where: "arXiv HTML", hits: ["arXiv:2612.14407 Physical-Action Distillation"], open: "no code or checkpoint release stated; student size not stated; per-setting beta only in Fig. 4, which was not in the extracted text; no continuation or value selection in PAD"}
refs:
- {id: "arXiv:2612.14407", title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers", url: "https://arxiv.org/html/2612.14407v1", checked: "2026-12-13"}
papers:
- {id: "arXiv:2612.14407", title: "Physical-Action Distillation", date: "2026-12", result: "Mixed-rollout schedule beta 1→0 / 1→0.5: LIBERO-Long 91.9% against teacher-only 87.8% and velocity OPD 67.9%; Plus 56.4% against 43.8% teacher-only. About 6e4 teacher queries, about 4 h on 8 H100 (my arithmetic: about 32 GPU-h)", assumption: "teacher queried at every visited state; no value function", endpoint: "LIBERO-Long and Plus success for a pi0.5 student", open: "student size, code release and Fig. 4 beta values unverified", contradicts: "arXiv:2610.02832"}
```

**Not verified:**
- The 15 s per teacher continuation and the 1 GPU-h per 210 cells are the candidate's own figures; Stage A measures the first.
- The ±9 pp precision is a projection from the board screen, not measured on these sim cells.
- AggreVaTe and OVI details come from the gate text; I did not open them.
- I did not confirm whether E-0032's C used physical-action labels or whether its teacher budget is below the continuation budget.

Sources:
- [Physical-Action Distillation, arXiv:2612.14407](https://arxiv.org/html/2612.14407v1)

