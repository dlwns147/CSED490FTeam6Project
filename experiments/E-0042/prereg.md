# E-0042 — Why does the LIBERO-10 head place and grasp off target when the scene is perturbed: the image it sees now, or the state it has drifted into? (project track, D1)

- Id: E-0042. Runs on: gs09 simulation. Policy: t2_l10_dagger3bcall with the simulated board delay (as in E-0032's base evaluation).
- Grounding: process/analysis/261218-D1-L10-cause.md (post hoc). On LIBERO-Plus LIBERO-10 the head solves 66/105 on the board, pi0.5 85/105 in sim. Of the 24 cells only pi0.5 solves, 18 are off-centre placements or missed grasps. Unperturbed, the same head solves 55/60. Time, int8 encoder and stage memory are ruled out as main causes. Published work in the repository does not separate the two causes below for a small student.
- Gap: two causes predict the same failures and ask for different training: (IMAGE) the perturbed picture shifts the hand in the last centimetres; (STATE) the hand arrives in a state that an earlier picture had already spoiled.
- Design (revised after review_1; prereg.r1.md is the reviewed version): 2 x 2 of the view. Phases: a step is NEAR when (a) the gripper is open and the hand is within 8 cm horizontally of a goal object not yet delivered, or of the goal knob, door or drawer handle; or (b) a goal object is held and the hand is within 8 cm horizontally of that object's destination. All other steps are FAR. Phases are computed from simulator state, identically in all arms. The first letter of an arm is the view in FAR steps, the second the view in NEAR steps: P = perturbed, C = clean. Arms PP, PC, CP, CC. Each phase change forces a new decision in all four arms.
- Held the same in all arms: initial state, seeds, delay draws, flow noise, and the instruction string of the perturbed cell (as in E-0032). At every decision both input frames are rendered in the view of the current phase (the previous physical state is re-rendered). Sensor corruption draws come from their own generator, seeded by unit and step.
- Units: the 45 Background, Camera and Sensor cells of E-0032's panel, 2 episodes each (90 units, 360 episodes); cell is the cluster. All 90 units are analysed; none is selected on an outcome. Out of scope: Language, Robot, Object, Light.
- Estimands, success at the end of the episode:
  near-picture effect I = mean of [y(PC) - y(PP)] and [y(CC) - y(CP)];
  arrival-state effect S = mean of [y(CP) - y(PP)] and [y(CC) - y(PC)]. S is not by itself evidence that training lacks those states.
- Interval: two-sided 95% bootstrap over cells, stratified by family, 20k, seed 20261218.
- Rule, in this order: BOTH if I and S each have a lower bound > 0; IMAGE if only I has and the interval of I - S lies above 0; STATE if only S has and the interval of S - I lies above 0; else OPEN. Applied to the 45 cells and again to the 30 Background and Sensor cells. The action follows the 30-cell verdict, for appearance changes. Camera (15 cells, a moved viewpoint) is reported apart, descriptive. If the two verdicts differ, no common action is taken.
- Rival predictions: IMAGE: I about the whole CC - PP gap, S near 0. STATE: the reverse. A fixed imprecision: CC - PP and both effects near 0 -> OPEN, and the leading account is wrong. Expected gap from stored runs about 42 points on 45 cells (review_1).
- Reported apart: units whose first failure is a grasp and units whose first failure is a placement. An action on grasp or on release needs I (or S) to have the same sign in that group.
- Image probe, required before acting on IMAGE: at the same stored NEAR states, the distance in cm between the head's next 8 hand positions under P and under C exceeds the distance between two noise draws of the same picture (95% cell bootstrap lower bound of the difference > 0).
- Coverage probe, required before acting on STATE or BOTH: at NEAR entry in arms PC and CC, with the clean picture, distance in cm between the head's and pi0.5's next 8 hand positions, against two noise draws of the head. Coverage is supported only if this distance is larger in PC than in CC (95% cell bootstrap lower bound > 0). Otherwise STATE means "prevent the early picture error". The probe may run after the main result; NEAR-entry states are stored for it.
- Secondary: placement offset at the first release where it is defined (mug, drawer; 13 cells); results by family and task; number of forced decisions per arm.
- Sanity: (1) CC equals the clean environment given the same string, and PP equals the E-0032 runner, step by step, with forced decisions and the separate noise generator switched off; PP with them on is compared with PP without on the smoke cells and reported. (2) Copied-state pictures differ from the source only by the perturbation (20 frames per family); rendering leaves the physics unchanged. (3) Phases recomputed from the logs equal those used.
- Budget: <= 8 GPU-h for the main run; the smoke run is timed first and the PI told if the projection exceeds it.
- Actions: IMAGE with its probe -> the next design trains picture invariance at grasp and release. STATE -> by the coverage probe: states added to the data, or picture invariance during the approach. BOTH -> the larger one first, quoting I - S with its interval. OPEN -> no training on this account. Every design goes through the gate first, and names the families it rests on.
- Scope: this head, simulation, three families. Forced decisions at phase changes make all four arms differ from the deployed timing. The result says what drives the failures, not that a training change fixes them.

- Decisions after exec_1 (2026-12-18, before any registered unit; they fix how the phase rule is read):
  (1) Destination distance is measured to the edge of the goal region (exec_1: 47 of 48 smoke releases are NEAR; to the centre 35 of 48).
  (2) Gripper open = finger opening >= 4 cm to ENTER phase (a). Once entered, phase (a) lasts until the object is held (raised 3 cm, or held for 10 steps) or the hand is more than 8 cm away, also while the fingers close, miss, or turn a knob or handle. Otherwise the closing itself, where 8 of the target failures happen, would be seen in the FAR view.
  (3) Units: initial states 0 and 1 of each cell, seeds 5000 and 5001.
  (4) Units are grouped by their first failure in arm PP. That selects on an outcome, so the groups are read for sign only, as registered, never for size.
  (5) "Clean" is the LIBERO-Plus unperturbed scene.

  (6) If rule_resolved and rule_nogap are both 1, the gap is too small to act on: the result is kill and no training follows, whatever analyze.py names.
- Fix-checked: fixcheck_1, sha256 0f820423a417c2edd494298aff477d02f4ede9fe94fdc5c3603dd8c8b7b2cb77; item (6), the sentence it asked for, and this line were added after it.

```predictions
- {role: win, metric: rule_resolved, group: V30, vs: OPEN, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
- {role: kill, metric: rule_nogap, group: V30, vs: OPEN, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
```
rule_resolved = 1 if the 30-cell verdict is IMAGE, STATE or BOTH. rule_nogap = 1 if the upper bound of CC - PP on the 30 cells is below 10 points. Both 0 for group OPEN.
