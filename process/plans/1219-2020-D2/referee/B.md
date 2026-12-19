```plan
goal: "D2"
question: "When objects arrive at a pace and are lost if not handled in time, up to which pace does our policy on the Pi keep up, and up to which pace do the two TurboVLAs?"
theory: "share handled at pace W is the chance that the time to finish is below W; at equal final success the faster policy holds a pace about as many times higher as its time is shorter: 12 against 22 to 30 s on the moving plate, 5.4 against 16.7 s on LIBERO-Plus at rest"
method: "none"
baseline: "released and further-trained TurboVLA at their Pi delay; official pi0.5 on a GPU beside them. Recorded: 112 and 110 of 150 on the moving plate, ours 113, pi0.5 132 (E-0043)"
measures: "share of objects handled before the next one comes, over paces from 5 to 60 s, moving plate and plate at rest; the headline is the shortest interval at which 70% are handled, and the area between the curves. ask: may the test be a line on which a new object comes every few seconds and is lost if not placed in time, measured at many paces"
prediction: "moving plate: ours keeps 70% at about 30 s between objects, both TurboVLAs at no less than 45 s; at rest 10 against 25 s. Rival: equal intervals"
steps:
- {id: S1, kind: "probe", does: "recorded runs only, no policy run: from E-0043 and the 210 board pairs the share handled against pace for every arm, with paired intervals, corrected scorer where the log allows; and the share of first releases that hold, for ours, pi0.5 and TurboVLA without delay", advances: "design", branches: ["ours keeps a faster pace than both TurboVLAs, interval of the area above 0 -> S2", "no lead on the moving plate -> replan on training the policy to follow"], cost: "CPU / 2 calls"}
- {id: S2, kind: "prereg", does: "register a real sequence: after each object the next scene comes at the set pace whether or not the last is done; three paces fixed from S1, new starts, review", advances: "design", branches: ["review passes and the user agreed -> S3", "a validity objection stands -> replan"], cost: "2 calls"}
- {id: S3, kind: "first_test", does: "simulation, 40 starts an arm, four arms at measured delay", advances: "test", branches: ["ours ahead of both TurboVLAs in the share handled at the middle pace by 10 points -> S4", "not ahead -> replan"], cost: "4 GPU-h / 2 calls"}
- {id: S4, kind: "first_test", does: "40 sealed starts on the Pi, audited", advances: "test", branches: ["lower bound above 0 against both -> stop", "not shown or invalid -> replan"], cost: "8 board-h / 2 calls"}
caps: {scouts: 0, derivations: 0}
running: "none; the single pass after the lift is dropped: the plate would be gone after 0.6 s, ours needs 2.9 s"
failed_before: ["swinging plate at 60 s: no effect of speed (E-0058 p7, E-0043)", "labels on moving scenes: +7 points [-2, +16] (E-0035), +1 [-7, +9] (E-0038)"]
against: ["this shows fast work, not reaction to motion, and must be said so", "slowness costs as much time at rest, so the moving plate adds little to the argument", "pi0.5 on a GPU stays ahead of ours"]
alternative: "train the policy to follow motion with a scripted expert on moving scenes, then a single pass: the stronger claim, days of work, two earlier label attempts unclear"
answer: "Yes. Today's policy is fast but does not follow motion better for it. Where the work itself sets the pace, its speed counts"
```
