# E-0042 — Why does the LIBERO-10 head place and grasp off target when the scene is perturbed: the image it sees now, or the state it has drifted into? (project track, D1)

- Id: E-0042. Runs on: gs09 simulation. Policy: t2_l10_dagger3bcall with the simulated board delay (as in E-0032's base evaluation).
- Grounding: process/analysis/261218-D1-L10-cause.md (post hoc). On LIBERO-Plus LIBERO-10 the head solves 66/105 on the board, pi0.5 85/105 in sim. Of the 24 cells only pi0.5 solves, 18 are off-centre placements or missed grasps. Unperturbed, the same head solves 55/60. Time, int8 encoder and stage memory are ruled out as main causes. Published work in the repository does not separate the two causes below for a small student.
- Gap: two causes predict the same failures and ask for different training: (IMAGE) the perturbed picture shifts the hand at that moment -> train the encoder or head to give the same action under both pictures; (STATE) the hand has drifted into states the training data lack -> change the states in the data.
- Design: 2 x 2 in one episode. Stage 1 view (before the switch) is perturbed P or clean C; stage 2 view (after it) is P or C. The physical state, seeds, delay draws and flow noise are the same in all four arms; only the rendered picture differs. Switch: the first decision after a goal object has been held for 10 steps and raised 3 cm. Arms PP, PC, CP, CC.
- Units: the 45 Background, Camera and Sensor cells of E-0032's panel, 2 episodes each (90 units, 360 episodes). Cell is the cluster. Excluded families, stated as scope: Language, Robot, Object, Light (no clean picture of the same state, or no gap).
- Analysis set: units whose stage 1 reaches the switch under both P and C. Units that do not are counted as stage 1 outcomes of PP and CC and reported apart.
- Estimands on that set, success at the end of the episode:
  image effect I = mean of [y(PC) - y(PP)] and [y(CC) - y(CP)];
  state effect S = mean of [y(CP) - y(PP)] and [y(CC) - y(PC)].
- Interval: two-sided 95% bootstrap over cells, stratified by family, 20k, seed 20261218.
- Rule, in this order: BOTH if I and S each have a lower bound > 0; IMAGE if only I has and the interval of I - S lies above 0; STATE if only S has and the interval of S - I lies above 0; else OPEN.
- Rival predictions: IMAGE: I about the whole CC - PP gap, S near 0. STATE: the reverse. A fixed imprecision: CC - PP near 0 and both effects near 0 -> OPEN, and the leading account is wrong.
- Secondary: placement offset at the first release (mug to plate centre; bowl sideways position in the drawer) and first-grasp success, same contrasts; results by family and task; and, with no rollout, the action the head gives to P and to C at the same stored state, as a distance along the hand's path in cm, against two noise draws of the same picture.
- Sanity: (1) CC with the swap code = the plain clean environment, step by step; PP = the E-0032 runner. (2) Copied-state pictures differ from the source only by the perturbation (checked on 20 frames per family, and physics unchanged by rendering). (3) Switch timing identical in PP and PC, and in CC and CP.
- Budget: <= 8 GPU-h, gs09 GPUs not in use.
- Actions: IMAGE -> the next design trains picture invariance at grasp and release, gated first. STATE -> the next design changes the states in the training data, gated first. BOTH -> the larger one first. OPEN -> no training on this account.
- Scope: this head, three families, simulation. It says what drives the failures, not that a training change fixes them.
