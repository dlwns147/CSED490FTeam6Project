# Candidate for E-0057 (from your own reading of E-0042 p4; First-test results in p4.md and p5.md)

Claim to test: the head trained on paired camera views (t2_l10_p4_plain.pt) solves more episodes than the LIBERO-10 head in use (t2_l10_dagger3bcall.pt) over the whole LIBERO-Plus LIBERO-10 perturbation suite, at the delay measured on the board, without losing nominal success. Method: plain view augmentation, existing. `Contribution: none`: the result is a better baseline for goal D1 and opens the board run, never a claim of a new method.

Goal D1 acceptance (CHARTER 1.1): board-measured success above the incumbent on LIBERO-10 with an audited sim screen. This prereg registers that sim screen (stage S) and states what the board stage would then be; the board stage is a separate prereg.

Shown (development units, one training seed, unaudited): moved view 20/60 -> 39/60, +26.9 pp [+8.0, +46.5] by task; nominal 51/60 -> 48/60, -1.3 pp [-14.6, +13.3]. The gain in command error survives the real Hailo-8L features: ratio 1.001 [0.970, 1.061] (p5). Both heads need 2 control steps (100 ms) of delay; the trained head is 2.9 ms slower per decision, cause unknown.

Open objections the body must answer:
1. The training states come from 7 of 10 tasks. On tasks 3, 8, 9 moved-view success did not change (7/16 for both) and nominal success fell from 12/16 to 8/16; on 26 gate rows of task 8 the trained head is clearly worse (command error +0.13 to +0.23). A whole-suite gain may hide a loss there. The PI's own proposal was to retrain with all ten tasks first; your reading tests the head as it is first. Register what result sends the work back to that retraining.
2. Only camera views were augmented. The other six families (Background, Light, Sensor, Language, Robot, Object) can gain, stay or lose; the per-family reading and the action for "Camera gains, others lose" must be fixed in advance.
3. The incumbent did not get the 4,000 extra updates: the contrast is of two heads, not of the augmentation. Say so in the claim. A nominal-only, equal-update control is needed only if the result is to be attributed; decide and give the reason.
4. Units already used: the 105-cell panel of Q-Pi35 (E-0032, E-0035), the 45 cells of E-0042, the 30 cells of p4 (15 of them new). Choose untouched cells and inits; the development cells stay out of the verdict. The training rollouts used inits 20 to 38.
5. The "first close holds" metric misses wide objects (soup cans 6.4 cm, moka pot 5.6 cm: the 4 cm rule, p5 step 4). Success is the endpoint; grasp events need a rule based on the hold flag.

Facts for the design: the runner is E-0042's code/run_cell.py as copied by p4 (head chosen by an environment variable, 2-step delay, decision every 8 steps, 4 flow steps, paired seeds and noise, 520-action cap; its feature path is the float student, not int8); it repeats itself exactly (60 of 60, 17 of 17 episodes). Speed: 360 episodes in 31 min on 4 GPUs. Available: gs09 8 x RTX 3090. Budget: at most 6 GPU-h and 2 h wall. Simulation in pi0.5's favour is known for 105 cells (85/105); the head in use solved 66/105 on the board there.
User limits: simulation first, the board once at the end (D-034); fix seeds; keep experiments fast; split by task and family, never the average alone; picture sheets of a few episodes are for diagnosis only.
Where (the PI's assignment): gs09 GPUs 4-7, container dlimp, cores 32-63; GPUs 1-3 free for a second lane.
