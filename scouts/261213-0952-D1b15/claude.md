I've read the stage-2 literature map and checked its closest papers against my two stage-1 entries. I'm now writing up the result.

```gaps
gaps:
- title: "Teacher-value targets vs teacher-action labels for on-policy distillation into a 21M Pi student on long-horizon LIBERO"
  root_question: "Our 21M Pi student fails to gain on LIBERO-10 when trained on π0.5's actions at the states it reaches (DAgger / on-policy distillation). Should practitioners instead train it toward whichever chunk, among the teacher's chunk and the student's own samples, scores best when π0.5 continues from it? Adopt this only if it beats both action-labelling and plain self-filtering by at least 10 pp at identical on-board cost."
  contribution: "If it wins: for a capacity-limited flow student (about 20M, CPU/NPU) on long-horizon manipulation, the training target should be chosen by the teacher's continuation value rather than copied from the teacher's action. This is the first robot test of the value-realizability account (arXiv:2607.29617). It would change how FastOPD / Multi-Teacher OPD-style distillation is done for edge students. If it is killed: value-based interactive imitation is retired as a fix for the small-student long-horizon gap at this encoder."
  source_type: "bridge (our observation x a paper's account)"
  source: "(1) E-0032, audited hold, 105 Plus L10 cells: base 58.1, C (π0.5 labels on student states) 60.0, R 58.1; π0.5 recovered from only 48 of 119 student failure states. Without it there is no measured deficit and no incumbent. (2) README: on the same L10 cells, board 62.9 vs π0.5 81.0 in sim. Without it the margin to close is unknown. (3) arXiv:2607.29617 (Viano, Moulin, Huang, Cevher, Amortila, Foster; v2 2026-11): interactive querying lets the learner represent only the expert's value; OVI beats DAgger most when the learner is much less expressive. Without it the design principle and the predicted DAgger-vs-value split are gone. (4) arXiv:2610.18011: on-policy distillation concentrated on failures degrades results (8/8 configurations). Without it, branch points could be drawn only from failures; it fixes state sampling to C's own distribution. Dropped as decoration: arXiv:2606.30445 (changes neither the test nor the rival)."
  first_pass: "Stage-1 entry 1. The literature map added the following. Multi-Teacher OPD (2610.21522) is the incumbent family and names the open item 'student input cannot distinguish states'. FutureBridge-OPD (2608.01953) validates teacher guidance by *student* continuation (+16.6 over vanilla OPD, LLM agents only). Map lines 230-231 show student-continuation scoring and LOLS have precedents. VISTA (NeurIPS 2026) uses an offline critic at dataset actions and does not query on student-visited states. Changes: (i) a third arm (self-filtering RFT at matched env-steps) so that 'it is just RL selection' cannot satisfy WIN; (ii) branch points come from C's state distribution, not only failures; (iii) a go/no-go feasibility check before any fine-tune."
  thesis: "serves D1 (L10 recovery) and frontier Goal A2/D3 ('quantify how much closed-loop improvement comes from student-visited-state correction ... at that cost') and Goal P P-A gap 6. It opens a field question: does on-policy distillation into edge-size students need value targets rather than action targets?"
  hypothesis: "Our 21M student cannot represent π0.5's action map on L10 states (the misspecified case). C's labels therefore send it toward chunks it cannot follow up, while some of its own samples lead to states from which π0.5 completes the subtask. Training on the argmax-value candidate gives targets the student can represent. Prediction: (a) at ≥25% of branch states, a student sample beats the teacher chunk on teacher-continuation subtask completion; (b) V ≥ C + 10 pp and V ≥ RFT + 10 pp on 210 Plus-L10 cells; (c) fewer entries into states from which π0.5 cannot recover (now 71/119 of failure states)."
  rival: "R1, the compounding-error / coverage account behind FastOPD and Multi-Teacher OPD: labels on student states are what matter, and the target rule does not. It predicts V ≈ C. R2, the RL-selection account: any success-filtered self-training at matched env-steps gains equally. It predicts RFT ≈ V. R3, the encoder-information limit (MINERVA 2609.03715; the Multi-Teacher OPD open item): all arms tie. Counterexample, built under R2: RFT 70, V 70, C 60. The clause 'V − max(C, RFT) ≥ 10 with lower bound > 0' fails (0 vs RFT), so no WIN. Under R1: V 61, C 60. Both clauses fail. Under R3: all about 59. KILL fires, scoped to this encoder, which is the correct practical action at this encoder."
  estimand: "Paired difference in sim success on Plus-L10 between V and max(C, RFT), task-cluster bootstrap (20k draws, seed 20261201)."
  poc: "Stage A, feasibility, about 0.5 GPU-h, the decisive go/no-go. Run 20 teacher continuations to time one; then take 300 branch states sampled from C's own rollouts (successes and failures). At each, score 5 candidates (teacher chunk + 4 student flow samples at NFE 4) by one π0.5 continuation to the end of the current subtask. Report the share of states where a student sample strictly beats the teacher chunk. If it is under 10%, V collapses to filtered C: stop and report. Stage B, about 6–7 GPU-h, contingent on the timing in Stage A (unverified: about 15 s per continuation, giving 1,500 continuations): fine-tune three arms from the same base checkpoint with matched gradient steps and frames. C uses teacher-chunk targets at the 300 × k states. V uses the argmax-value candidate as the flow-matching target, with ties going to the teacher chunk. RFT trains on the student's own successful chunks from student-only rollouts, using the same environment steps as V's continuations. Stage C, about 3 GPU-h: evaluate on 210 Plus-L10 cells per arm (105 variants × 2 seeds), paired by cell. Total about 10–11 GPU-h, under 4 h wall clock on gs09's 8 GPUs plus Slurm. A board run follows only after a sim WIN, at 105–210 cells and ≤12 board-h."
  win_kill: "WIN: V − C and V − RFT both have point estimates ≥ +10 pp, and both 95% lower bounds are > 0. Then adopt V as the L10 distillation recipe and confirm on the board against t2_l10_dagger3bcall. KILL: the upper bound of V − max(C, RFT) is < +10 pp. Then retire teacher-value targets for the ≤20M flow student on LIBERO-10/Plus-L10 at this encoder and budget; the next L10 effort goes to student inputs (the encoder lead below). Anything else is INCONCLUSIVE, reported as such with no adoption. The 10 pp margin is basis-checked: it is about half the 18–21 pp gap to π0.5 on these cells, and the smallest effect 210 cells/arm can resolve (the G4b5 K1 screen gave ±9 pp task-clustered)."
  arithmetic: "Deployment is identical across arms: 9.5M int8 HEF encoder (~8.8 ms/frame) + 12M head at NFE 4 (~26.6 ms), 27–32 ms per decision, same bytes. Training-side teacher compute is charged to the recipe that uses it. C: 300·k teacher chunk queries. V: 300 × 5 continuations of about one subtask (~1,500 continuations). RFT: the same environment steps as V, with student-only rollouts (no teacher). Precision: 210 cells/arm, ±9 pp task-clustered half-width (borrowed from the G4b5 K1 screen on Plus-L10 variants, not from this intervention). Discordance between near-equal heads is 28–35% (same screen). No effect size is borrowed for V; the 10 pp is a decision margin, not a forecast."
leads:
- "Encoder information vs head capacity on L10 (stage-1 entry 2). Counterexample: with the int8 encoder frozen vs unfrozen in fp32, a WIN for 'unfrozen closes the gap' is also produced by the coverage rival, because unfreezing adds Plus-state coverage to the encoder. I tried a repair: a probe decoding π0.5's subtask/chunk mode from frozen features vs fp32 features on held-out failure states. That is an association, not an intervention. Still unresolved. PAD (2612.14407) reports a frozen-backbone collapse to 21.4% on LIBERO-Long, but I could not verify this on the abstract page."
- "Student-continuation (FutureBridge-OPD 2608.01953, LOLS) vs teacher-continuation values. Their difference is whether π0.5 or the student finishes the continuation. This decides which follow-up policy defines the target and is a natural fourth arm if Stage A shows many student-beats-teacher states; map lines 230-231 show precedents but no robot test."
- "Stage-ambiguity memory (ActMem-VLA 2609.37307, PACE 2612.04051, HELM +5.4 pp): whether L10 failures cluster after the first subtask is a measurement to read from E-0032 traces first, not a question yet."
```

```searches
searches:
- {query: "value-based on-policy distillation robot policy teacher rollouts cost-to-go AggreVaTe VLA flow policy 2026", where: "web/arXiv/NeurIPS", hits: ["NeurIPS 2026 VISTA: Support-Anchored Value Targeting for Fast Flow-Based VLA Policies", "arXiv:2606.08015 Q-VGM", "arXiv:2605.00416 LWD", "arXiv:2602.12691 ALOE"], open: "all use offline critics on dataset actions; none labels student-visited states with teacher-continuation value; none uses a ≤20M student"}
- {query: "arXiv:2612.14407 abstract (PAD)", where: "arXiv", hits: ["arXiv:2612.14407 Physical-Action Distillation"], open: "frozen-backbone 21.4% (map) not visible on the abstract; student size not stated"}
refs:
- {id: "NeurIPS2026-148918", title: "VISTA: Support-Anchored Value Targeting for Fast Flow-Based Vision-Language-Action Policies", url: "https://neurips.cc/virtual/2026/poster/148918", checked: "2026-12-13"}
- {id: "arXiv:2612.14407", title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers", url: "https://arxiv.org/abs/2612.14407", checked: "2026-12-13"}
- {id: "arXiv:2606.08015", title: "Q-VGM (value-gradient matching for flow policies)", url: "https://arxiv.org/html/2606.08015", checked: "2026-12-13"}
papers:
- {id: "NeurIPS2026-148918", title: "VISTA: Support-Anchored Value Targeting for Fast Flow-Based VLA Policies", date: "2026", result: "an offline critic queried at dataset actions shifts the student's clean-action and velocity targets; frozen flow teacher plus BC anchor; best average on BEHAVIOR-1K (5 tasks), four LIBERO suites and 5 real bimanual tasks; 15× less action-expert compute, 1.8× end-to-end (abstract; no numbers)", assumption: "an offline critic is accurate near the data support", endpoint: "success on BEHAVIOR-1K / LIBERO / real", open: "no student-visited states, no teacher-continuation values, student size not stated", contradicts: ""}
- {id: "arXiv:2612.14407", title: "Physical-Action Distillation", date: "2026-12", result: "π0.5 student on LIBERO-Long 0.2→91.9% vs teacher 93.8%; velocity distillation loses about 11 pp under mismatched normalization", assumption: "black-box teacher, physical-action targets", endpoint: "LIBERO-Long success", open: "frozen-backbone row not verified here; no small student", contradicts: "arXiv:2610.02832"}
```

## Stage 2 result: one gap kept, one moved to leads

I kept one gap: **teacher-value targets vs teacher-action labels** for training the 21M student on LIBERO-10.

**Why it holds up after the stage-2 sources:**
- The closest existing work does not answer it:
  - VISTA uses an offline critic on dataset actions, not states the student visits.
  - FutureBridge-OPD and LOLS use the student's own continuation, and FutureBridge was only shown on language-model agents.
- I added a self-filtering arm (RFT) so the result can't be explained as "it's just reinforcement-style selection".
- A go/no-go check (about 0.5 GPU-h) stops the run early if a student sample almost never beats the teacher's chunk. In that case the method reduces to the existing incumbent (C) and there is nothing to test.

**Moved to leads:** my second stage-1 entry (frozen encoder vs head). A gain from unfreezing the encoder is also predicted by the simple "more training coverage" explanation. My attempted repair (probing the frozen features) only shows a correlation, not a cause.

**Not verified:**
- I could not see PAD's 21.4% frozen-backbone result on its abstract page.
- VISTA's numbers and how its critic is trained aren't on the abstract page.
- The value-based method of Viano, Foster et al. (arXiv:2607.29617) has no robot or benchmark numbers in its abstract.
- The ~15 s per teacher continuation is my estimate; Stage A measures it. The planned 10–11 GPU-h fits the 12 GPU-h cap only if that estimate holds.

Sources:
- [VISTA (NeurIPS 2026)](https://neurips.cc/virtual/2026/poster/148918)
- [Physical-Action Distillation, arXiv:2612.14407](https://arxiv.org/abs/2612.14407)
- [Q-VGM, arXiv:2606.08015](https://arxiv.org/html/2606.08015)
- [LWD, arXiv:2605.00416](https://arxiv.org/pdf/2605.00416.pdf)
- [ALOE, arXiv:2602.12691](https://arxiv.org/html/2602.12691)
- [Multi-Teacher OPD, arXiv:2610.21522](https://arxiv.org/pdf/2610.21522)
- [VLA-MOPD, arXiv:2611.12286](https://arxiv.org/pdf/2611.12286)
- [Value-weighted OT one-step flow, arXiv:2609.15883](https://arxiv.org/pdf/2609.15883)
- [Stochastic Self-Distillation, arXiv:2611.20460](https://arxiv.org/pdf/2611.20460)
- [VLA-OPD, arXiv:2603.26666](https://arxiv.org/pdf/2603.26666)
- [When Does On-Policy Interaction Help?, arXiv:2607.29617](https://arxiv.org/abs/2607.29617)
- [Correcting or Continuing?, arXiv:2610.18011](https://arxiv.org/abs/2610.18011)
