I've read the charter, directives, state, process rulebook, the full ledger and graveyard, the approved iteration-5 synthesis and its three locked preregs, the previous decision, the thread map, and the context logs. Here is my independent Phase-D vote.

## Reasoning

- **State.** The `main` thread is at S1 having just locked its three pivotal diagnostics into the queue: E-0020 (does the object name still steer the first executable command once the gripper is already moving — C-0025), E-0021 (how the π0.5 teacher and the 216M BC-adapted TurboVLA behave on the exact crossed Object scenes — C-0026), and E-0022 (does student steering weaken away from expert-covered approach states, and can ExpertP label learner states — C-0014/C-0023). The inbox is empty; all three are running/queued (`mine_pending`).
- So the single most important uncertainty — *why* the name-directed choice is made at reset but reverts to the trained slot mid-approach — is already in flight. The queue is not full (`room` 6), but adding more diagnostics now (S1) would be premature and partly duplicative before those three return.
- S8 would merely pause the thread to wait; the PI directive is to keep working in parallel, and there is non-premature think-work.
- The leading fix, C-0019 (factorized supervision: take the reach *direction* from the decorrelated ρ=0 expert and the *motor profile* from the frozen BCall baseline on the same state), is the natural next training PoC — P-PHASE already showed removing BCall's pre-close supervision lifted the swapped-layout plan-switch rate from 0.10 to 0.46 at equal expert dose. Its path to an S6 PoC is blocked because `review_passed` is false; it needs an S5 first.
- S5 (≈0 GPU-h) is the kill-early step: closest published work (CAST, Group DRO/JTT already noted), a speed-matched / slower-reach trivial baseline, whether "heading" and "motor profile" are actually separable without the motor term depending on heading, confounders, and — for each fix — which pending diagnostic outcome would be fatal. This also vets the siblings C-0021 (slot-position penalty, whose structural guarantee is already doubted in the ledger) and C-0023 (learner-state relabeling) before any GPU-hours.
- No open fatal flaws, no kills/parks, no split (vet the fixes in S5 *before* splitting survivors into parallel PoC threads); priority stays normal.

```vote
next: S5
focus: [C-0019, C-0021, C-0023]
reason: "The three pivotal diagnostics are already queued (does the object name still steer the first command once the gripper is moving; how the pi0.5 teacher and the 216M TurboVLA behave on the same crossed scenes; whether steering weakens away from expert-covered states), so instead of pausing or queuing more, adversarially pressure-test the leading fix C-0019 (factorized supervision: reach direction from the decorrelated expert, motor profile from the frozen baseline on the same state) and its siblings C-0021 (a slot-position training penalty) and C-0023 (one round of relabeling student-visited states) against closest published work, speed-matched and trivial baselines, and confounders, to kill hopeless fixes before a training PoC spends GPU-hours and to clear the review gate for an S6 prereg."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```