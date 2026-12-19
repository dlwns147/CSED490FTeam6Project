```plan
goal: "D2"
question: "With the scorer put right, is our policy ahead of both TurboVLAs at Pi timing with the plate moving, in completions per minute and in success?"
theory: "a policy that waits 1.2 s per decision loses time on every decision, so ours leads in completions per minute; on a plate moving 10 cm/s the success rates were equal (113 and 112 of 150, E-0043), so the lead is time, not skill"
method: "none"
baseline: "released TurboVLA (197 of 200 in its own environment, E-0058 p3) and TurboVLA further trained on pi0.5's rollouts, both exact in the moving runner (E-0058 p4); official pi0.5 beside them"
measures: "completions per minute first, success at 60 s second, a stay of 3 s through a reversal (as the user agreed); pi0.5 at its official default, its server start recorded as a source of spread"
prediction: "completions per minute: ours 1.3 times the better TurboVLA [1.0, 1.7]; success: +3 points [-10, +15]. Rival: equal per minute"
steps:
- {id: S1, kind: "probe", does: "break a stay on any contact other than the plate; rescore every recorded moving-plate run whose log allows it, replay the others' finished actions; then same-seed geometry in small slices, per-tick request and arrival log, quiet timing of pi0.5 over five default starts, and the rehearsal of all arms on two used units", advances: "test", branches: ["fixtures pass, starts match, clock and rehearsal agree, and ours still leads in completions per minute on the rescored runs -> S2", "a check stays open, or the rescored lead is gone -> replan"], cost: "4 GPU-h / 0.5 board-h / 2 calls"}
- {id: S2, kind: "prereg", does: "register 40 units in simulation and 40 on the board, tasks 2, 6, 8, 9, intervals by task and unit; pi0.5 over several starts, beside the verdict", advances: "design", branches: ["review passes -> S3", "a validity objection stands -> replan"], cost: "2 calls"}
- {id: S3, kind: "first_test", does: "four arms in simulation at measured delays", advances: "test", branches: ["ours ahead of both TurboVLAs per minute -> S4", "not ahead -> replan"], cost: "8 GPU-h / 2 calls"}
- {id: S4, kind: "first_test", does: "the sealed units on the Pi, three Pi arms in turn, audited", advances: "test", branches: ["lower bound above 0 against both -> stop", "not shown -> replan"], cost: "12 board-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "none"
failed_before: ["bit-equal openpi across starts: 0 of 4", "E-0034 inconclusive"]
against: ["the four tasks were chosen where ours did well", "only four tasks: an interval by task is wide", "the plate lead may come from credited hanging stays"]
alternative: "a repair that makes pi0.5 repeatable: it would pick one member of the default spread and cost a day for an arm that does not decide"
answer: "none"
```
