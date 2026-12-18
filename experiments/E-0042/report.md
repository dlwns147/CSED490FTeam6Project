Status: built and checked, not locked, registered run not started (2026-12-18). Ready to lock once the readings under "Must decide before the lock" are accepted.

No registered unit was run in any arm. All checks use initial states 10-12 and seed 7000. No success figure by arm was computed.

## Must decide before the lock

Decisions that can change the result:

1. **Destination.** The prereg says "within 8 cm horizontally of that object's destination". Built: distance to the footprint of the benchmark's goal region, 0 inside it. With distance to the region's centre, the hand is 9.1 cm (microwave) and 11.0 cm (two pots) away at the median release, so none of the 11 smoke releases in those two tasks would be NEAR. With the footprint, 47 of 48 smoke releases after a carry are NEAR; with the centre, 35 of 48 lie within 8 cm. To switch: change the default of `--mode` in `code/run_cell.py` to `centre`; the smoke run would then need repeating.
2. **Gripper open.** Built: measured finger opening of 4 cm or more. Closing on the object, a missed closed grasp, and turning the stove knob with closed fingers are therefore FAR. A NEAR picture can affect a grasp only until the fingers pass 4 cm.
3. **Units.** The prereg does not name the 2 episodes. Built: initial states 0 and 1, seeds 5000 and 5001.
4. **First-failure groups.** The prereg does not say in which arm the first failure is read. Built: arm PP. That selects units on PP's outcome and inflates I and S inside the groups, so only the sign can be used, as description.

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

## Sanity checks

| Check | Result |
|---|---|
| 1a. PP equals the E-0032 runner; CC equals the clean scene with the same text (forced decisions and own noise off; cells 72, 744, 1707) | pass, 6 of 6 episodes, every step (206-522 steps); largest difference is the log's rounding (0.005 cm). Repeated on the final code |
| 1b. PP with forced decisions and own noise on vs off, 14 smoke cells | same outcome in 10 of 14; hand paths differ by 4.4 cm (median). Two things change at once (noise draws and forced decisions), so this is not the effect of forcing alone |
| 2. Pictures, 20 frames per family | pass. Sensor: identical before corruption. Camera: wrist identical; third person identical when drawn from the clean camera pose. Background: same geometry; unchanged surfaces differ by 0.78 of 255 (third person) and 0.25 (wrist). Physics unchanged by drawing in 60 of 60 |
| 3. Phases recomputed from logs | equal in 56 of 56 episodes; arms identical until their views first differ in 56 of 56 |
| Repeat of one episode | identical |

I looked at about 12 picture pairs: only texture, viewpoint or corruption differs. The wrist picture is perturbed only in Background cells; in Camera and Sensor cells the swap changes the third-person picture alone.

- `test_analyze.py`: all pass (IMAGE, STATE, BOTH, OPEN, no gap, 45- and 30-cell verdicts that differ, refusal of missing or extra units, wrong phases, unequal starts; rule rows read by `scripts/score.py`, which says "invalid" until the lock exists).
- `launch.sh`: refuses the full run without a lock, and registered initial states in any other run. Killed midway, the same command finished the rest and left finished files unchanged. Simulated GPU loss: exit 4, refuses to start while the GPU is lost, then resumes.
- Image probe ran on 44 smoke entries, coverage probe with pi0.5 on 20. Their smoke output is not evidence.

## Smoke run and cost

- 14 cells, all ten tasks, 4 arms, 56 episodes, no failures: 667 s on 4 GPUs (8 clients, 16 threads).
- Episode: mean 50 s, median 40, longest 217 (glass blur, cells 1879 and 1880).
- Forced decisions per episode: median 7, at most 35. NEAR is 53% of steps.
- Full run, 360 episodes: about 40-70 min wall, 3-5 GPU-h (budget 8; scaling the smoke run directly gives 4.8), about 1 GB of output (192 GB free).
- Coverage probe, only for STATE or BOTH: estimated 30 min on one GPU.

## Known limits

- I - S equals PC - CP exactly, so the IMAGE / STATE split rests on those two arms.
- The perturbed and clean scenes differ in picture only; the physics is always the perturbed cell's.
- Harmless renderer messages appear when a client exits.

## Commands (project root, dlimp container)

- Run or resume: `bash experiments/E-0042/code/launch.sh`
- After `EXIT 0`: `bash experiments/E-0042/code/finalize.sh` (analysis and image probe)
- Coverage probe: the command is printed by `finalize.sh`

Evidence kept in `/SSD/dl_imp_vla/work/E-0042/out`: `smoke2`, `noforce`, `ref`, `san_final`, `pics`, `picsK`, `picsS`.
