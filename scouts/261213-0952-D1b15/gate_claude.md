# Gate: batch 261213-0952-D1b15 (K1, K2)

Both candidates are rejected and go back to their authors with repairs. Neither is `repair: settled`.

## K1: teacher-value targets vs teacher-action labels

**Premise check (from our records).** The deficit is real but the incumbent is weak. E-0032 (audited hold) got base 58.1, C 60.0 and R 58.1 on 105 Plus-L10 cells. π0.5 recovered from only 48 of 119 student failure states. So at about 60% of the failure states, the teacher's own chunk fails.

**Novelty.**
- The method family is published. AggreVaTe (Ross & Bagnell 2014) and AggreVaTeD (arXiv:1703.01030) run the learner, try an action, hand control back to the expert to get the cost-to-go, and train on that. LOLS is the version that runs out with a mix of learner and expert.
- The candidate never cites AggreVaTe. What is new is restricting the candidate set to the student's own samples plus the teacher chunk, and testing it on a 21M flow student on a robot.
- OVI (arXiv:2607.29617, abstract only) predicts the split the candidate wants to test: a learner that needs to represent only the expert's value gains most over DAgger when it is much less expressive than the expert.
- No robot or VLA paper I found selects student samples by teacher-continuation value. The nearest are VLA-MOPD, Multi-Teacher OPD and FA-OPD.

**Strongest case against.** The design has three arms: V (best-scoring chunk), C (teacher-action labels on the student's states) and RFT (self-filtering, no teacher). A WIN over C and RFT can come from a rival account that the design leaves out: **selection and label-noise.**
- The rival: V wins only because the teacher's continuations throw away teacher chunks that fail. Given the 71/119 teacher failures, C trains on many bad labels at off-distribution states.
- The rival recipe is AggreVaTe as published: score k = 5 π0.5 samples per branch state by π0.5 continuation, at the same 1,500 continuations, and train on the best one. Call it T5.
- If T5 ≈ V, a practitioner would adopt T5, which still uses teacher targets. The realizability account, the candidate's stated contribution, would then be unsupported.
- RFT does not stand in for this rival, because it uses no teacher value.
- Filtered C (a narrower version of the same rival) also stays untested. The candidate only names it as the Stage-A collapse case.
- This is the "one outcome score lets the rival satisfy WIN" failure. It changes which recipe gets selected.

**What can be decided.** The precision is fine:
- 210 cells per arm with about ±9 pp task-clustered half-width, borrowed from the G4b5 screen.
- WIN needs a point estimate ≥ 10 with a lower bound > 0. KILL needs an upper bound < 10, so the estimate must come in at about 1 pp or less.
- A fourth arm adds about 1–2 GPU-h, still under the 12 GPU-h cap.

So the fix is a missing comparator, not a sizing problem.

**Class: moderate.** If V beats T5 and C, that would change how edge-student on-policy distillation is done and would be the first robot test of the OVI account. If it loses at matched cost, value targets are retired as a fix at this encoder.

## K2: can a small student learn to gather the information its teacher has?

**Strongest case against.** The estimand does not answer the root question.
- The root question is how much of the long-horizon deficit comes from missing information. But V_i is averaged over counterpart worlds the experimenter builds, not over benchmark starts.
- Eligibility already requires that the changed relation "matters to the task". Given that, and given that the frozen head reads the revealed cue, a positive V_i is close to the definition of value of information in a POMDP. It is not news to the field.
- A 5 pp panel mean on synthetic worlds says nothing about C's 40% natural failure rate. That is the decision D1 depends on.
- The repaired cross-execution does neutralise the mechanical-pose rival on the constructed pairs. The flaw is the population, not the contrast.
- The proposed method contest after the screen (on the board, 5 pp) cannot be run: it needs about 431–538 paired cells, or about 21–26 board-hours, against a 12-hour cap. The packet says this itself, so even a WIN leaves no decision that can be acted on.

**Premise doubt.** LIBERO-10 runs with an agent-view camera plus a wrist camera that moves with the arm. E-0032's failure notes point to execution failures, not hidden relations. Whether any natural C failure comes from a task-relevant relation hidden from both cameras is unmeasured. That cheap count on natural failures is the real first step.

**Novelty.** I reused this batch's searches from 2026-12-13 (ActiveAlign, EgoPush, LIBERO-Occ, active-perception queries). No newer primary paper turned up.

**Class: incremental.**

```gate
gate:
- {id: "K1", verdict: REJECT, class: moderate, pattern: "strawman-rival", parent: "", missing: "", searched: "2026-12-13 reused: 'When Does Online Imitation Learning Help realizability' (2607.29617), 'imitation learning misspecification ... capacity-limited learner', OPD-from-student-errors (2610.18011); web 2026-12-13: 'AggreVaTe expert cost-to-go rollouts robot policy distillation VLA student 2026', 'arXiv 2607.29617 ...', 'on-policy distillation robot policy select student sample by teacher rollout success flow matching target 2026'", nearest: "AggreVaTe (Ross & Bagnell 2014; AggreVaTeD arXiv:1703.01030): run the learner, try an action, roll out the expert for cost-to-go, train to minimise it; OVI arXiv:2607.29617 abstract: 'OVI beats BC, DAgger and offline value-based methods, most when the learner is much less expressive'; VLA-MOPD 2611.12286 / Multi-Teacher OPD 2610.21522 (action/velocity targets on student states); internal E-0032 hold (C 60.0 vs base 58.1; teacher recovered 48/119)", shown: "Expert-cost-to-go targets on learner states are an established IL family; theory predicts gains under misspecification; on our cells teacher-action labels on student states gave about +2 pp, not resolved", open: "Whether picking among the student's own samples by π0.5 continuation value beats AggreVaTe over teacher samples (best of k π0.5 chunks) at the same continuation count on Plus-L10, i.e. whether the gain comes from representable targets rather than from filtering bad teacher labels", reason: "The WIN rule (V beats C and RFT) also fires under the selection/label-noise rival: π0.5 fails at 71/119 student failure states, so C trains on many failing teacher chunks, and any teacher-value-filtered recipe would beat C. The rival recipe T5 (AggreVaTe: 5 π0.5 samples per branch state scored by π0.5 continuation, 1,500 continuations, best-scoring teacher chunk as target) would tie V under that account and would be the recipe adopted, leaving the realizability contribution unsupported. RFT uses no teacher value and does not stand for this rival.", contribution: "For a ~20M flow student distilled from π0.5 on long-horizon LIBERO-Plus, training on the student-representable chunk with the highest teacher-continuation value beats both teacher-action DAgger and expert-cost-to-go selection over teacher samples at matched teacher compute: the first robot evidence that, for small students, value realizability rather than action matching sets the distillation target.", repair: "Add arm T5 (AggreVaTe over 5 π0.5 samples, same branch states, same 1,500 continuations, same steps and frames) and make WIN require V − max(C, RFT, T5) >= 10 with lower bound > 0. Keep Stage A as the go/no-go and add its T5 counterpart: the share of states where a student sample beats the best of 5 teacher samples. Cite AggreVaTe/LOLS as the nearest method. 4 arms × 210 cells stays under 12 GPU-h.", accept_if: "re-gate after the T5 arm and the revised WIN rule"}
- {id: "K2", verdict: REJECT, class: incremental, pattern: "peripheral", parent: "", missing: "", searched: "2026-12-13 reused from this batch: 'site:arxiv.org after:2026-12-13 LIBERO active perception manipulation distillation', ActiveAlign 2610.23378, EgoPush 2602.18071, 'after:2026-12-13 LIBERO Plus small student VLA self occlusion counterfactual ... hand camera reveal imitation'; no new web search needed", nearest: "EgoPush arXiv:2602.18071 §IV-B Table III (student transfer depends on teacher observability); ActiveAlign arXiv:2610.23378 Tables IV–V (informative views and alignment); LIBERO-Occ arXiv:2606.10862 §4 (imagination 65.05 vs real views 74.00); internal E-0032 hold (C 60.0 on 105 Plus-L10 cells)", shown: "Exposing hidden task-relevant information improves success when observability limits the policy (EgoPush, LIBERO-Occ). Conditioning on a revealed cue that, by construction, decides which action succeeds has positive value of information.", open: "Whether any share of C's natural Plus-L10 failures is caused by a task-relevant relation hidden from both the agent-view and wrist cameras at the failing decision; unmeasured", reason: "The estimand averages over counterpart worlds the experimenter builds, filtered so that the relation 'matters to the task'. A positive V_i then follows almost by definition from value of information, and a 5 pp panel mean says nothing about how much of C's 40% natural failure rate is information-limited, which is the D1 decision. The follow-on board method contest needs about 431–538 paired cells (21–26 board-h) against the 12 board-h cap (packet's own arithmetic), so a screen WIN leads to no decision that can be acted on.", contribution: "None that a main-venue reviewer would not call incremental as posed. A version that would count: a measured share of a small distilled student's natural long-horizon failures caused by unobserved task-relevant state, with a method that gathers that information beating DAgger at matched cost.", repair: "Re-base the population on natural failures. First count, among C's failing Plus-L10 starts (and t2_l10_dagger3bcall's), those whose failure-relevant relation is invisible in both camera streams at the failing decision. That count is cheap and comes from frames already logged. Only if it is large enough to move success by >= 5 pp should you propose an information-gathering recipe, tested in sim against C/PAD at matched teacher queries and updates, with an endpoint on natural starts.", accept_if: "re-gate after the natural-failure occlusion count"}
```

```searches
searches:
- {query: "AggreVaTe expert cost-to-go rollouts robot policy distillation VLA student 2026", where: "web", found: ["arXiv:1703.01030 Deeply AggreVaTeD", "arXiv:2611.12286 VLA-MOPD", "arXiv:2503.05833 Refined Policy Distillation"], conclusion: "AggreVaTe-style expert cost-to-go supervision has not been applied to a VLA / flow student; nearest K1 method family", date: "2026-12-13", batch: "scouts/261213-0952-D1b15", by: "claude-gate"}
- {query: "arXiv 2607.29617 When Does On-Policy Interaction Help? Representational Tradeoffs in Value-Based Imitation Learning", where: "web (NeurIPS 2026 poster, arXiv abstract)", found: ["arXiv:2607.29617"], conclusion: "NeurIPS 2026 poster; abstract: OVI beats BC/DAgger/offline value methods, most when the learner is much less expressive; experiments not read in full; no robot benchmark", date: "2026-12-13", batch: "scouts/261213-0952-D1b15", by: "claude-gate"}
- {query: "on-policy distillation robot policy select student sample by teacher rollout success flow matching target 2026 arXiv", where: "web/arXiv", found: ["arXiv:2605.27095 FA-OPD", "arXiv:2610.21522 Multi-Teacher OPD", "arXiv:2609.28107"], conclusion: "no method selects student samples by teacher-continuation value", date: "2026-12-13", batch: "scouts/261213-0952-D1b15", by: "claude-gate"}
refs:
- {id: "arXiv:1703.01030", title: "Deeply AggreVaTeD: Differentiable Imitation Learning for Sequential Prediction", url: "https://arxiv.org/abs/1703.01030", verified: false, note: "seen in search only"}
- {id: "arXiv:2605.27095", title: "FA-OPD (adversarial dual on-policy distillation, flow teacher to MLP student)", url: "https://arxiv.org/abs/2605.27095", verified: false, note: "search snippet only"}
papers:
- {id: "arXiv:2607.29617", read: "abstract only (NeurIPS poster page)", passage: "learner needs to represent only the expert's value under interaction; OVI gains largest when learner much less expressive"}
```

Sources:
- [Deeply AggreVaTeD](https://arxiv.org/pdf/1703.01030)
- [AggreVaTe notes (Heidelberg)](https://www.cl.uni-heidelberg.de/courses/ws18/iml/aggrevate.pdf)
- [VLA-MOPD](https://arxiv.org/pdf/2611.12286)
- [Refined Policy Distillation](https://arxiv.org/pdf/2503.05833)
- [arXiv:2607.29617](https://arxiv.org/pdf/2607.29617) · [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/150132)
- [FA-OPD](https://arxiv.org/html/2605.27095v1)
- [Multi-Teacher OPD](https://arxiv.org/pdf/2610.21522)
- [Distillation via Conditional Flow Matching](https://arxiv.org/pdf/2609.28107)
