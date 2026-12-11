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


# Round 2 (Codex re-gate of your repair 1, quoted)

### K2

The first review found that “conditioning separately on each policy’s reaches selects different arrival poses.” The revision answers this with “the same simulator states” and four approach directions relative to the training slot. That removes the original old-slot-side undershoot counterexample, provided the replay includes the same physical state and relevant observation history. “Official task completion” also fixes the mismatch with PSG’s endpoint. Commanded handoffs give a denominator independent of either policy’s success at reaching. The 800 crossed-position episodes per policy still contain only 20 cell clusters, and the precision of the slot coefficient depends on how much independent directional variation those cells provide. [Where Should VLA Policies Take Over?, §6.3](https://arxiv.org/html/2612.03777) · [Seeing Is Not Reaching, §5.2 and Appendix C](https://arxiv.org/html/2611.32206)

Two new problems decide the verdict.

- **The proposed generic-location control can be undefined on the very cells chosen to identify it.** The named object “sits in another object’s training position.” At an exact swap, the displacement from the named object to the nearest other object’s training location is zero. Its unit direction `u_other` does not exist. With within-slot jitter, that direction can largely measure the jitter. Four approach directions vary `u_app` while leaving this defect intact. Emptying the old slot rules out pursuit of a visible occupant, but a noun can still evoke its usual location when that location is empty. A two-centimeter pull can spoil a grasp without triggering the six-centimeter retargeting detector. The revision therefore measures a directional bias more convincingly than it identifies what was learned. Reversing the noun–slot association in training and evaluating both assignments from the **same physical handoff** would make the two accounts predict different directions.
- **The named grounding comparator and the implemented comparator make different predictions.** The revision specifies “two head passes, instruction vs null instruction.” That is Eq. 3 of the PSG paper. PSG uses separate pathway interventions in Eqs. 2 and 4. The authors explain that removing the instruction mixes two effects with opposing signs. A direct noun-to-location shortcut can therefore produce the entire proposed result: a pull toward an empty old slot independent of approach, few detected retargets, lower completion, and a win for re-layout over null-instruction guidance. Re-layout breaks the noun–location correlation as well as the grasp–location correlation. This rival survives both experiments. It matters empirically because PSG improved completion from 47.5% to 85.0% on a subset where both policies reached every target. [Seeing Is Not Reaching, §§4.1–4.2 and 5.2](https://arxiv.org/html/2611.32206) · [RageVLA, random re-layout method](https://arxiv.org/html/2611.23517)

I rate revised K2 **strong** because a valid board comparison would now select a training or deployment method. If the student cannot implement pathway-separated guidance, a result against null-instruction guidance can still answer a narrower deployment question. It cannot support the proposed conclusion about grounding remedies generally.


```gate
  - id: K2
    verdict: REJECT
    class: strong
    pattern: strawman-rival
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused the prior crossed-position, conditional execution and matched grasp-pose searches, E-0004/E-0010, and the handoff paper. New search: LIBERO swapped object training-slot reversal, action trajectory re-layout augmentation, instruction-contrast null guidance, PSG and RageVLA. Checked PSG Eqs. 2–4."
    nearest: "Seeing Is Not Reaching, arXiv:2611.32206, §§4.1–4.2, §5.2 and Appendix C. RageVLA, arXiv:2611.23517, random re-layout method. Where Should VLA Policies Take Over?, arXiv:2612.03777, §6.3. Internally T-1 proposed, E-0004 recorded as pass, E-0010 tested episode-correct history."
    shown: "Identical handoffs remove selection on each policy's reach. PSG can improve completion even at full reach. Its pathway intervention differs from the proposed null-instruction operation. Re-layout changes the association of both instruction and action with position."
    open: "With identical physical handoffs, does reversing the trained noun–slot assignment reverse the grasp bias? Which deployable remedy wins on standard-start crossed-cell board completion at the same resource ceiling?"
    reason: "A direct noun-to-location shortcut persists at an empty slot, can bias the close by less than the retargeting threshold, and can be broken by re-layout while null guidance fails. This satisfies the diagnostic and method WIN conditions. At exact swaps the proposed other-slot direction is also undefined."
    contribution: "A valid board comparison would determine whether to spend resources on re-layout training or on grounding guidance, while the assignment reversal would establish whether the learned slot causes the directional error."
    repair: "Cross the learned noun–slot assignment at identical evaluation states and use cells where the competing location directions are identifiable. Compare re-layout with a faithful, deployable grounding intervention under a common board ceiling, or explicitly limit the conclusion to null-instruction guidance. Let the board result decide the remedy independently of the diagnostic."
```

This is the last repair round: after it the verdict stands.
