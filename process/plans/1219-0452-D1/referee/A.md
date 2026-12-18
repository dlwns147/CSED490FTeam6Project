```plan
goal: "D1"
question: "Can the recipes that already worked on our strong suites, paraphrased instructions and shifted layouts, lift the LIBERO-Plus Object head on the board?"
theory: "most of the Object gap to pi0.5 is the layout family (docs/PI_RESULTS.md, Q-Pi34). Our head goes to the object's old position in 64% of first grasps; one round of layout-shifted teacher data cut that to 23% and raised success at an 8 cm shift by 30 points in simulation. Paraphrased instructions lifted Spatial from 172 to 187 of 210 on the board (E-0029). Neither has been combined with the all-family Object head"
method: "none"
baseline: "the Object head in use, 81.0% on the board and 79.0% in simulation on 105 LIBERO-Plus Object cells; pi0.5 88.6% and released TurboVLA 60.0% in simulation on the same cells (docs/PI_RESULTS.md)"
measures: "success over the seven LIBERO-Plus families of Object, clean success beside it, weaker suites named in the report; confirmed: G-11, the user asked for tasks we can do well"
prediction: "gain in Objects Layout and Language, level elsewhere: about +4 to +6 points on the average. Rival: shifted layouts trade against nominal success, as the jump data did (-4 points)"
steps:
- {id: S1, kind: "probe", does: "from stored results only: the Object head's failures on its 105 cells by family and stage, the cells pi0.5 solves and it does not, which training data exist for layouts and paraphrases, and the largest average gain each recipe could give; spread between tasks and the panel size that a 5-point gain needs with tasks resampled once", advances: "theory", branches: ["layouts plus language can give 5 points or more and a feasible panel sees it -> S2", "they cannot, or no panel sees it -> replan"], cost: "0 GPU-h / 1 call"}
- {id: S2, kind: "first_test", does: "train the Object head in use on layout-shifted and paraphrased pi0.5 rollouts, and a copy with equal updates on its old data; score both, the head in use and released TurboVLA on development cells at the board's delay", advances: "test", branches: ["at least 5 points above both the head in use and the copy, clean success within 3 points -> replan for the registered screen and the board run", "otherwise -> replan"], cost: "10 GPU-h / 2 calls"}
caps: {scouts: 0, derivations: 0}
running: "E-0057 is not run: its precision cannot be established (process/derivations/1219-L10-precision)"
failed_before: ["paired camera views on LIBERO-10: average level on development units, E-0057 p2", "recovery data on LIBERO-10: no gain, E-0032"]
against: ["choosing a suite because we are strong there leaves less to gain: pi0.5 is only 7.6 points above, docs/PI_RESULTS.md", "Object failures come from distractors as well as shifts, and the shifted-layout data had none"]
alternative: "Spatial: already at pi0.5's level, so no visible gain is left; LIBERO-10: more room, but the user wants tasks we do well and the screen cannot be made precise"
answer: "Yes. The records show Spatial and Object as our strong suites, both harder than clean LIBERO. Two conditions: the suite is named before the new runs, and the weaker results stay in the report"
```
