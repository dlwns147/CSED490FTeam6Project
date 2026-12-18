status: done

No registered unit was run in any arm. All checks use initial states 10-13 and seed 7000. No success figure by arm was computed.

## Must decide before the lock

Nothing is open. Items 1-5 of "Decisions after exec_1" in prereg.md are built as written. Where item 2 leaves room, the code does this (objecting to any of these means a code change):

- "More than 8 cm away" is measured from the object or handle that made the step NEAR. If the hand was near several, it stays NEAR while any of them is within 8 cm.
- "Raised 3 cm" is measured from the object's height at the start of the hold. "Held for 10 steps" means 10 steps in a row.
- If the object is delivered or the knob, drawer or door goal is done while the hand is still there, the step stays NEAR until the hand leaves.
- An object that slips out of closed fingers does not make the step NEAR again until the fingers reopen to 4 cm.

Reading per task:

| Task | Goal objects | Destination (footprint) | Handle, only while its goal is undone |
|---|---|---|---|
| Stove on + moka pot | moka pot | stove cook region | stove knob |
| Bowl in bottom drawer, close it | black bowl | bottom-drawer region (moves with the drawer) | drawer bar |
| Mug in microwave, close it | yellow-white mug | heating region | door handle |
| Two moka pots on stove | both pots | stove cook region | none (the stove starts on) |
| Soup + cream cheese in basket | both | basket inside | none |
| Soup + tomato sauce in basket | both | basket inside | none |
| Cream cheese + butter in basket | both | basket inside | none |
| Two mugs on plates | both mugs | 3 cm disc at the centre of the left / right plate | none |
| Mug on plate, pudding to its right | mug, pudding | plate disc / region right of the plate | none |
| Book in caddy | book | back compartment | none |

Smaller readings, as built:

- Held: both finger pads touch the object, or it is at least 1 cm up and moves with the hand for 3 steps. It ends when the fingers open by 1 cm or the object slips 3 cm. Two-pad contact alone missed whole carries of pots and cans.
- Delivered: the benchmark's own goal condition is true and the object is not held.
- Clean view: the LIBERO-Plus fork's own unperturbed scene. Its textures differ slightly from standard LIBERO (mean 0.33-0.49 of 255); with the same actions the physics is identical.
- Delay: constant, 2 control steps, as in E-0032's base, so delay draws are trivially equal. A forced decision drops a plan still in flight; a plan due on that step is used first.
- Image probe: NEAR-entry states of all four arms, 30 cells; distances come from summed commands x 1.27 cm per unit, not from simulation. On smoke episodes the fitted value was 1.06 cm per unit (R2 0.84), so absolute cm are approximate; the fixed factor applies equally to both sides of the comparison.

## Phase rule, before and after the edit

Same trajectories scored with both rules (14 smoke cells, 4 arms, 56 episodes each). "First closure" here is the closing step and the 5 steps after it, so grasps that lift quickly count against the new rule.

| | Trajectories made with the old rule: old / new rule | Trajectories made with the new rule: old / new rule |
|---|---|---|
| Phase changes per episode, mean | 7.9 / 6.3 | 8.7 / 7.0 |
| Phase changes per episode, median | 7 / 7 | 7 / 7 |
| Phase changes per episode, most | 35 / 13 | 20 / 16 |
| Phase runs shorter than 4 steps | 13 of 388 / 10 of 295 | 16 of 430 / 16 of 336 |
| Share of steps NEAR | 0.53 / 0.62 | 0.53 / 0.62 |
| First closures in NEAR | 1 of 56 / 46 of 56 | not extracted |
| Missed grasps in NEAR | 0 of 53 / 53 of 53 | not extracted |
| Releases in NEAR | 47 of 48 / 47 of 48 | not extracted |

The phase does not flicker more than before.

New rule, 112 smoke episodes (14 cells, initial states 10 and 13, arms pooled). A first closure counts when every step from the start of the closing to the grasp is NEAR; a missed grasp when its first 5 steps are.

| Task | Episodes | First closures in NEAR | Missed grasps in NEAR | Releases in NEAR | Phase changes, median |
|---|---|---|---|---|---|
| Stove on + moka pot | 8 | 8 of 8 | none | none | 5 |
| Bowl in bottom drawer | 16 | 16 of 16 | none | 16 of 16 | 5 |
| Mug in microwave | 8 | 8 of 8 | none | 8 of 8 | 6 |
| Two moka pots on stove | 16 | 15 of 16 | 22 of 25 | 17 of 17 | 7 |
| Soup + cream cheese | 8 | 8 of 8 | 7 of 7 | 9 of 9 | 7 |
| Soup + tomato sauce | 16 | 11 of 16 | 43 of 44 | 11 of 13 | 7 |
| Cream cheese + butter | 8 | 8 of 8 | 2 of 2 | 8 of 8 | 7 |
| Two mugs on plates | 8 | 8 of 8 | none | 12 of 13 | 8 |
| Mug on plate, pudding | 16 | 16 of 16 | 15 of 15 | 21 of 21 | 9 |
| Book in caddy | 8 | 8 of 8 | 4 of 4 | 1 of 1 | 3 |
| All | 112 | 106 of 112 | 93 of 97 | 103 of 106 | 7 |

In the four exceptions I opened (first closures, initial state 10), the hand closed 8.1-8.4 cm from the object, just outside the radius. The other exceptions were not opened.

## Sanity checks

| Check | Result |
|---|---|
| 1a. PP equals the E-0032 runner; CC equals the clean scene with the same text (forced decisions and own noise off; cells 72, 744, 1707) | pass on the new code, 6 of 6 episodes, every step (206-522 steps); largest difference is the log's rounding (0.005 cm) |
| 1b. PP with forced decisions and own noise on vs off, 14 smoke cells | same outcome in 11 of 14; hand paths differ by 4.1 cm (median). Noise draws and forced decisions change together, so this is not the effect of forcing alone |
| 2. Pictures, 20 frames per family (picture code unchanged since, not repeated) | pass. Sensor: identical before corruption. Camera: wrist identical; third person identical when drawn from the clean camera pose. Background: same geometry; unchanged surfaces differ by 0.78 of 255 (third person) and 0.25 (wrist). Physics unchanged by drawing in 60 of 60 |
| 3. Phases and causes recomputed from logs | equal in 112 of 112 episodes; arm pairs identical until their views first differ in 112 of 112 |

I looked at about 12 picture pairs: only texture, viewpoint or corruption differs. The wrist picture is perturbed only in Background cells; in Camera and Sensor cells the swap changes the third-person picture alone.

- `test_analyze.py`: all pass, now with 5 step-by-step tests of the phase rule (missed grasp, closed hand never enters, 3 cm lift, 10 held steps, knob).
- `finalize.sh` in full mode on complete synthetic input (360 episodes: smoke logs relabelled, outcomes invented): first try **crashed** in `analyze.py` (a value that JSON cannot store). Fixed; it then ran to the end in 2 min 7 s, image probe included, and returned the planted verdict (IMAGE). Nothing was written under `results/full`.
- `launch.sh`: refuses the full run without a lock and registered initial states elsewhere. Retested with the new job queue: after a kill the same command finished the rest and left finished files unchanged; a simulated GPU loss gave exit 4 and a refusal to start.
- The probes use the stored NEAR entries and needed no change. The coverage probe was not rerun after the edit.

## Speed and cost

`launch.sh` now runs 5 clients per GPU (20 in all), 1 renderer thread each, pinned to CPU threads 32-63. Free clients take the next job from one queue, longest first; cells 1879 and 1880 are split into two jobs of two arms.

| | 2 clients per GPU | 5 clients per GPU |
|---|---|---|
| Smoke run | 56 episodes in 673 s | 112 episodes in 560 s |
| Episodes per minute | 5.0 | 12.0 |
| Seconds per episode, same 56 episodes | 54.7 | 67.0 |

- Traces: all 56 shared episodes are bit-identical in every logged array, pictures included.
- GPU memory: 6.0 of 24 GB on each GPU.
- Full run, 360 episodes: about 25-30 min wall, about 2 GPU-h (budget 8). Scaling the smoke run gives 30 min.
- Output about 1 GB (192 GB free). Coverage probe, only for STATE or BOTH: estimated 30 min on one GPU.

## Known limits

- I - S equals PC - CP exactly, so the IMAGE / STATE split rests on those two arms.
- The perturbed and clean scenes differ in picture only; the physics is always the perturbed cell's.
- Harmless renderer messages appear when a client exits.

## Commands (project root, dlimp container)

- Run or resume: `bash experiments/E-0042/code/launch.sh`
- After `EXIT 0`: `bash experiments/E-0042/code/finalize.sh` (analysis and image probe)
- Coverage probe: the command is printed by `finalize.sh`

Evidence kept in `/SSD/dl_imp_vla/work/E-0042/out`: `smoke3` (2 clients), `smoke5` (5 clients), `smoke2` (old rule), `noforce`, `ref`, `san_final2`, `pics`, `picsK`, `picsS`.

## Full run (PI, 2026-12-18)
EXIT 0, 360/360 episodes. 30 appearance cells OPEN, 45 cells BOTH, so no common action (results/full/stage.md). Audit pass.

## Breakdown and outputs
Family, task, first failure, offsets: results/full/stage.md; per-cell reading, the missing gap and the camera cells: audit.md. Image probe: 0.23 cm beyond noise, 8% of the 3 cm limit.

## Against published work
Not compared: no published view swap of this kind is in the repository's files.

## Cleanup
Raw logs kept on gs09 work/E-0042/out/full (cited by the audit); smoke output can go at the next cleanup.
