# Value gate for batch 261213-1255-D1b18 (K1, K2)

Neither candidate is adopted. K1 is rejected outright. K2 is a real question, but its design is broken, so it goes back to its author with a repair.

## K1: teacher-selected approach states hurt the student

**Why reject (the design lets a known rival meet WIN).** Each cell's two candidate states come from "two prespecified approach rollouts, one per policy." So state A is the teacher's own approach and state B is the student's own approach.
- That alone lets plain covariate shift satisfy WIN: each controller tends to finish better from states it produced itself. This is the DAgger account (Ross et al. 2011).
- The C head was also trained on student-state π0.5 labels (E-0032), which makes "student does better from its own states" the expected outcome.
- So D > 0, the WIN condition, follows from the textbook account. It does not need any claim that approach quality itself is policy-specific.
- The candidate's own counterexample only rules out unequal competence under shared ordering. It does not address this rival.

**No decision changes either way.**
- The deployed system is the student alone, with no handoff and no off-board model.
- E-0032's recipe does not pick demonstrations by teacher success.
- The nearest handoff contest was E-0041 / G-0016 (π0.5 takeover after a missed release, +3.0 [−2.0, +8.5]). It was killed, and its `revive_if` (a selective trigger or a moving receptacle) is not met here.
- The batch 15 K1 teacher-value proposal was rejected on cost (over the 12 GPU-h cap); this candidate needs no value model but changes no decision.

**Precision.** Each cell contributes −0.5, 0 or +0.5. The candidate's own half-widths are 4.8–9.6 pp at n=105 and 8.5–17.1 pp at n=33, before clustering on about 10 tasks or fewer. Its WIN needs the lower bound above +5 pp, so the effect would have to be roughly 10–15 pp or more to show at all.

**Nearest paper.** arXiv:2612.03777 already learns, from outcomes, which handoff poses a given frozen VLA can grasp from. Abstract: success "varies across positions"; it tests three policies. It does not test applying one policy's selector to another policy, so that part is new. But the new part only matters if someone selects handoff states with a teacher, and this project does not.

## K2: does 4-step integration average the teacher's choice between two identical moka pots?

**The question is real.** It is a published mechanism (arXiv:2603.09415, VFP 2508.01622 and OFP 2603.12480 all report few-step or one-step policies averaging over feasible strategies), it hits the worst L10 cell (task 3, 0/7), and its answer decides where the next D1 spend goes: distillation objective or encoder. Rated **moderate**: none of these papers tests duplicate-instance choice or failure rate against number of steps, but the board can show at most a 6.7 pp moka effect, under the ±9 pp panel resolution.

**Why the design is broken.**
1. **The probe is taken at the wrong states.** The probe runs first and stops the study if "bisector mass" is under 10%. It samples pre-grasp states and reads the end-of-chunk gripper xy.
   - At a pre-grasp state the pot is already chosen.
   - In about 0.4 s the gripper moves a few cm, so the xy mostly reflects where the gripper already is, not which pot the sample heads for.
   - If averaging happens at the earlier decision states, the probe still reads under 10% and triggers a false KILL.
   - Fix: sample at the decision states (start of approach, before commitment) and read the heading angle of the chunk's displacement towards pot A or pot B, plus how much the motion shrinks.
2. **The teacher's bimodality is never checked.** WIN requires π0.5 bisector mass ≤ 5%, but never requires π0.5 to actually split between the two pots. If π0.5 always picks the same pot first, there is nothing to average and the hypothesis is false from the start. Require, for example, that each pot gets at least 20% of π0.5's samples at the decision states.
3. **The control task's first step is not a placement.** In the single-pot stove task (standard index 2), the first sub-goal is turning on the stove. Its first placement comes after a knob phase that may react to NFE in its own way. The difference-in-differences is therefore not comparing like with like. Either measure from a matched stage or present the DiD as secondary.
4. **The "deploy NFE 8" branch is a knob.** It also overlaps G-0001 (NFE 1 vs 4 on L10: −8.6 [−18.1, +1.0]), whose `revive_if` asks for a timing-matched decomposition. Drop the branch. After a WIN, the only follow-up should be the contest at NFE 4 and matched Pi latency: a noise-coupled or Chamfer-IMLE head against the C head.

Once these are repaired, the probe is about 1 GPU-hour, can decide whether to run the rest, and the full study fits the cap. That makes K2 a natural PARK on re-gate.

```gate
gate:
- {id: "K1", verdict: REJECT, class: superficial, pattern: "peripheral; measurement-only; strawman-rival", parent: "G-0016 (E-0041 teacher takeover, killed); batch 15 K1 (teacher-value targets, not adopted)", missing: "", searched: "2026-12-13; reused searches.jsonl 2026-12-12 'after:2026-12-12 LIBERO handoff distillation skill terminal state successor policy' and 2026-12-13 'after:2026-12-13 visuomotor distillation recovery teacher takeover handoff student robot' (both empty); fetched arXiv:2612.03777 abstract", nearest: "arXiv:2612.03777 abstract: frozen VLA 'can grasp reliably from some [poses] and fail from others'; outcome-trained handoff scorer, 3 policies (86.2/55.0/37.0%); G-0016 +3.0 [-2.0,+8.5]", shown: "Which handoff state is best depends on the frozen downstream policy, and it is learned from that policy's own outcomes (2612.03777). Teacher takeover does not rescue the student here (G-0016).", open: "Whether one policy's handoff ordering transferred to another policy is adverse on average. 2612.03777 does not test this, but no deployed or training decision of ours selects states by teacher success.", reason: "Candidate states are one teacher-approach and one student-approach per cell. Covariate shift (each policy finishes better from its own states; the C head was trained on student-state labels) gives D>0 and meets WIN without any claim about policy-specific approach quality. A loss retires a practice nobody uses here: the board runs the student alone and E-0032 does not select by teacher success. The candidate's own half-width (4.8-9.6 pp at n=105, before about 10 task clusters) against a lower bound above +5 needs D of about 10-15 pp.", contribution: "Teacher and student can rank the same two approach states in opposite orders. This is already expected from DAgger covariate shift and changes no decision in this project.", repair: "Name a decision a win would change, and draw both candidate states from one policy-independent source (e.g. scripted or demo prefixes), so own-state familiarity cannot produce D>0. Better: test student-conditioned approach supervision against the C head at matched Pi cost on L10 first placement, with the ordering reversal as a secondary read.", accept_if: ""}
- {id: "K2", verdict: REJECT, class: moderate, pattern: "knob (NFE-8 deploy branch)", parent: "G-0001 (NFE1 vs NFE4, graveyard; revive_if timing-matched decomposition, not met and not needed for the diagnostic)", missing: "", searched: "2026-12-13; reused searches.jsonl 2026-12-12 'few-step flow matching policy one step fails multimodal ... mode averaging' and 2026-12-13 'One-step multimodal robot action generation ... ESP'; web 2026-12-13 'few-step flow matching policy mode averaging multimodal action choice identical objects failure number of integration steps robot'", nearest: "arXiv:2603.09415 abstract: consistency or truncated one-step distillation 'frequently exhibit mode collapse, where the policy averages over feasible strategies'; VFP 2508.01622 (FM averages over demonstrated options); OFP 2603.12480; COT Policy 2505.01179; PAD 2612.14407 Tab. 11 (both moka pots 8.7 vs 82.0); internal E-0044 p1 census (t3 0/7, unaudited), G-0001", shown: "Few-step and one-step generative policies average modes on multimodal demos, and mode-preserving fixes exist (IMLE-Chamfer, coupled noise, ESP). Mean-velocity OPD fails selectively on both-moka-pots at pi0.5 scale. NFE moves L10 success on our head (G-0001).", open: "Whether the 12M NFE-4 head's task-3 failure comes from integration averaging between pots that pi0.5 really chooses between, rather than handle precision or switching between requests. No paper tests duplicate-instance choice or failure against NFE.", reason: "The probe that runs first and can stop the study samples pre-grasp states and reads end-of-chunk xy. Commitment is already made there and a 0.4 s chunk barely moves the gripper, so averaging at decision states reads under 10% bisector mass and triggers a false KILL. WIN never requires pi0.5 to be bimodal over pot order, so averaging may have nothing to act on. The control task's first sub-goal is the stove knob, not a placement, so the DiD compares different stages. The 'deploy NFE 8' branch is a configuration knob.", contribution: "If repaired and won: few-step distilled flow heads fail on duplicate-instance choice because integration averages the teacher's modes, so edge students on choice tasks need mode-preserving distillation, not more steps. A loss sends the next D1 change to encoder spatial detail.", repair: "(1) Probe at decision states before commitment (start of approach) and read the chunk's heading angle towards pot A or B plus displacement shrinkage, not end-xy bisector distance. (2) Add a precondition that pi0.5 is bimodal (each pot at least 20% of samples at those states); if it is not, stop. (3) Use a stage-matched control (first moka-pot grasp-to-place in the stove task measured from the post-knob state) or make the DiD secondary. (4) Drop the NFE-8 deploy branch; the only follow-up is the NFE-4 matched-latency contest (noise-coupled or Chamfer-IMLE head vs C head) on Plus choice-task cells.", accept_if: "re-gate after repairs 1-4; expected PARK on the about 1 GPU-h decision-state probe"}
```

```searches
searches:
- {query: "few-step flow matching policy mode averaging multimodal action choice identical objects failure number of integration steps robot", where: "web", found: ["arXiv:2508.01622 VFP", "arXiv:2605.29766 MARS", "arXiv:2603.12480 OFP", "arXiv:2603.09415 IMLE one-step", "arXiv:2505.01179 COT Policy"], conclusion: "Mode averaging in few-step and one-step flow policies is documented with fixes; no paper tests duplicate-instance choice or failure rate against NFE.", date: "2026-12-13", by: "claude"}
- {query: "arXiv:2612.03777 abstract (fetch)", where: "arXiv", found: ["arXiv:2612.03777 Where Should VLA Policies Take Over?"], conclusion: "Outcome-trained handoff scorer for 3 frozen policies; no transfer of one policy's handoff selection to another policy", date: "2026-12-13", by: "claude"}
refs:
- {id: "arXiv:2508.01622", title: "VFP: Variational Flow-Matching Policy for Multi-Modal Robot Manipulation", url: "https://arxiv.org/html/2508.01622v1"}
- {id: "arXiv:2605.29766", title: "MARS (diversity loss for flow policies)", url: "https://arxiv.org/html/2605.29766"}
- {id: "arXiv:2505.01179", title: "COT Policy (conditional optimal-transport coupling, 1-2 step)", url: "https://export.arxiv.org/pdf/2505.01179"}
papers:
- {id: "arXiv:2508.01622", result: "FM policy averages over demonstrated collision-free paths; variational latent prior assigns demonstrations to modes", open: "no step-count or duplicate-instance analysis; no edge cost"}
- {id: "arXiv:2505.01179", result: "condition-aware OT coupling gives diverse 1-2 step action trajectories", open: "not tested on LIBERO choice tasks or small students"}
```

Sources:
- [arXiv:2612.03777](https://arxiv.org/abs/2612.03777)
- [arXiv:2508.01622 VFP](https://arxiv.org/html/2508.01622v1)
- [arXiv:2605.29766 MARS](https://arxiv.org/html/2605.29766)
- [arXiv:2603.12480 OFP](https://arxiv.org/pdf/2603.12480)
- [arXiv:2603.09415 IMLE one-step](https://arxiv.org/html/2603.09415v1)
- [arXiv:2505.01179 COT Policy](https://export.arxiv.org/pdf/2505.01179)
