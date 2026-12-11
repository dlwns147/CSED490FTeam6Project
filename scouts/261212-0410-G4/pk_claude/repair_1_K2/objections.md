# Objections to K2 (round 1; Codex value gate, quoted)

**K2.** Closing within 5 cm leaves enough room for the full 2 cm offset in the WIN rule. A student can identify the correct object, approach it from the old-slot side, and close 2 cm early because its final approach undershoots. The teacher can center its grasp. Both episodes count as reaches, and the student can lose 25 points in lift without retrieving a memorized grasp. Matching the initial scene leaves the two policies free to arrive at different wrist poses. This rival has empirical scale: on LIBERO-Object swaps, all commanded handoffs reached their poses, yet π0.5’s stable-grasp rate ranged from 41.19% in the top-ranked third of poses to 11.59% in the bottom third. [Where Should VLA Policies Take Over?, §6.3](https://arxiv.org/html/2612.03777)

The PSG paper gives the actual conditional counts: π0.5 completed 83/110 reached Position Object episodes, and π0.5 with PSG completed 204/263. These are **task completions**, whereas K2 scores a **5 cm lift**. More importantly for the proposed training decision, on a Goal subset where both policies reached every target, PSG raised completion from 47.5% to 85.0%. A failure after reach therefore gives no basis for ruling out a grounding intervention. [Seeing Is Not Reaching, §5.2 and Appendix C](https://arxiv.org/html/2611.32206)

```gate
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
