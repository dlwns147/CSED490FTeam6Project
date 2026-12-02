## Candidate A

**Fatal flaws**

- [INFER] A makes the missing E-0010 audit a mandatory stop for every S6 preregistration. The process gives S6 a review gate and S8 an audit gate. The missing audit limits the evidentiary weight of C-0018. It gives a reviewer grounds to question a design that depends on C-0018, but the portfolio-wide stop does not follow. C-0021, for example, names C-0003 as its sole parent. [OBS:process/PROCESS.md][OBS:knowledge/claims.jsonl]
- [INFER] A’s proposed early test cannot falsify C-0019. C-0020 rotates a frozen controller’s reach and thereby changes the next state. C-0022 redistributes training weight across frames and thereby changes which motor targets the learner sees. Both could fail even if a head trained with expert heading and same-state BCall motor supervision succeeds. Using either failure to abandon C-0019 would skip the comparison that tests its claim. [OBS:knowledge/claims.jsonl][OBS:candidates/A.md]
- [INFER] A’s novelty verdict for C-0020 relies on an incorrect mathematical reduction. Even for one planar step, take BCall’s vector as \((1,0)\) and the donor’s as \((0,2)\). Taking BCall’s speed and the donor’s heading yields \((0,1)\), which lies outside the line segment joining the two vectors. A supplies no derivation from convex score mixing to this action-space operation. Its separate deployment verdict also exceeds the evidence. The timing record measures one head on LIBERO-10, while the two-head Object controller’s timing is unknown. [OBS:candidates/A.md][OBS:context/selection_line_queue.md]

**Evidence problems.** [OBS:knowledge/claims.jsonl][OBS:experiment/results/gate2_trajectories.txt] A attributes **0/162** slotward-start recoveries to E-0010. That count belongs to E-0004. The E-0010 table gives **0/188** across arms. Its **10/40** figure for 1A conditions on a named start, whereas the unconditional outcome is **10/50**. [INFER] Neither rate, even with a stipulated ten-point gain, determines A’s projected pooled switch score of 0.28. That score depends on success under both prompts in each pair. [OBS:experiment/results/gate2_p_mix.txt]

[OBS:candidates/A.md][OBS:knowledge/literature/refs.jsonl][OBS:prev/synthesis.md] The supplied record does not corroborate A’s claim to have fetched four abstracts in-session. Its references to “the ledger’s” ReGuide and DynaGuide IDs are also misattributed. Those IDs occur in the prior synthesis as withheld entries. The provenance concern attaches to the claimed fetches, without establishing that any of the four papers is fictitious.

**Fixable weaknesses.** [INFER] Treat the strong reset-plan score as a reason to prioritize closed-loop outcomes. It does not establish zero headroom for C-0021. Likewise, G-0005 requires demonstrated motor retention for the same contrast. Copying BCall targets proposes a way to obtain that evidence. It does not satisfy the condition. [OBS:experiment/results/gate1_p_reach.txt][OBS:knowledge/graveyard.jsonl]

**Unique value.** [INFER] Keep A’s proposal to qualify ExpertP on restored, learner-visited crossed states before collecting C-0023 labels. The recorded 400/400 fidelity concerns the expert’s own trajectories. A factual replay can establish that a branch was restored correctly while the expert still gives a poor corrective heading there. Also retain A’s request for a precision justification for the 1A contrast, accounting for paired outcomes clustered within ten tasks. [OBS:context/selection_line_queue.md][OBS:experiment/prereg.md][OBS:candidates/A.md]

## Candidate B

**Fatal flaws.** [INFER] No fatal flaw overturns B’s main recommendation to use common-state replay as a simulation diagnostic and align C-0019’s prediction and falsifier. Its strongest correction is directly checkable. Among 82 named starts, 14 ended in a slot lift and 27 ended without a certified lift. The latter count leaves open whether the gripper turned away, missed the grasp, or failed elsewhere. [OBS:experiment/results/gate2_trajectories.txt]

**Evidence problems.** [OBS:candidates/B.md][OBS:knowledge/literature/refs.jsonl] B accurately limits its literature search to supplied records. That supports its account of what the ledger contains, but leaves the S5 closest-work search incomplete, particularly for the gradient-reversal objective. [INFER] Its C-0023 criticism also needs narrower attribution. The existing claim already requires same-state slot labels, matched expert states and exclusion of failed restorations. B adds value through reset-level splitting and reporting which branches were excluded. [OBS:knowledge/claims.jsonl]

**Fixable weaknesses.** [INFER] B’s direct execution test for C-0019 needs an explicit action construction. A constraint on net eight-step heading admits multiple paths with different close poses. Failure of one privileged construction can reject that construction while leaving the learned objective open. Similarly, reproducing a factual command qualifies the replay apparatus. Testing coverage then requires prompt swaps on matched expert and learner states with enough precision to detect the predicted deficit. [OBS:candidates/B.md][OBS:prev/synthesis.md][OBS:knowledge/claims.jsonl]

**Unique value.** [INFER] Keep B’s unconditional 1A first-lift contrast against the speed-matched control, with every no-lift counted as a failure. Keep its sampler audit as well. The launcher comment describes phase partitioning, the command omits `--phase_src`, and the training excerpt reports group weights without realized source-by-phase counts. Checking the executed trainer defaults and those counts addresses a specific uncertainty in the proposed mechanism. B’s relative-rank counterexample also defeats C-0021’s structural guarantee while preserving a testable empirical claim for a specified penalty. [OBS:experiment/results/g363.sh][OBS:experiment/results/train_logs_excerpt.txt][OBS:candidates/B.md]

## Head-to-head judgment

[INFER] **Prefer B.** It identifies the outcome that can decide C-0019 and a replay check that can inform C-0020 and C-0023 before another fit. Add A’s expert-label fidelity check and paired precision analysis. E-0010’s registered result remains no board promotion. [OBS:knowledge/claims.jsonl][OBS:experiment/results/gate2_p_mix.txt]

```verdict
preferred: B
fatal:
  A:
    - "Unsupported portfolio-wide S6 audit gate"
    - "C-0020 and C-0022 failures cannot falsify C-0019"
    - "Invalid convex-composition reduction and unsupported deployment exclusion"
  B: []
fabrication_suspected:
  A:
    - "Claim of four session-local abstract fetches"
  B: []
```