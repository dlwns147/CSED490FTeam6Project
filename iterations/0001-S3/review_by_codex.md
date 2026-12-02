## Candidate A

**Fatal flaws**

- [INFER] A’s main conclusion that gate 2 distinguishes pre-close slot supervision from the competing mechanisms is unsupported. P-PHASE keeps the total expert share fixed, but also concentrates later expert draws on pre-close states, masks chunk labels at closure, and changes commanded reach magnitude. A positive result could therefore reflect better coverage of approach states. A negative result could reflect a grasp cost despite improved selection. Gate 2 tests the recipe’s closed-loop benefit under the registered retention rule. It cannot identify which change caused the outcome. [OBS:experiment/prereg.md] [OBS:context/selection_line_queue.md]
- [INFER] The proposed decoder cannot test H5 as specified. The documented 64-dimensional feature is image-only and identical under both names on the same frame. It can encode which object occupies a cell, but it cannot distinguish which object was requested in a balanced same-frame prompt pair. This invalidates A’s proposed decoder split between weak language use and poor state coverage. [OBS:context/selection_line_queue.md]

**Evidence problems**

- [OBS:context/selection_line_queue.md] The detailed P-MIX rows give 11 slot lifts, 9 other-object lifts, 5 misses, and 7 named lifts among 32 named starts. A repeats the log’s inconsistent “15/32” summary. [INFER] Even a verified slot lift would establish the endpoint only. It would not locate a mid-approach turn.
- [OBS:context/selection_line_queue.md] The expert stream supplies 25% of P-MIX draws. The 12.5% figure counts only early expert frames. Reset drift was fixed before the pinned P-MIX evaluation, and the three-seed replication concerns expert-only P-DOSE heads. [INFER] Neither supports attributing the P-MIX result to reset drift or treating its seed sensitivity as settled.
- [OBS:candidates/A.md] [OBS:knowledge/literature/refs.jsonl] All six citation IDs appear in the ledger, so there is no specific fabrication signal. A explicitly says it did not fetch them during the session, contrary to the citation rule, and abbreviates two titles. [INFER] The observed 0/162 recovery count also supplies no measure of training-state coverage and cannot establish A’s claim that *only* on-policy relabeling could work.

**Fixable weaknesses.** [INFER] Re-padding history after every movement can create an unfamiliar stationary-looking input. A change in behavior would conflate removal of motion cues with sensitivity to that input. Likewise, the preregistration specifies reset dumps and an endpoint table. It does not establish that per-step inputs or distances to expert trajectories are recoverable at zero marginal cost. [OBS:experiment/prereg.md]

**Unique value.** [INFER] Retain A’s explicit geometric prediction. At comparable approach phases, slot distance and the angular separation of the two objects may help explain why the same initial heading converts differently across layouts. A also correctly identifies elapsed time as a confound for this comparison. [OBS:candidates/A.md]

## Candidate B

**Fatal flaws.** [INFER] None identified. B distinguishes the board observation from the simulation results, keeps gate 2 unresolved, and makes the replay’s feasibility conditional on recovering executable inputs. [OBS:knowledge/claims.jsonl] [OBS:candidates/B.md]

**Evidence problems.** [OBS:E-0004] B’s 7/22 and 0/10 conversion counts agree with the detailed crossed-cell rows, including the five slot lifts, three other lifts, and two misses in 1A. [INFER] The main overclaim is that two replay snapshots locate the “first divergence.” They establish prompt sensitivity at reset and at one eligible replan. A reversal could disappear and return between them, or disappear after the sampled replan. [OBS:candidates/B.md]

**Fixable weaknesses.** [INFER] Compare the UNP-minus-control change in prompt response across P-MIX and P-PHASE on common states, retaining task-cluster pairing and reporting how many episodes have an eligible replan in each crossed cell. For the grasp hypothesis, a missed lift after one prompt-sensitive replan still leaves later slotward steering possible. Executed proximity to the named object and gripper state at first close would distinguish those cases. [OBS:experiment/prereg.md] [OBS:candidates/B.md]

**Unique value.** [INFER] B separates two failures with different observable signatures. A small positive heading margin can overcount target choice at reset, while a genuinely name-directed reach can still fail at capture. Its same-state, common-noise prompt swap addresses the first ambiguity, and its actual-prompt replay check tests whether the reconstructed input reproduces the recorded command. Keeping `other` and `none` separate preserves the evidence needed to examine capture. [OBS:candidates/B.md] [OBS:E-0004]

## Head-to-head judgment

[INFER] **Prefer B.** Its paired replay asks the most informative next question: does changing only the name still redirect the command once the arm is moving? If executable inputs are recoverable, this adds a mechanism readout to the registered gate without another fit or board rollout. Carry A’s geometry prediction into the interpretation of the two crossed cells. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment/prereg.md]

```verdict
preferred: B
fatal:
  A:
    - "Gate 2 cannot uniquely identify the effect of removing slot-consistent supervision."
    - "The image-only latent cannot decode the requested name on matched two-prompt frames."
  B: []
fabrication_suspected:
  A: []
  B: []
```