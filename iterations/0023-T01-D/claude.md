I now have everything I need: the charter, directives (note: the Pi is occupied by E-0029 and no new Pi jobs may be scheduled until it finishes), the full statements of my targets and siblings, the previous S3 synthesis that enumerated the hypothesis space, the graveyard, and the process rules. This is Stage **D** for thread **T01**, run solo, with three targets to design discriminating tests for: C-0041, C-0045, C-0046.

Here is my answer.

---

# Stage D — Design: discriminating tests for the post-lift Robot-init explanations (thread T01)

**Summary.** Thread T01 asks why the perturbed-initial-robot-pose family ("Robot-init") is the weakest LIBERO-Plus Spatial family for the deployed 12M int8 BCall policy (board 20/30 placements, float sim 19/30, vs 22/30 on the next family) [OBS:context/latest_results.md], and in particular whether that deficit is an evaluation artifact (C-0041, episode-horizon exhaustion) rather than a control failure (C-0045 transport stall, C-0046 grasp slip). At least five of the ten Robot-init board failures followed some lift, so most of the deficit is post-lift [INFER]. I design two linked, cheap experiments: **E-0030**, a zero-GPU first-loss event-stage screen of the saved traces that assigns each failure a single, pre-registered first-loss label (this separates grasp slip C-0046, premature release C-0047, wrong-object lift C-0048 and scorer false-negative C-0049 from each other, and isolates the ambiguous "intended object still held at the cutoff" set that C-0041 and C-0045 share); and **E-0031**, an exact-cutoff frozen-policy continuation on that held-at-cutoff set that is the only clean separator of "ran out of time" (C-0041, completes with extra steps) from "stuck short of the goal" (C-0045, persists off-goal) and from grasp slip (C-0046, object already gone). Both are designed to avoid the one Raspberry Pi, which is occupied by E-0029 and may not take new jobs per the current directive [OBS:process/directives.md]: the screen is offline analysis of existing logs, and the continuation runs in float simulation, where the same deficit is present (19/30) and the exact cutoff state is fully restorable. The honest caveat throughout is that both hinge on **which per-step channels were actually saved**, which is unknown from the context index; each prereg makes a zero-cost inventory its first gated step and names a Pi-free fallback.

## Analysis (reasoning and evidence)

**Why these two experiments, and why now.** The previous S3 iteration enumerated ten competing explanations for C-0027 and both models converged that (a) a single first-loss trace screen splits most of them at ~no cost, and (b) only an exact-cutoff continuation can separate horizon exhaustion from a transport stall, because on a *terminated* trace C-0041 and C-0045 collapse to the same observation — "intended object held near the deadline" [OBS:prev/synthesis.md]. The running experiments cover the rest of the field: E-0024 (paired nominal-vs-perturbed float simulation, targets C-0037/C-0038/C-0040) reads the pre-lift command/tracking signatures and tests pose causation, and E-0025 (board repeat of Robot-init and Language on three fresh seeds, target C-0042) tests ranking stability [OBS:STATE.yaml]. What is *not* yet queued is the post-lift discriminator. That is this stage's job.

**The screen (E-0030) discriminates because each hypothesis predicts a distinct first-loss event.** The labels are mutually exclusive per episode: never-lifted / wrong-object-lifted (C-0048) / intended-object-separates-while-gripper-commanded-closed (C-0046) / executed-open-command-before-separation-outside-a-validated-release-region (C-0047) / intended-object-inside-a-validated-placement-region-before-cutoff-yet-scored-fail (C-0049) / intended-object-still-held-at-cutoff (the C-0041+C-0045 set). If every hypothesis predicted the same label the screen would be worthless; they do not, so it has discriminative power. Its one blind spot is exactly the C-0041/C-0045 pair, which motivates E-0031.

**The continuation (E-0031) discriminates C-0041 vs C-0045 vs C-0046.** Restoring the exact cutoff state (environment state, policy observation history, any queued action chunk, timing, and the policy-noise draw) and stepping the *frozen* policy a pre-specified extra duration is the only operation that reveals what the original trajectory would have done next; a reset or fresh rollout cannot [INFER]. C-0041 predicts the placement *completes* within the extension; C-0045 predicts the object *persists off-goal* and never meets the placement criterion even with extra time; C-0046 predicts the object has already separated, so no simple continuation completes (recovery, not completion, would be required). This is C-0041's own pre-registered falsification condition.

**Why float simulation, not the board.** CHARTER's primary evidence is board-measured, and the screen (E-0030) is anchored on the board traces. But the continuation needs policy inference over an extended horizon from a restored state, which on the board requires the one Pi — currently blocked by E-0029 [OBS:process/directives.md]. The Robot-init deficit is present in float simulation too (19/30 vs board 20/30) [OBS:context/latest_results.md], and in float sim the cutoff MuJoCo state, observation buffer and noise draw are fully under our control on GS11. So E-0031 tests the mechanism in float sim now (≤3 GPU-h, no Pi), with a board confirmation of the specific board failures deferred until the Pi frees. This is a real limitation: a float continuation that completes shows extra time suffices *for the float policy*; an int8/board confirmation is still owed before C-0041 can be called supported on the board [INFER].

**Graveyard check.** C-0045 reasons about destination-directed control but both E-0030 and E-0031 are *passive trace scoring and frozen-policy continuation*; they do **not** revive the dead active destination-intervention probes (G-0008, P-DID) or destination feed-forward (G-0011, P-DEST-FF), which remain killed and are not used here [OBS:knowledge/graveyard.jsonl]. No external paper was located this session, so there is no refs block.

## Open questions (what I could not settle and the cheapest way to settle it)

1. **Were the per-step channels saved on the board traces?** (object/gripper pose, executed gripper open-state and command, destination geometry, termination reason, and a restorable cutoff state.) Unknown from the context index. Cheapest check: a zero-cost inventory of the saved result artifacts, registered as E-0030's first gated step. If insufficient, the Pi-free fallback is to re-log the *float-sim* twin cells on GS11 (≤2 GPU-h); a board re-rollout (≤12 board-hours) waits until E-0029 releases the Pi.
2. **Does the float continuation generalise to the board?** Only a board continuation of the actual board held-at-cutoff failures settles this; it is deferred (Pi-bound), not designed as a running ticket now.
3. **"Toward goal" vs "off goal" at a single cutoff frame is itself ambiguous** (a stalled object can momentarily point goalward). E-0030 therefore does not try to resolve C-0041 vs C-0045 from the frame; it only tags "held at cutoff," and leaves the split to E-0031's continuation.

## Ranked shortlist for this stage
1. **E-0030 — first-loss event-stage screen (diagnostic, ~0 GPU).** Splits six of the ten live explanations at no accelerator cost and isolates the C-0041/C-0045 set; it is the prerequisite for E-0031. Most information per GPU-hour.
2. **E-0031 — exact-cutoff frozen-policy continuation (discriminative, ≤3 GPU-h float sim).** The only clean separator of episode-horizon exhaustion (C-0041) from a transport stall (C-0045) and from grasp slip (C-0046); depends on E-0030's held-at-cutoff set.

## Knowledge updates

No claim statuses change at a design stage, and no claim is killed or parked, so there is no `claims-jsonl`, `graveyard-jsonl`, `refs-jsonl`, `matrix-csv` or `threads` block this iteration. The two preregistrations and their concept diagrams follow.

Concept diagram for **E-0030** (what the screen reads; the "(scored)" node is the label it assigns):
```concept
flowchart LR
  T[saved Robot-init trace] --> I{channels saved?}
  I -->|yes| S[offline scorer]
  I -->|no| R["re-log float twin (fallback)"]
  R --> S
  S --> E["first-loss event label (scored)"]
  E --> L[no-lift / wrong-object]
  E --> C[closed-gripper slip]
  E --> O[early open-release]
  E --> H["intended held at cutoff"]
  E --> F[in-region but scored fail]
```

Concept diagram for **E-0031** (manipulated variable = extra control steps past the cutoff):
```concept
flowchart LR
  K[exact cutoff state] --> V[replay check: reproduce recorded tail]
  V --> X["+N control steps, frozen policy (changed)"]
  X --> P{placement criterion?}
  P -->|met| Hz[completes -> horizon C-0041]
  P -->|off-goal| St[persists off-goal -> stall C-0045]
  P -->|separated| Sl[needs regrasp -> slip C-0046]
```

~~~prereg
# Preregistration — E-0030: First-loss event-stage screen of Robot-init traces

**In plain words.** The perturbed-start family loses about ten of thirty placements; at least five of those losses happen after something was lifted, but we do not yet know what went wrong first. This experiment labels each saved failure with the single first event that lost progress toward the intended object (never lifted, wrong object, dropped while gripping, released too early, stuck/held at the deadline, or a valid placement wrongly scored as a miss). It matters because those labels send the deficit to completely different causes — a control bug, a grasp-mechanics bug, or a scoring/time artifact — and it costs no accelerator time if the recordings were saved.

- Type: diagnostic
- Target claims: C-0046 (grasp slip during carry), C-0047 (premature release), C-0048 (wrong-object lift miscounted), C-0049 (success-detector false negative), and C-0041 (episode-horizon exhaustion) / C-0045 (transport stall) jointly via the "held-at-cutoff" tag.
- Depends on: none
- Question (one sentence): For each Robot-init failure, what is the first event that lost progress toward placing the intended object, and are successful Robot-init episodes systematically longer than those of a comparison family?

## Machine-readable predictions
```predictions
- claim: C-0041
  metric: frac_held_toward_goal_at_cutoff
  group: robot_init_failures
  direction: above
  threshold: 0.3
  why: "If >=3 of the 10 failures still hold the intended object heading goalward at the deadline, rescuing them could lift Robot-init off the bottom family rank, keeping horizon exhaustion alive."
- claim: C-0041
  metric: median_success_length_ratio_robotinit_over_comparison
  group: successes
  direction: above
  threshold: 1.0
  why: "Horizon exhaustion requires perturbed-start successes to consume more control steps than comparison-family successes."
- claim: C-0046
  metric: frac_closed_gripper_slip
  group: robot_init_failures
  direction: above
  threshold: 0.0
  why: "A first-loss event of object separation while the executed gripper command is still closed is the signature of grasp slip; zero such cases rules it out as a first-loss cause."
- claim: C-0047
  metric: frac_early_open_release
  group: robot_init_failures
  direction: above
  threshold: 0.0
  why: "An executed open command preceding separation outside a validated release region is the signature of premature release; zero such cases rules it out."
- claim: C-0048
  metric: frac_wrong_object_lift
  group: robot_init_failures
  direction: above
  threshold: 0.0
  why: "A non-target object lifted while the intended one is never acquired is the wrong-object signature; its count directly deflates the apparent post-lift failure count."
- claim: C-0049
  metric: frac_in_region_scored_fail
  group: robot_init_failures
  direction: above
  threshold: 0.0
  why: "An intended object inside a same-task-validated placement region before cutoff yet scored a miss is a scorer false negative, a measurement artifact rather than a policy failure."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0046 grasp slip | Some failures' first event is object separation while the executed gripper command is still closed and before any open command. | No failure shows closed-gripper separation; all drops are preceded by an open command or by no lift. |
| C-0047 premature release | Some failures show an executed open command before separation, outside a release region validated on same-task successes. | No failure releases outside the validated region; separations occur under maintained closure or inside the region. |
| C-0048 wrong-object lift | Some failures lift a non-target object that follows the gripper while the intended object stays behind and is never acquired. | Every failure either never lifts or lifts and carries the intended object. |
| C-0049 scorer false negative | Some failures reach and stay in a same-task-validated placement region before cutoff yet are scored failures. | No failure reaches the validated region before cutoff, so scoring is not the artifact. |
| C-0041 horizon / C-0045 stall (shared tag) | A material share (>=3/10) still hold the intended object at the cutoff and Robot-init successes are longer than the comparison family's; the screen cannot yet say which of horizon vs stall. | Few/none are held at cutoff and successes are not longer, undercutting both the horizon and the stall accounts. |

## Design
- Manipulated variable: none (retrospective labeling); the comparison axis is family (Robot-init vs the Language comparison family) and outcome (failure vs success).
- Controlled variables: the same frozen deployed BCall policy, raw instructions, the same 30 cells per family, and one fixed, pre-registered rule set and threshold table applied identically to every trace; labels assigned blind to family and to the recorded outcome where feasible.
- Strongest simple baseline: the Language family (22/30) scored by the identical rules, so each first-loss category is read against a family that is only two placements stronger, and the no-lift category is read against the panel-wide 5/38 no-lift rate [OBS:context/latest_results.md].
- Model / data (smallest that can answer): the already-saved Robot-init and Language board traces (60 episodes), plus their float-sim twins; no model is run if channels suffice.
- Seeds (>= 3): labeling is deterministic, so robustness is enforced by two independent blind labelers whose disagreements are adjudicated by the pre-registered rules, plus 10,000-sample cell-bootstrap intervals on every reported fraction; the >=3 stochastic-seed requirement is carried by the dependent continuation E-0031.
- Known-answer / sanity test: inject one synthetic trace per category (a closed-gripper-slip trace, an early-open-release trace, a wrong-object trace, an in-region-scored-fail trace, a held-at-cutoff trace) and one clean success; require the scorer to recover every planted label and to tag the success as "placed in region."

## Metrics
- Primary (diagnostic): the per-category first-loss fractions over the 10 Robot-init failures listed in the predictions block, and the median success-length ratio (Robot-init / comparison).
- Secondary: the same fractions for the Language family; task composition and failing-base-task overlap across families; number of unscorable traces (reported in the numerator of any upper bound to keep it honest); inventory of which per-step channels were present.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change (after audit + reviewer) | Next stage |
|---|---|---|---|
| A category's fraction is clearly > 0 with a bootstrap lower bound above 0 | That first-loss mode occurs in Robot-init failures | Add an audited board observation and keep the corresponding C-0046/C-0047/C-0048/C-0049 as live, quantified | A |
| A category's fraction is 0 with a tight interval | That mode is not a first-loss cause here | Move toward refuting that claim for this family | A |
| >=3/10 held at cutoff AND success-length ratio > 1 | Horizon/stall remain the leading joint account | Keep C-0041 and C-0045 live; hand the held set to E-0031 | A |
| <3/10 held at cutoff OR success-length ratio <= 1 | Horizon exhaustion cannot carry the deficit | Weaken C-0041 | A |
| Channels insufficient / many unscorable | Screen inconclusive from saved data | No status change; trigger the fallback re-log | A |

## Budget
- Max GPU-hours: 0 if the board channels were saved; else <= 2 GPU-h to re-log the 30 float-sim twin cells on GS11. A board re-rollout fallback (<= 12 board-hours, one job at a time) is deferred until E-0029 releases the Pi and is not part of this ticket's live cost.
- Max wall-clock: <= 1 day of offline analysis (plus the deferred fallback if needed).

## Pseudocode
```
# step 0 (gated, zero cost): inventory saved channels per trace
channels = inventory(robot_init_traces + language_traces)
assert_or_fallback(channels covers: object_pose, gripper_cmd, gripper_state,
                   termination_reason, destination_geometry)   # else re-log float twins

# calibrate per-base-task placement + release regions from SAME-TASK successes
regions = calibrate_regions(successes_by_base_task)

# label each failure with its FIRST loss-of-progress event (two blind labelers)
for trace in failures:
    label[trace] = first_loss_event(trace, regions, fixed_thresholds)
adjudicate_disagreements(label, rules)

# aggregate with 10k cell-bootstrap intervals; report success lengths by family
report(fractions_by_category, success_length_ratio, unscorable_count, channel_inventory)

# sanity: planted synthetic traces must recover their known labels
assert recover_planted_labels()
```
~~~

~~~prereg
# Preregistration — E-0031: Exact-cutoff frozen-policy continuation (horizon vs stall vs slip)

**In plain words.** For the failures where the robot was still holding the intended object when the clock ran out, we restore the exact end-of-episode state and let the same frozen policy keep acting for a fixed extra stretch. If it then places the object, the failure was just "ran out of time"; if it keeps the object stuck away from the goal, it was a goal-directed control stall; if the object has already slipped free, extra time cannot help. This is the only measurement that tells those three apart, and we run it in float simulation to avoid the single Pi (busy with another job).

- Type: discriminative
- Target claims: C-0041 (episode-horizon exhaustion), C-0045 (transport stall after lift), C-0046 (grasp slip during carry).
- Depends on: E-0030 (uses E-0030's "intended object still held at cutoff" set as the episodes to continue).
- Question (one sentence): When the frozen policy is continued a fixed duration from the exact cutoff state of a held-at-cutoff failure, does it complete the placement (horizon), persist off-goal (stall), or find the object already separated (slip)?

## Machine-readable predictions
```predictions
- claim: C-0041
  metric: frac_completed_within_extension
  group: held_at_cutoff_continuations
  direction: above
  threshold: 0.5
  why: "If the frozen policy completes the placement in most continued episodes, the original failures were a fixed-horizon time-out, supporting episode-horizon exhaustion."
- claim: C-0045
  metric: frac_completed_within_extension
  group: held_at_cutoff_continuations
  direction: below
  threshold: 0.5
  why: "If most continuations fail to complete while the object stays held off-goal, extra time does not help and a destination-directed transport stall is implicated instead of the horizon."
- claim: C-0045
  metric: frac_persist_off_goal
  group: held_at_cutoff_continuations
  direction: above
  threshold: 0.5
  why: "Objects that remain held in the same off-goal region across the extension are the direct signature of a transport stall."
- claim: C-0046
  metric: frac_object_separated_at_cutoff
  group: held_at_cutoff_continuations
  direction: above
  threshold: 0.0
  why: "If the object has already left the gripper at the cutoff, continuation cannot complete by itself; any such cases belong to grasp slip, not the horizon."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0041 horizon exhaustion | The continued frozen policy completes the placement criterion within the pre-specified extension in most held-at-cutoff episodes. | Most continuations exhaust the extension without completing. |
| C-0045 transport stall | The object stays held in the same off-goal region across the extension and placement never completes. | The object either completes placement (horizon) or had already separated (slip). |
| C-0046 grasp slip | At the cutoff the object is already separated from the gripper, so continuation needs a regrasp rather than completing. | The object is retained at the cutoff and either completes or stays held off-goal. |

## Design
- Manipulated variable: the number of extra control steps N appended past the original cutoff (N = the pre-registered extension; secondary sweep at 0.5N and 2N to check monotonicity).
- Controlled variables: the exact restored environment state, policy observation history, any queued action chunk, control timing, and — for the primary arm — the original policy-noise draw; the frozen deployed-equivalent policy; the same placement/release regions calibrated in E-0030.
- Strongest simple baseline: the held-at-cutoff successes of the comparison family continued identically (they should already be placed or complete immediately), and a nominal-start continuation of the same base tasks to check that extra time does not spuriously "rescue" everything.
- Model / data (smallest that can answer): only E-0030's held-at-cutoff float-sim episodes (expected <= ~10), each continued; no retraining.
- Seeds (>= 3): the original saved draw as the primary continuation, plus three fresh policy-noise draws per episode as secondary, to separate "this trajectory would have completed" from "completes only under a lucky draw."
- Known-answer / sanity test: (a) replay control — restoring the cutoff and stepping with the saved draw must reproduce the recorded final K frames to a fixed tolerance before any extension is read, verifying faithful state restoration; (b) plant a near-complete trajectory (intended object 2 cm from the goal moving inward) cut short → the continuation must complete; plant a clearly diverged trajectory → it must not.

## Metrics
- Primary (diagnostic): frac_completed_within_extension, frac_persist_off_goal, and frac_object_separated_at_cutoff over the held-at-cutoff continuations.
- Secondary: steps-to-completion distribution for completers (relative to the original horizon); monotonicity across the 0.5N/N/2N sweep; completion rate under the saved draw vs fresh draws; the nominal-start continuation completion rate as a "extra time rescues everything?" control.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change (after audit + reviewer) | Next stage |
|---|---|---|---|
| frac_completed_within_extension > 0.5 under the saved draw, and the nominal control does not trivially complete everything | The held-at-cutoff failures were a fixed-horizon time-out | Support C-0041 in float sim; owe a board confirmation before a board claim | A |
| frac_persist_off_goal > 0.5 and completion < 0.5 | Extra time does not help; destination-directed transport stalls | Support C-0045, weaken C-0041 | A |
| frac_object_separated_at_cutoff > 0 | Those episodes are grasp slip, not horizon | Attribute that share to C-0046, remove it from the horizon numerator | A |
| Replay control fails to reproduce the recorded tail | State restoration is not faithful | No status change; redesign restoration | A |
| Mixed / wide intervals | No single post-lift mode dominates | Keep C-0041/C-0045/C-0046 live with quantified shares | A |

## Budget
- Max GPU-hours: <= 3 (float-sim continuation of ~10 episodes x 4 draws x a 2x extension sweep). No Pi.
- Max wall-clock: <= 1 day. A board confirmation of the actual board held-at-cutoff failures (<= 12 board-hours, one job at a time) is deferred until E-0029 releases the Pi and is not part of this ticket's live cost.

## Pseudocode
```
held = E0030.held_at_cutoff_set            # dependency
for ep in held:
    s = restore(ep.cutoff_state, ep.obs_history, ep.action_queue, ep.rng)  # exact
    assert replay(s, ep.saved_draw, K) ~= ep.recorded_tail                 # sanity
    for draw in [ep.saved_draw] + three_fresh_draws:
        for N in [0.5N0, N0, 2N0]:
            out = run_frozen_policy(s, steps=N, draw=draw)
            record(completed(out), held_off_goal(out), separated_at_cutoff(ep))
# controls: continue comparison-family held successes and nominal-start same tasks
report(fractions, steps_to_completion, monotonicity, draw_sensitivity, controls)
assert planted_near_complete_completes() and planted_diverged_does_not()
```
~~~

~~~brief
**What changed.** Nothing is tested yet this round; we turned the leading question about the weakest robot-start family into two concrete, cheap experiments and arranged both to avoid the single robot board, which is busy with another job.
**Question.** Is the perturbed-start family weak because otherwise-good placements simply run out of time (an evaluation artifact), or because the robot drops the object, gets stuck short of the goal, or lifts the wrong thing?
**Result.** First, a no-accelerator screen will label each saved failure by the first thing that went wrong — never lifted, wrong object, dropped while gripping, released too early, stuck/held at the deadline, or a valid placement wrongly scored as a miss. Then, for the failures still holding the object at the deadline, a continuation restores the exact end state and lets the same frozen policy act for a fixed extra stretch: if it places the object, the cause was "ran out of time"; if it stays stuck, it was a control stall; if the object already slipped, extra time cannot help.
**Why we think so.** This is a design, not a result; it rests on existing logs and on the fact that at least five of the ten failures followed a lift. The screen costs no accelerator time if the recordings were saved; the continuation runs in simulation (about three accelerator-hours) because the same weakness shows up there too.
**What would prove it wrong.** If almost nothing is still held at the deadline, or extra time rescues nothing, the "ran out of time" explanation is dead.
**Disagreements.** None; both prior views (before-lift reach errors and after-lift carry errors) are covered by these tests plus the two already running.
**Next.** Queue both, wait for them and the two running board/sim experiments, then analyze; a board confirmation is owed once the board frees up.
~~~

## Next-stage reasoning (my vote)

I have designed the full post-lift discriminator set (E-0030 screen + E-0031 continuation), which together separate all three targets — episode-horizon exhaustion (C-0041), transport stall (C-0045) and grasp slip (C-0046) — plus the premature-release, wrong-object and scorer-artifact modes (C-0047/C-0048/C-0049). The pre-lift mechanisms (C-0037/C-0038) and shared-difficulty (C-0040) are covered by the running paired simulation E-0024, and ranking stability (C-0042) by the running board repeat E-0025. There is nothing further worth designing or proposing without results: proposing solutions (P) is premature with no supported mechanism, and more design (D) would pad. So the cheapest next reduction of the largest uncertainty is to let the queue run and analyze. A is legal because this thread has experiments running (E-0024, E-0025) and now queued (E-0030, E-0031). No split — one screen-plus-continuation experiment pair separates these hypotheses, so they stay together. Priority stays high: T01's result resolves whether the Robot-init weakness is a real control deficit or an artifact, which directly reshapes the child thread T04 (teacher-inherited behaviour under init shift) and the main direction.

```vote
next: A
focus: [C-0027, C-0041]
reason: "Wait for and then analyze thread T01's experiments on the weakest perturbed-robot-start family (C-0027): the new zero-GPU screen E-0030 that labels each saved failure by its first loss event, the new float-sim exact-cutoff continuation E-0031 that tells episode-horizon exhaustion (C-0041, ran out of control steps) apart from a transport stall (C-0045, stuck short of goal) and grasp slip (C-0046, object dropped in carry), and the already-running paired simulation and board repeat; both new tickets avoid the single Pi, which is occupied by the paraphrase job E-0029."
est_cost_gpu_h: 3
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```