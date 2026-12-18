```plan
goal: "D2"
question: "Does our head lose on the moving plate because its training never showed it a placed bowl on a plate that keeps moving?"
theory: "the head was distilled from episodes that end at success on a plate at rest; on a moving plate the state after release lies outside that data and the head starts a new grasp. Rival: the 12M head on these features cannot hold a moving placement whatever it is shown"
method: "none"
baseline: "pi0.5 132/150 and 3.55 per minute on the registered units, E-0043 (experiments/E-0043/results/full/stage.md). The strongest plain remedy, imitating pi0.5 on moving plates, has not been run: S1 runs it"
measures: "success and completions per minute at 60 s on a plate that never stops; ask: the bowl is at rest until the grasp, only the plate moves, and a touch restarts the 3 s: is that the task you mean?"
prediction: "if missing data is the cause, training on moving plates beats the same training on plates at rest by 8 points or more and timeouts after release fall; if capacity is the cause, both stay level"
steps:
- {id: S1, kind: "first_test", does: "collect pi0.5 rollouts on moving plates with new plate seeds and inits, recorded for 5 s past success; fine-tune the head in use on them, and a second copy with equal updates on the same number of plate-at-rest rollouts, also recorded past success; score both, the head in use and pi0.5 on about 60 fresh development units with the goal's own score; report release commands per episode and timeouts after release", advances: "test", branches: ["moving-trained head at least 8 points above the rest-trained one and its rate above the head in use -> S2", "the two trained heads level but both above the head in use: the time after success was missing, not the motion -> S2", "neither trained head above the head in use -> replan"], cost: "12 GPU-h / 2 calls"}
- {id: S2, kind: "prereg", does: "register the better head against released TurboVLA and pi0.5 on a fresh moving panel, after TurboVLA's clean score has been reconciled with the paper", advances: "test", branches: ["registered and passed by its review -> replan", "references cannot be qualified -> replan"], cost: "0 GPU-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "none"
failed_before: ["stale aim at release: no sign in the slope, E-0043 p6", "the pause costs moving grasps: refuted, E-0039", "a belt that drives a grasped bowl: E-0038"]
against: ["pi0.5 trained on plates at rest too and still does better on moving ones, so the data may not be what is missing, E-0043", "earlier extra training on recovery data gave no gain on another benchmark, E-0032"]
alternative: "separate finger flicker from true returns of the hand in the logs, then design a rule that keeps the hand away: a fifth analysis of one panel, and it cannot show what the rule would cause"
answer: "none"
```
