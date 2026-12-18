```plan
goal: "D1"
question: "Does the same plain paired-view training, with states from all ten tasks and with every picture change the simulator can render from one state, raise the seven-family average without losing a task?"
theory: "E-0042: on Camera the student fails because of the picture, not the state; clean pictures restore 30 -> 87%. Training on pairs repairs what it was shown and shifts what it was not shown: one unseen task lost. Robot and Object changes alter the state, so paired pictures cannot repair them"
method: "none"
baseline: "t2_l10_dagger3bcall, 66/105 on the board (docs/PI_RESULTS.md); 81/140 perturbed and 36/40 clean on development units (experiments/E-0057/results/probes/p2.md). The existing method, plain augmentation, has run only for cameras and seven tasks: S1 runs it in full"
measures: "episode success averaged over seven families, 520 actions, clean success beside it; ask: is a higher seven-family average what you want, even when single families fall by a few points?"
prediction: "Camera keeps about +25 points, Background and Light at least stop losing, task 8 returns to the incumbent's level; a gain in Camera alone is worth only +3.6 points on the average. Rival: the 12M head trades one family for another and the average stays level"
steps:
- {id: S1, kind: "first_test", does: "render pairs (clean and changed picture of the same logged state) for Camera, Background, Light and Sensor on states of all ten tasks, disjoint from all evaluation variants; train the head in use on them, and a second copy with equal updates on clean pictures of the same states; score both and the head in use on the 180 development units of E-0057 p2", advances: "test", branches: ["average at least 6 points above both the head in use and the clean-trained copy, no task more than 15 points below -> S2", "only Camera gains or the average stays level -> replan", "a task still collapses with its states in the training -> replan"], cost: "8 GPU-h / 2 calls"}
- {id: S2, kind: "prereg", does: "register the new head against the head in use on E-0057's sealed units, with the sample size taken from S1's spread between tasks and a rule that S1's effect can pass", advances: "test", branches: ["precision shown before the lock and review passed -> replan for the run and the board", "precision out of reach on ten tasks -> replan"], cost: "0 GPU-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "E-0057 as registered now is not run: its precision conditions fail and a Camera-only gain cannot pass its rule"
failed_before: ["recovery data from the teacher gave no gain, E-0032", "the agreement term added nothing to plain pairs, E-0042 p4", "low-rank correction of features, E-0042 p3"]
against: ["task 3 was also missing from the training and gained, so the missing states may not be why task 8 fell, E-0057 p2", "more augmentation may cost clean success: 36 -> 34 of 40 already, E-0057 p2"]
alternative: "Robot init is the lowest family (6 of 20) and no picture pair can repair it: teacher relabelling from shifted starts, whose value on these tasks is unmeasured"
answer: "none"
```
