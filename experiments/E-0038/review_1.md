# E-0038 review 1 (Claude Opus subagent; design review, read-only)

Read: prereg.md, CHARTER.md section 1, E-0033 report + results/selection.md, E-0034 prereg/report, E-0035 prereg (seed lines),
E-0037 report, experiments/E-0033/code/rt_eval_e33b.py (F3 receptacle belt lines 784-797, target belt 821-834, success latch 1089-1092,
delay model 614/707-709), experiments/E-0034/code/gen_jobs.py (arm flags).

## Blocking issues

### 1. The rule cannot tell "motion makes stale observations costly" from "OURS is simply faster on any scene"
- What is wrong: the win row is OURS/TV throughput > 1.25 on the motion families alone. Throughput rewards time-to-success
  even with no motion: E-0034 median time to success OURS 6.0-7.3 s vs TV 16.1-18.4 s. Nothing in the design measures the
  ratio without continuous motion, so a GO does not show that continuous motion is what hurts TV. The rival's second prediction
  ("PI0 - OURS gap widens versus E-0034") is a cross-experiment comparison on different families and seeds, not a contrast
  the scorer can compute.
- Flip: GO -> "speed advantage carries with continuous motion" becomes "OURS finishes sooner whenever both succeed comparably;
  motion not shown to matter". The final-presentation dynamic claim (Actions: GO) would rest on a non-dynamic effect.
- Bound: throughput = p / (p*t_s + (1-p)*60 s). Static-like case, both arms p = 0.9, t_s 6.5 s vs 17 s: OURS 4.7/min, TV 2.5/min,
  ratio 1.87. Rival case (motion hurts OURS's placing more): OURS p = 0.60, TV p = 0.55 at t_s 7 vs 18 s: OURS 1.28/min,
  TV 0.89/min, ratio 1.43 > 1.25 and success difference +5 pp -> GO although the rival mechanism holds and OURS's relative
  advantage has shrunk from ~1.9 to ~1.4.
- Fix: add the same 100 seeds at belt speed 0 (M1/M2 flags with v = 0) for OURS and TV (cheap: static episodes are short) and
  decide on the motion interaction: GO needs the lower bound of log(ratio_v10) - log(ratio_v0) > 0 (TV loses more to motion
  than OURS) in addition to the current ratio and success rows; FUTILE / "rival" if the upper bound of that difference < 0.
  Alternative or complement: an OURS-SAT arm (our head, --mode sync --d 24 --E 12, as E-0033's SAT) isolates timing at a fixed
  policy; OURS vs OURS-SAT ratio > 1.25 is then the direct test of the stale-observation mechanism, and OURS vs TV stays the
  deployment comparison. State in the prereg which row carries the mechanism claim.

### 2. M1 success detector is undefined for a plate, latches on the env predicate, and counts held or swept bowls
- What is wrong: in LIBERO-Spatial the "receptacle" (obj_of_interest[1]) is the plate; "contained" has no meaning for a flat
  plate, and the harness's success is `ok |= info['is_success']` (env On predicate, latched at its first true step, and the
  vector env auto-resets inside a terminal step), so "1.0 s continuously while moving" is not implementable with the existing
  signal. The env predicate is true while the gripper still holds the bowl over the plate: E-0037 fact 7, successes counted
  with the gripper closed and the receptacle moving: OURS 34/50, PI0 41/68, TV 49/62. Under M1 a bowl held and co-moved over
  the plate for 1 s would pass. Two further paths pass without a placement: (a) the plate, now moving for the whole 60 s,
  drives into a bowl left on the table next to it (E-0037: episodes ending with the bowl within 0.08 m of the receptacle but not
  successful: OURS 18, PI0 14, TV 11) and tips it onto its rim -> contact + bowl above plate; (b) a bowl dropped on the plate
  may or may not be carried by a plate whose motion is a qpos write each step with instant reversals - not tested; if it is
  not carried, a released bowl leaves the plate within 1 s and only held successes remain.
- Flip: held co-motion is feasible for async arms and impossible for TV (a 1.2 s think freezes the hand while the plate moves up
  to 12 cm), so the M1 ratio would measure "who can hold a bowl over a moving plate", not placement; a GO on M1 would be an
  artefact of the detector. Swept successes add free successes to whichever arm leaves more bowls near the plate (OURS: most
  releases, 13.4 per episode).
- Bound: if 20 of OURS's ~50 M1 successes are held-only (E-0037 share 34/50 at the first success step) and TV has ~0 such,
  removing them cuts OURS throughput by roughly 40% (fewer successes and those episodes then run toward 60 s): a ratio of 1.4
  becomes ~0.85. Swept successes: half of 18 near-misses = +9 OURS successes, about +0.3 /min, enough to move the ratio by
  ~0.2-0.3.
- Fix: write the M1 predicate in the harness and disable env termination/latch for M1: success = for >= 1.0 s continuously
  (20 steps): bowl-plate contact, bowl centre within the plate footprint and above the plate top, no contact between bowl and
  either finger pad (and gripper command open), no bowl-table contact, AND provenance: the bowl was lifted >= 3 cm after the
  start and its last release happened with the bowl above the plate footprint. Time to success = start of the 1.0 s window + 1 s
  (state which). Log held-over-plate episodes and plate-pushes-bowl contacts as separate counts. Extend sanity (c): (i) scripted
  hold-and-co-move over the plate must NOT count; (ii) bowl on table touched/pushed by the moving plate must NOT count; (iii) a
  scripted release onto the moving plate stays on it and counts in >= 95% of 20 trials, through >= 3 reversals.

### 3. M2's kinematic belt keeps writing the bowl's position through the grasp, which is unphysical and penalises a paused gripper by construction
- What is wrong: the target belt (rt_eval_e33b.py line 825-832) writes qpos += v*dt every step until the bowl is >= 3 cm above
  its rest height. Between finger closure and 3 cm of lift the belt applies unbounded force: a gripper that holds still while
  closed has the bowl dragged through or out of its fingers. TV holds still 24 steps (1.2 s) per decision with the gripper
  command kept; during one think the belt moves the bowl up to 12 cm (> bowl radius) relative to stationary fingers. Async arms
  co-move and lift within a few steps. "Touching or pushing does not stop the belt" is right for one-finger contact, but a real
  conveyor cannot pull a grasped object out of a closed gripper.
- Flip: an M2 GO (or a large OURS-TV success gap) would come from a simulator artefact that makes TV's grasp-then-think
  pattern fail, not from stale observations. Conversely, if the artefact also tears grasps from OURS (lift takes ~10-20 steps),
  M2 collapses to the floor: E-0033 F1 v15 (same belt, release at 3 cm) had success OURS-L0 20%, TV 16%, PI0 8% on 50 episodes,
  making an INCONCLUSIVE almost certain and uninformative.
- Bound: TV closes, then (sync mode) usually runs <= 12 actions and pauses 24 steps; if the 3 cm lift is not completed inside the
  12-action chunk, the bowl moves 2-12 cm (mean run 1 s, so typically ~10 cm) relative to the fingers during the pause -> the
  grasp fails in most such episodes. With a lift needing ~15 steps after closure, nearly every TV grasp crosses a pause.
- Fix: stop driving the belt while the bowl is grasped (robosuite _check_grasp with both finger pads, or both pads in contact
  with the bowl), resume when the grasp is lost below 3 cm; pushes and single-pad contacts keep the belt running. Log per step
  whether the belt was suspended by grasp and report it per arm. Add to sanity (a): in 20 TV and 20 OURS episodes, the bowl is
  not dragged out of a closed two-pad grasp. Also restrict the belt range so the moving bowl cannot be carried onto or against
  the plate (use the --safe clearance against all other objects, including the plate), and define "rides again" as resuming
  from the bowl's current position with the range re-centred or clipped (state which).

### 4. Sixty seconds of kinematic plate motion in cluttered Spatial scenes: collisions with other objects and with the unlifted target
- What is wrong: M1 moves the plate by qpos writes for the full 60 s with range +-10 cm (lo/hi taken from the target belt's
  --amp, not from a clearance check on the plate). LIBERO-Spatial scenes have a second bowl, a ramekin, cookie box, wooden
  cabinet near the plate. In F3 the plate stopped at the first lifted release, so exposure was short; in M1 every failing
  episode runs ~60 s of motion. Penetrating writes launch or shove objects, including the target bowl before it is grasped
  (it becomes a moving target that M1 does not intend) - the "receptacle carries object across the table" case.
- Flip: per-task results become a mix of scene-collision outcomes; a task where the plate shoves the target bowl favours or
  penalises whichever arm reaches first, so per-task splits and the ratio are not interpretable as placement under motion.
- Bound: with the plate within 10-20 cm of other objects in several Spatial layouts, a +-10 cm sweep with random reversals for
  60 s visits the full range many times (mean run 1 s -> ~60 runs); any layout where an object sits inside the swept band is hit
  in essentially every episode of that task (10 of 100 seeds per task, 1 task = 10% of units).
- Fix: per scene, compute the plate's free range along the axis by a dry run against all other bodies (as --safe does for the
  target) and clip lo/hi to it; log plate-object contacts (other objects and target-before-lift) per episode; sanity (a) adds:
  in 20 OURS episodes per task, no non-target object is displaced > 1 cm by the plate. Tasks where the free range is < 4 cm are
  dropped before running (named in the prereg), not after.

## Non-blocking notes
- TV parity: E-0034's prereg required a clean-Spatial parity check (within 10 pp of the paper's 97.0%) before stage S, but the
  E-0034 report does not record its result; cite the record (file and number) in E-0038 rather than "parity-checked".
- Seeds: new inits 0-9 are disjoint from E-0035's training inits 20-39 (no leakage into N). Inits 0-4 were used for E-0033's
  family selection and 0-19 for E-0035's (lost) evaluation; harmless since the families are new, but state it.
- Delay model and clock are fair as written: OURS --dd_mix 0.07 (1 step 93%, 2 steps 7%) and TV --mode sync --d 24 --E 12 match
  E-0034's gen_jobs.py, and the belt advances every env step during TV holds.
- Sanity (b) uses OURS only; running TV at v = 0 there too doubles as the static control in issue 1.
- Breakdown: add per arm the count of successes where the gripper was open vs closed at the success window start (should be 0
  closed after fix 2) and grasp-suspension time (fix 3), so the report can show the detector is not gamed.

## Summary
1. GO can be reached from static speed alone (static ratio ~1.9; rival case ~1.4): add a v = 0 control (and/or OURS-SAT) and decide on the motion interaction.
2. M1 "contained" is undefined for a plate; env success latches while held (E-0037: 34/50 OURS successes held) and can be produced by the plate sweeping into a bowl; write a release + provenance + no-finger-contact predicate and test it.
3. M2's position-written belt drags a grasped bowl out of a paused gripper (up to 12 cm per TV think), so it favours async arms by artefact or floors all arms (E-0033 F1 ~8-20%); suspend the belt under a two-pad grasp.
4. M1's 60 s kinematic plate sweep hits other scene objects and the unlifted target; clip the range by a clearance dry run and log contacts.
5. Fairness of clock and delay model is fine; seeds do not leak from E-0035 (inits 20-39 vs 0-9); cite the TV parity record.
