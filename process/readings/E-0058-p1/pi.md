# PI's own reading of E-0058 p1 (written 2026-12-19 05:40, before Codex's reading)
- TurboVLA does not qualify on the registered line: 176/200 = 88.0% against 89.2%. The shortfall is task 5 alone (2/20); the other nine give 174/180 = 96.7%. The released evaluator fails in the same way, so our runner is not the fault.
- Likely cause, not proven: our MuJoCo (3.8.1 against 2.3.7) lets task 5's bowl settle 3.7 cm off the ramekin. Under 2.3.7 task 5 rises to 12/20, but six other tasks fall and the whole drops to 77%: that copy is not the release environment either, and why the others fall is unknown. So "simulator version" is shown to matter, not shown to be the only cause.
- It is a scene pi0.5 solves here (5/5) and TurboVLA does not. Our head was trained in this simulator; TurboVLA was not. Task 5 therefore favours us for a reason outside the policies. It is one of the five tasks of D2. Every earlier TurboVLA figure with task 5 in it is too low; the panel without it is the fair one (E-0043: 1.142 [0.72, 1.82] against 1.370).
- pi0.5 is a LeRobot checkpoint, not the official one. Both do well on clean Spatial (50/50 and 49/50). Name it correctly; not a blocker.
- Repeats: a fresh compile cache per server start makes pi0.5 exact (8 starts). Good.
- Labels after success: 10 of 12 keep the bowl; the hand comes back. Not needed now.
- The live chain is feasible on paper only: never run end to end.
- Branch: TurboVLA unqualified -> replan. My proposal there: keep D2 on tasks 2, 6, 8, 9 (drop task 5 for the simulator reason, not for its score), or build the release environment first. Four task clusters are few: say so.
