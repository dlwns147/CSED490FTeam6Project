```plan
goal: "D1"
question: "Can more pi0.5 data raise the overall success of our Object head, shown precisely in simulation and repeated on the board?"
theory: "Object is our other strong suite and fails on about 19% of cells against 11% on Spatial. Three runs per cell brought the visible gain from 7.8 to 4.7 points in E-0059's model; only simulation can afford them. Paraphrased instructions gave Spatial +7.1 points overall on the board and were never given to the Object head"
method: "none"
baseline: "the Object head in use: 81.0% board, 79.0% simulation on 105 cells; a copy trained for equal updates on more pi0.5 demonstrations competes as a candidate; pi0.5 88.6%, released TurboVLA 60.0% in simulation"
measures: "overall success, seven LIBERO-Plus families equal (G-12). Simulation at board-measured delay decides with three runs per cell; the board repeats head in use and winner once per cell and must show a gain of the same sign inside the simulation interval; ask: is a gain that is clear in simulation and has the same direction on the board enough, when the board alone cannot prove it within 12 hours?"
prediction: "+4 to +6 points, mostly Language and Layout; rival: 0 +/- 2, failures only move between families"
steps:
- {id: S1, kind: "probe", does: "records only, for Object: training and evaluation identities, text coverage, reset mapping per family (with a reset check, no policy), fresh panel, failures by family and stage, gain visible with one to three simulation runs, chance that the board repeats the sign, collection cut to 420 episodes", advances: "design", branches: ["a clean panel, at least 5 points visible in simulation 8 times in 10, at most 12 GPU-h and 12 board-h -> S2", "otherwise -> replan"], cost: "0 GPU-h / 1 call"}
- {id: S2, kind: "prereg", does: "register both candidates, simulation decision, board agreement rule, audit", advances: "design", branches: ["review passes -> S3", "a validity objection stands -> replan"], cost: "0 GPU-h / 2 calls"}
- {id: S3, kind: "first_test", does: "collect, train, simulate three runs per cell", advances: "test", branches: ["a candidate's overall lower bound against the head in use is above 0 -> S4", "otherwise -> replan"], cost: "12 GPU-h / 3 calls"}
- {id: S4, kind: "first_test", does: "board run of winner and head in use", advances: "test", branches: ["agreement rule met -> stop", "not met -> replan"], cost: "12 board-h / 2 calls"}
caps: {scouts: 0, derivations: 0}
running: "nothing on D1"
failed_before: ["LIBERO-10 precision, E-0057 p2", "Spatial precision, cost and Language coverage, E-0059 p1"]
against: ["the Object figures rest on 105 cells", "the layout fix did not carry over to distractor layouts (docs/PI_RESULTS.md)", "Object may share Spatial's missing training records"]
alternative: "Spatial with three simulation runs: 4.7 points visible, 8.1 recoverable, but no unseen Language variant and less room"
answer: "Overall success stays the criterion. Where we are already at 89% there is little left to show"
```
