```plan
goal: "D2"
question: "Does our Object policy keep its lead over TurboVLA, and how near is it to pi0.5, when the basket keeps moving until the success check?"
theory: "a fast decision pays where the target moves during the approach and one good release ends the task. A basket holds what falls in, so the moving-plate failures after release (bowl slides, hand returns) should matter less; about 12 of the 30 points on Object were skill, the rest TurboVLA's 1.2 s pause (docs/PI_RESULTS.md)"
method: "none"
baseline: "released TurboVLA at its measured Pi time, 53.0% on the board at 10 cm/s on Object; pi0.5 at its GPU delay; both being checked in E-0058 p1"
measures: "success and completions per minute at 60 s on LIBERO-Object with a basket that never stops; success = the object rests in the moving basket through a reversal with the hand away; ask: the object waits at rest, the basket keeps moving, and the task counts when the object stays in it: does that fit?"
prediction: "ours above TurboVLA by 10 points or more and at least 1.5 times its completions per minute; rival: the gain came from objects that stopped after contact, and the lead shrinks to the 12 points of skill or less"
steps:
- {id: S1, kind: "probe", does: "finish E-0058 p1: are released TurboVLA and pi0.5 faithful and repeatable in our setting", advances: "test", branches: ["both qualify -> S2", "one does not -> replan"], cost: "5 GPU-h / running"}
- {id: S2, kind: "probe", does: "build the moving-basket version of LIBERO-Object from E-0041's plate code: which of the ten tasks have a movable receptacle, a scripted placement that passes and a scripted miss that fails, motion that goes on until the check; then 60 development units with our Object head, TurboVLA and pi0.5 at their measured delays", advances: "test", branches: ["scripted checks pass and ours is at least 8 points above TurboVLA -> replan for the registered comparison and the board", "ours level or below -> replan", "fewer than six tasks can carry the motion -> replan"], cost: "6 GPU-h / 2 calls"}
caps: {scouts: 0, derivations: 0}
running: "E-0058 p1 goes on; the training on moving plates (plan 1219-0343-D2 S2) waits"
failed_before: ["moving plate on Spatial: level with TurboVLA, 12.7 points behind pi0.5, E-0043", "a belt that drives a grasped bowl, E-0038"]
against: ["our 83 to 53 lead was measured with objects that stop after contact", "pi0.5 at its real round trip ties with ours on Object and leads on Spatial (docs/PI_RESULTS.md, section 5)"]
alternative: "keep the Spatial plate and train on it: it repairs a weak spot, which is not what the user asks for now"
answer: "Yes: Object is the suite where our speed has paid on the board. It must keep moving, the scope must be stated, and the moving-plate result stays in the report"
```
