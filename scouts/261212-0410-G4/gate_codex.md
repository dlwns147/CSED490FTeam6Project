**Reject both candidates as written.** K1 asks a strong question about where to spend the distillation budget. K2 asks a moderate-value question about where crossed-position grasps fail. In each case, a concrete rival can produce every required WIN signal. More precise estimates of those signals would leave the decision unresolved.

**K1.** FastOPD samples the robot observation from its dataset and queries the teacher at a student-generated *denoising* state. Its 59.6% Long result leaves open what teacher correction on student-visited *robot* states would recover. Consider a student that places the first object successfully but ends with its wrist partly obscuring the basket. That earlier motor error can make the stage harder to decode from student features than from teacher features on the same image. It can also cause a return to the first object precisely at the boundary. A privileged completion bit can prevent the return and recover success. All three observations fit compounding error. Conversely, a small linear-probe gap leaves open whether the action head uses the available cue. [FastOPD, Algorithm 1, steps 3–5](https://arxiv.org/html/2610.02832) · [Authors’ method and release status](https://fastopd.github.io/)

The oracle also needs a valid definition of *wrong subgoal*. For “put both the alphabet soup and the tomato sauce in the basket,” either object can go first. An oracle that enforces the demonstrator’s order supplies a plan as well as a completion signal. Published work already supplies stage-specific prompts and explicit subinstructions on these tasks. The consequential open comparison is whether a deployable student learns more from stage supervision or from teacher corrections at the states its own actions produce. [NS-VLA, Appendix A.1, Table 4](https://arxiv.org/html/2603.09542) · [MAP-VLA, §IV-E](https://arxiv.org/html/2511.09516)

**K2.** Closing within 5 cm leaves enough room for the full 2 cm offset in the WIN rule. A student can identify the correct object, approach it from the old-slot side, and close 2 cm early because its final approach undershoots. The teacher can center its grasp. Both episodes count as reaches, and the student can lose 25 points in lift without retrieving a memorized grasp. Matching the initial scene leaves the two policies free to arrive at different wrist poses. This rival has empirical scale: on LIBERO-Object swaps, all commanded handoffs reached their poses, yet π0.5’s stable-grasp rate ranged from 41.19% in the top-ranked third of poses to 11.59% in the bottom third. [Where Should VLA Policies Take Over?, §6.3](https://arxiv.org/html/2612.03777)

The PSG paper gives the actual conditional counts: π0.5 completed 83/110 reached Position Object episodes, and π0.5 with PSG completed 204/263. These are **task completions**, whereas K2 scores a **5 cm lift**. More importantly for the proposed training decision, on a Goal subset where both policies reached every target, PSG raised completion from 47.5% to 85.0%. A failure after reach therefore gives no basis for ruling out a grounding intervention. [Seeing Is Not Reaching, §5.2 and Appendix C](https://arxiv.org/html/2611.32206)

```gate
gate:
  - id: K1
    verdict: REJECT
    class: strong
    pattern: association-as-mechanism
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'LIBERO-10 long-horizon failure subtask boundary state aliasing memoryless policy history repeats first subtask analysis' and 'few-step flow matching policy one step fails multimodal states long-horizon distillation mode averaging robot 2026'. Live search added fully observable LIBERO-10, oracle subtask progress, privileged distillation and robot-state covariate shift."
    nearest: "FastOPD, arXiv:2610.02832, Algorithm 1 steps 3–5 and §4. MAP-VLA, arXiv:2511.09516, §IV-E. NS-VLA, arXiv:2603.09542, Appendix A.1 Table 4. Internally G-0001, adaptive NFE withdrawn, and E-0014/G-0014, privileged named-target auxiliary loss retired."
    shown: "FastOPD holds dataset context fixed during the student flow update. MAP-VLA and NS-VLA already use stage information. G-0001 measured NFE1 minus NFE4 at −8.6 points [−18.1, +1.0], without a boundary contrast. G-0014 found a name-dependent readout with a closed-loop switch increment of only +0.02 [−0.03, +0.08]."
    open: "At fixed deployment cost and teacher-query budget, does distilling an observable completion cue improve LIBERO-10 board success beyond teacher correction on student-visited robot states, starting from the same transfer baseline?"
    reason: "Earlier drift can obscure the completed subtask, produce the probe gap and wrong-object returns at boundaries, and make an oracle bit valuable. The rival can therefore meet the entire WIN rule. Five hundred paired starts across ten tasks do not establish the claimed 3-point task-cluster SE. The packet supplies neither paired task effects nor the number of valid, order-unambiguous boundaries."
    contribution: "A board advantage for deployable stage supervision would justify spending teacher queries on completion cues. An advantage for robot-state correction would direct those queries to recovery behavior."
    repair: "Make that matched method comparison primary, with FastOPD-style flow supervision common to the arms. Score valid alternative task orders. Keep oracle recovery as a diagnostic and intervene on the learned stage signal to establish that the deployed action path uses it, as G-0014 requires for revival. A boundary correlation also leaves G-0001's timing-matched revival condition unmet."

  - id: K2
    verdict: REJECT
    class: moderate
    pattern: association-as-mechanism
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'VLA swapped object positions reaches correct object but grasp fails language grounding execution gap memorized trajectory 2026' and 'LIBERO-PRO position perturbation policy reaches target but grasp location biased toward training position memorization action head analysis'. Live search added gripper closure, conditional execution, matched grasp pose and swapped LIBERO."
    nearest: "Seeing Is Not Reaching, arXiv:2611.32206, §5.2 and Appendix C. Where Should VLA Policies Take Over?, arXiv:2612.03777, §6.3. Robust Skills, Brittle Grounding, arXiv:2602.24143, §3.1. Internally T-1 is proposed. E-0004 is recorded as pass on the factorial-mixture plan/closed-loop comparison. E-0010 tested episode-correct history."
    shown: "E-0004/E-0010 distinguish first heading from later named lift. Their reported 0/162 concerns starts toward the training position. It supplies no denominator for close-within-5-cm episodes in any of the four policy-by-familiarity groups. Published handoff results establish that arrival geometry alone can move grasp success by more than K2's threshold."
    open: "From identical pregrasp states, does changing which slot training associates with the named object reverse the student's close-point bias and reduce named lifts? Does breaking that association improve board success beyond grounding guidance?"
    reason: "Approach undershoot toward the old-slot side satisfies both the signed-offset and lift-loss criteria. Conditioning separately on each policy's reaches selects different arrival poses. The packet does not establish the assumed 100 reaches per group or the claimed precision. A null conditional lift contrast would also leave late retargeting unproven."
    contribution: "A training-slot effect at a fixed handoff would identify a grasp-stage failure in the small student. Its absence would remove the evidence for a memorized grasp and keep target selection and approach control in contention."
    repair: "Replay identical pregrasp handoffs and vary the learned slot association independently of approach direction. A memorized grasp predicts that the offset follows the learned slot when those directions disagree. To select a remedy, compare position-and-action augmentation with grounding guidance on named first lifts and task success at matched board cost."
```

```searches
searches:
  - {date: "2026-12-12", query: "LIBERO-10 tasks fully observable memory unnecessary stage completion oracle subtask progress privileged distillation robot state covariate shift LIBERO December 2026", where: "Web search and primary paper appendix", found: ["arXiv:2603.09542"], conclusion: "NS-VLA enumerates all ten plans and supplies the active subinstruction. Some task instructions permit multiple valid orders. The paper does not compare cue distillation with robot-state correction in the board student."}
  - {date: "2026-12-12", query: "VLA object slot location bias gripper closure target conditional execution matched grasp pose swapped LIBERO December 2026", where: "Web search and primary paper §6.3", found: ["arXiv:2612.03777"], conclusion: "Controlled handoffs on swapped scenes produce large grasp differences across reached poses. A binary reach event leaves this source of variation in the candidate's contrast."}
refs:
  - {id: "arXiv:2603.09542", title: "NS-VLA: Towards Neuro-Symbolic Vision-Language-Action Models", url: "https://arxiv.org/html/2603.09542", verified: true, checked_at: "2026-12-12"}
  - {id: "arXiv:2612.03777", title: "Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection", url: "https://arxiv.org/html/2612.03777", verified: true, checked_at: "2026-12-12"}
papers:
  - {id: "arXiv:2603.09542", passage: "Appendix A.1 Table 4 and A.2", result: "Explicit plans and demonstration segmentation provide an active subinstruction on LIBERO-Long.", open: "Whether a compact deployed student benefits more from learning completion cues than from corrections on its own robot states."}
  - {id: "arXiv:2612.03777", passage: "§6.3, Figure 5 and Table 2", result: "On 80 held-out initial scenes across ten existing tasks, all approaches reached their handoff pose. Stable grasps were 41.19%, 13.88% and 11.59% across score-ranked pose thirds.", open: "Whether the small student's grasp bias follows training slot after the pregrasp geometry is fixed."}
```