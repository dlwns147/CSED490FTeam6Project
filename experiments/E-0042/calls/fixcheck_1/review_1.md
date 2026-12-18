ok_to_lock: false
sha256 (experiments/E-0042/prereg.md): b298334ba383ab4623eb25e217a29e73cbcb9e6182f5572cdd38d1168e07ff37

# Review 1 of E-0042 (2026-12-18)
Read only: no simulation, no GPU. Numbers come from the stored traces (E-0032 base, g301, g311, g333) and the LIBERO-Plus files. Power figures are my own rough simulation, not measurements.

**Summary.** Power and cell matching are fine. The switch point is not: it splits the episode into "before" and "after" the first hold, not into "picture now" and "drifted state". It also leaves out the missed grasps. Issue 1 fixes both with the same 360 episodes. Issues 2-4 are wording or runner fixes; issue 5 limits the action.

## Must fix before lock

### 1. The switch at the first hold does not separate the two causes, and drops the missed grasps
**Problem.**
- After the first hold, a successful episode still runs for a median of 166 steps (range 38-251; E-0032 base, perturbed cells): the carry and, in two-object tasks, the whole second pick and place. Drift caused by the stage 2 picture in that time counts as image effect I.
- The state at the switch is made by the stage 1 picture. S > 0 therefore means "the earlier picture left a lasting error" (for example an off-centre grip), not "training lacks these states".
- In these three families the analysis has 11 of the 18 target cells: 7 placements (42, 72, 211, 259, 817, 1707, 1788) and 4 missed grasps or empty carries (288, 685, 744, 1879). The first three of those 4 never raise an object 3 cm in any of three stored runs; 1879 does in one of three. About 10 of the 45 cells are lost this way, all failures.

**Wrong conclusion.** Cell 211 fails on the second mug. Suppose the perturbed picture bends the path slightly over 150 steps and the last centimetres are handled correctly. PP and CP fail, PC and CC succeed: the rule says IMAGE, and training targets invariance at release. The cause was drift. The same verdict would also be applied to grasps, which were never tested.

**Fix: switch by distance, not once.** Paste over Design (switch sentence), Analysis set and the estimand names:
> Phases: a step is NEAR when (a) the gripper is open and the hand is within 8 cm horizontally of a goal object not yet delivered, or of the goal knob, door or drawer handle; or (b) a goal object is held and the hand is within 8 cm horizontally of that object's destination. All other steps are FAR. Phases are computed from simulator state, identically in all arms. The first letter of an arm is the view in FAR steps, the second the view in NEAR steps. Each phase change forces a new decision in all four arms.
> Analysis set: all 90 units. No unit is selected on an outcome.
> I (near-picture effect) and S (far-picture effect, acting through the state in which the hand arrives) keep their formulas. S is not by itself evidence that training lacks those states.
> Reported apart: units whose first failure is a grasp and units whose first failure is a placement. An action on grasp or on release needs I (or S) to have the same sign in that group.

In clean runs the last 8 cm take a median of 37 steps before the first close (quartiles 27-48) and 27 before the first release (17-35), so about 3-5 decisions at 8 steps each. Without the forced decision, up to about 10 of those steps would still follow the old picture.

### 2. STATE would trigger a data change without testing coverage
**Problem.** With either switch, S > 0 fits two accounts: the states are outside the training data, or the states are ordinary but too far off to recover in time. The stored-state probe in Secondary compares P with C only, so it cannot tell them apart.

**Wrong conclusion.** The far picture leaves the mug gripped 3 cm off centre. The head then acts as pi0.5 would, and the mug still lands off. STATE -> new states are added to the data. E-0032 already gave no gain from extra pi0.5 labels on the head's own states.

**Fix.** Paste into Secondary and Actions:
> Coverage probe, required before acting on STATE or BOTH: at NEAR entry in arms PC and CC, with the clean picture, distance in cm between the head's and pi0.5's next 8 hand positions, against two noise draws of the head. Coverage is supported only if this distance is larger in PC than in CC (95% cell bootstrap lower bound > 0). Otherwise STATE means "prevent the early picture error", and the next design is picture invariance during the approach.
> Image probe, required before acting on IMAGE: the P-to-C action distance at the same stored NEAR states exceeds the distance between two noise draws (same bootstrap).

### 3. The instruction text also changes between the perturbed and the clean cell
**Problem.** The policy receives the file name as text. Stored examples: "put both moka pots on the stove **table 24**"; "turn on the stove and put the moka pot on it **view 0 0 100 6 2 initstate 0**". The clean task has no suffix. "Only the rendered picture differs" and sanity (1), "CC = the plain clean environment", cannot both hold.

**Wrong conclusion.** If the builder takes CC from the clean environment, the CC - CP difference includes a text change that is credited to the picture. If the cell text is kept, sanity (1) fails. The text effect is probably small, since Light cells carry a suffix too and show no gap to pi0.5, but it has not been measured.

**Fix.** Paste into Design and Sanity:
> All four arms use the perturbed cell's own instruction string, as in E-0032. Sanity (1): CC equals the clean environment given that same string.

### 4. The head sees two frames, so a switch creates a false jump
**Problem.** Each decision takes the current and the previous frame. At a switch, one is P and the other C. For Camera cells this looks like sudden motion of the whole scene. It happens only in PC and CP.

**Wrong conclusion.** Both mixed arms lose success for a reason absent from PP and CC. That lowers PC - PP and CP - PP and raises CC - CP and CC - PC. I and S move towards each other, and a pure cause can read as BOTH.

**Fix.** Paste into Design:
> At every decision both input frames are rendered in the view of the current phase (the previous physical state is re-rendered). The random numbers of the Sensor corruptions come from their own generator, seeded by unit and step, so they are equal across arms.

Sanity (1) for PP should then be run with forced decisions and the separate generator switched off, because both differ from the E-0032 runner.

### 5. Camera is a different kind of cause from Background and Sensor
**Problem.** Background changes textures and Sensor corrupts the same view; Camera moves the viewpoint, so the mapping from picture to position changes. Camera also has the largest gap (table below), so it can carry the pooled verdict.

**Wrong conclusion.** Camera alone gives I > 0 and the pooled rule says IMAGE. The next design trains texture invariance, which does nothing for a moved camera.

**Fix.** Paste into Rule and Actions:
> The rule is applied to the pooled 45 cells and again to the 30 Background and Sensor cells. The action follows the 30-cell verdict for appearance changes. Camera is reported apart (15 cells, descriptive). If the two verdicts differ, no common action is taken. An action names the families it rests on.

## Checked, no change needed
**Power.** The rule is not nearly sure to return OPEN.

| set | cells | PP success (3 stored runs) | expected CC (clean run, same tasks) | gap |
|---|---|---|---|---|
| prereg analysis set (object raised 3 cm) | about 35 of 45 | 60% (one run) | 90% | about 31 points |
| all 45 (issue 1) | 45 | 49% | 91% | about 42 points |
| Background / Camera / Sensor | 15 each | 44 / 36 / 67% | 89 / 96 / 90% | 45 / 60 / 23 points |

- Clean cells are near ceiling, but the perturbed ones are not, so there is room for the gap.
- Simulated at 2 episodes per cell, the 95% interval for I is about 0.3 wide if IMAGE is true. A pure cause gets its correct verdict in about 96% of runs, for both sets and for the 30 cells without Camera.
- If the true gap is half as large, the prereg set is correct in 77-79% of runs (about 20% OPEN); all 45 cells in about 96%.
- Assumptions: the second initial state behaves like the first, and the clean rate per task (6 initial states) applies to the cell. More initial states are not needed.
- A mixed cause (75% image) mostly returned BOTH, so "the larger one first" will often decide the action: quote I - S with its interval.

**Placement offset as primary: no.** As defined (mug, drawer) it exists for 13 of the 45 cells. Keep it secondary.

**Matching.**
- All 45 cells have a clean counterpart with the same initial state: object and hand start positions agree to 0.00 cm with the clean run at initial state 0. The benchmark loads the clean task's initial-state file for these names.
- The 15 Background cells differ from the clean task file only in the scene name. Their scene files have the same shapes, bodies, lights and cameras; only textures differ, on the table and in some cells the surroundings.
- Sensor corruption is applied to the third-person picture only, not the wrist picture.

**A stored-data substitute: none found.** I compared early hand paths, perturbed against clean, from the same start. At step 20 the median distance is 1.3-2.6 cm in these families, but 1.1 cm in Light, which has no gap to pi0.5, and the clean run used another noise seed. It cannot separate picture from noise. Pictures and encoder features of the evaluation runs were not kept.

**Budget.** Still 360 episodes at 1.1 GPU-min, about 6.6 GPU-h before second renders and the pi0.5 probe. The margin to 8 GPU-h is thin: time the smoke run first.
