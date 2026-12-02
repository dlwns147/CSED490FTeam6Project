## Candidate A

**Fatal flaws**

- [INFER] Solution 2’s guarantee of 1.00 nominal placement fails even if the rotation preserves every planar command magnitude exactly. A changed heading can put the gripper beside the object at the commanded close. BCall then receives a different observation at the next replan. The measured 1.00 belongs to the original policy on 50 nominal episodes. The two-head composition remains worth testing, but its ranking cannot rely on guaranteed retention. [OBS:experiment/results/gate2_p_mix.txt]
- [INFER] The claimed common cause of later steering errors and nominal placement loss is unidentified. E-0010 varied name–slot correlation while both fitted arms received full expert chunks. It never independently varied approach speed or the source of later heading labels. P-PHASE also changed later-frame sampling and closure masking. These results motivate the factorized loss, but a gain from changing both factors would leave their individual contributions unresolved. [OBS:experiment/prereg.md] [OBS:knowledge/claims.jsonl]

**Evidence problems**

- [OBS:experiment/results/gate1_p_reach.txt] [OBS:experiment/results/gate2_p_mix.txt] A assigns the decorrelated arm’s displacement range and retention interval to both arms. The decorrelated arm commanded 361.6/402.8 mm across layouts and lost 0.26 nominal success with interval [−0.42, −0.10]. The slot-consistent arm commanded 399.9/408.9 mm and lost 0.26 with interval [−0.48, −0.08].
- [OBS:experiment/results/gate2_trajectories.txt] The crossed-cell named-heading share fell from 0.82 to 0.15 across six reported windows. A stops at the fifth, 0.24. [INFER] Even the full sequence cannot establish when an individual policy stopped responding to the name. That requires both prompts on the same replan state and the number of episodes still eligible at each window.
- [OBS:candidates/A.md] [OBS:knowledge/literature/refs.jsonl] The ledger corroborates earlier title/ID checks for three of A’s five references. It contains no record for the IDs A assigns to ReGuide and DynaGuide, and supplies no source for the exact PSG performance figures. Under the stdin-only restriction, the claim of five session-local verifications is unsupported. The two absent entries and the numerical attribution remain unverified recollection. The suspected fabrication concerns verification provenance, not a finding that either paper is fictitious.

**Fixable weaknesses.** [INFER] In Solution 1, replacing only the expert-stream loss leaves pre-close heading gradients from demos and original DAgger intact. Specify which streams supervise planar direction and include a matched \(\rho=1\) fit. In Solution 4, removing early weighting also reduces the reset supervision implicated by C-0003. Hold reset mass fixed and redistribute the remaining draws if the intended test concerns later replans. In Solution 3, defeating a slot predictor still permits a name-blind constant heading or another shortcut. A null result would establish little without checks on retained localization and same-state prompt response. [OBS:experiment/prereg.md] [OBS:knowledge/claims.jsonl]

**Unique value.** [INFER] Keep A’s plain P-MIX dose comparison and BCall-anchor ablation. They test whether reducing expert influence alone buys the same trade-off. Its inference-only composition of existing checkpoints also offers a direct test of heading transfer before fitting a deployment head, provided nominal placement and two-head latency are measured. [OBS:candidates/A.md]

## Candidate B

**Fatal flaws.** [INFER] None for the first-ranked experiment. Its state-matched labels, explicit control, and unconditional first-lift outcome make the proposed repair falsifiable even while the cause of the closed-loop deficit remains open. [OBS:candidates/B.md]

**Evidence problems.** [OBS:experiment/results/gate2_trajectories.txt] B correctly counts 32 named, 14 slot, 9 other, and 27 absent first lifts among 82 named starts. [INFER] Those 27 misses establish failed conversion. Calling them a “capture problem” goes further than the data allow because an episode can turn away before reaching grasp range. Distance to the named object and prompt sensitivity near first close would distinguish those cases. [OBS:knowledge/claims.jsonl] B correctly limits C-0003 to reset plans and identifies the audit status of E-0009 and E-0010. Its external closest-work assessment remains incomplete, as it discloses. [OBS:candidates/B.md]

**Fixable weaknesses**

- [INFER] B’s “equally slow” control matches net planar displacement. Two chunks can share that displacement while differing in path length, peak speed, or speed at closure. Match per-step planar magnitudes after clipping, or limit the conclusion to the effect of matching net reach length. [OBS:candidates/B.md]
- [OBS:knowledge/graveyard.jsonl] G-0011 records failed leave-task-out destination prediction. [INFER] B’s cached target point uses feedback, but it still requires accurate destination prediction at reset. Run the coordinate-oracle controller first, then qualify learned localization on held-out tasks in both layouts before spending rollouts on caching versus re-estimation.
- [OBS:context/selection_line_queue.md] Exact restoration, same-state slot labels, and a dose-matched expert-state control were already specified for deferred P-DSEL. [INFER] B’s addition is the motor-profile target and held-out replan test. Count those as the delta and first check whether prompt sensitivity actually weakens on matched student states.

**Unique value.** [INFER] Preserve B’s same-state chunk rotation, post-clipping check, and unconditional named-lift readout in the harder swapped cell. Its factual-command replay before a prompt swap provides a way to test later name use while holding history, action queue, and noise fixed. The coordinate oracle provides a separate test of whether steering can support grasping even with perfect target localization. [OBS:candidates/B.md]

## Head-to-head

[INFER] **Prefer B.** Its first experiment can reveal whether copying BCall’s motor profile improves named lifts beyond shortening the reach. Add A’s dose and anchor controls, and strengthen B’s speed match. E-0010’s closed-loop switch rate of 0.21 remains below the registered 0.60 board-promotion threshold. [OBS:experiment/results/gate2_p_mix.txt] [OBS:experiment/prereg.md]

```verdict
preferred: B
fatal:
  A:
    - "Action rotation does not guarantee nominal placement retention."
    - "The existing contrasts do not identify a common cause for steering and retention failures."
  B: []
fabrication_suspected:
  A:
    - "Claim of five session-local citation verifications."
  B: []
```