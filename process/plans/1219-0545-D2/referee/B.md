```plan
goal: "D2"
question: "In which continuing motion does our short decision time give a clear board lead over TurboVLA, and where does pi0.5 stand there?"
theory: "expected miss at release grows with target speed times decision delay. Faster plates and less predictable reversals should cost TurboVLA more than us; pi0.5 at 0.15 s should lose little, so no lead over it is expected from speed alone"
method: "none"
baseline: "released TurboVLA at its Pi time and official openpi pi0.5 at its GPU time, both being qualified in E-0058 p2"
measures: "completions per minute and success at 60 s; bowl at rest, plate in motion to the end, 3 s stay (G-13); G-15 allows choosing the motion where we do well"
prediction: "the lead over TurboVLA grows from 10 to 20 cm/s by 10 points or more; rival: all arms fall alike because the placing itself gets too hard"
steps:
- {id: S1, kind: "probe", does: "E-0058 p2, running: both references and the shared clock", advances: "test", branches: ["both qualify and the shared chain works -> S2", "otherwise -> replan"], cost: "5 GPU-h / running"}
- {id: S2, kind: "probe", does: "development units only, all three arms at measured delays: plate at 10 and 20 cm/s on the Spatial tasks, and, if its scripted checks pass, a basket that never stops on LIBERO-Object; choose one setting by a rule fixed before the run: largest lead over TurboVLA among settings where pi0.5 still solves 70%", advances: "test", branches: ["a setting gives a lead of 15 points or more or twice the completions per minute -> S3", "none does -> replan"], cost: "6 GPU-h / 2 calls"}
- {id: S3, kind: "prereg", does: "register that one setting on fresh units, all arms, with every setting tried listed", advances: "design", branches: ["review passes -> S4", "a validity objection stands -> replan"], cost: "0 GPU-h / 2 calls"}
- {id: S4, kind: "first_test", does: "simulation on the fresh units, then one live board comparison, reported whatever the ranking", advances: "test", branches: ["complete and audited -> stop", "incomplete -> replan"], cost: "6 GPU-h / 10 board-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "E-0058 p2"
failed_before: ["the ranking against TurboVLA stayed open at 10 cm/s, E-0043", "TurboVLA's pause did not explain first grasps, E-0039"]
against: ["pi0.5 led us by 12.7 points on the moving plate", "our head was not trained on fast plates", "choosing the best of several settings flatters it: only the fresh units count"]
alternative: "keep 10 cm/s on the five tasks (plan 1219-0541-D2): validated, but the lead there may be too small to show"
answer: "Yes: choose the motion by where short decisions pay, fix it, then confirm on fresh units"
```
