# Plan 1219-1914-D1
Goal: D1
Agreed: user: "이제 최종결과를 보여야하는데 왤케 계속 결정을 못하는 거임 대체" (pi plan)

```plan
goal: "D1"
question: "On new perturbed LIBERO-Plus Spatial scenes on the Pi, does our policy complete more tasks per minute of robot time than the further-trained TurboVLA, without completing fewer of them?"
theory: "throughput is successes over charged time; with equal skill the ratio follows the time per success (5.4 against 16.7 s) and is pulled towards 1 by failures charged 60 s each"
method: "none"
baseline: "TurboVLA further trained on pi0.5's perturbed rollouts, original checkpoint, on the Pi: 166 of 210, 1.80 completions per minute; ours 187, 4.70"
measures: "completions per minute (failure = 60 s) decides; success within 280 actions beside it, must not be shown lower; the whole curve of success against time printed. ask: may the first goal be decided by completed tasks per minute, as in the moving-plate goal, instead of success within 14 s"
prediction: "ratio 2.4 [1.7, 3.2]; success +6 points [-4, +15]. Rival: ratio 1.0 to 1.3"
steps:
- {id: S1, kind: "prereg", does: "amend the registration: throughput ratio with both cluster intervals, 70 pairs (one per family and base task), success rule, curve, clock governor as found, v2 chain, scope of 'new scenes', broken-block rule; its chance from archived pairs; review", advances: "design", branches: ["review passes and the user agreed to the score -> S2", "a validity objection stands -> replan"], cost: "3 calls, CPU"}
- {id: S2, kind: "first_test", does: "70 development cells in simulation at measured delays", advances: "test", branches: ["throughput ratio above 1 and success not more than 5 points lower -> S3", "otherwise -> replan"], cost: "10 GPU-h / 2 calls"}
- {id: S3, kind: "first_test", does: "70 sealed pairs on the Pi in five blocks, audited", advances: "test", branches: ["both lower bounds of the ratio above 1 -> stop", "not shown or invalid -> replan"], cost: "9 board-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "none"
failed_before: ["a 14-second limit: the result hangs on the limit (E-0059 p8)", "280 actions with 70 pairs: 40% chance at +10 (E-0059 p6)"]
against: ["the 60 s charge is a choice too: charging each policy its own end gives 4.1 times instead of 2.6", "the win is speed, not better choices: it must be said", "70 pairs leave the success difference open"]
alternative: "210 pairs for 23 hours: settles the success difference with 76% at +10"
answer: "none"
```
