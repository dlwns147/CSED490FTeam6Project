ok_to_lock: true
sha256 (experiments/E-0042/prereg.md): 0f820423a417c2edd494298aff477d02f4ede9fe94fdc5c3603dd8c8b7b2cb77

Code against document: no mismatch found that could change the verdict.
- Phase rule: an independent rewrite from the document gives the same NEAR / FAR on all 41,075 steps of the 112 smoke5 episodes, with item 2 and its four small readings as listed in report.md. Destination regions match its task table.
- Pictures and draws: both frames use the current phase's view (run_cell.py:54); one text, the perturbed cell's, for all arms (run_cell.py:26); noise and corruption seeds do not depend on the arm; every phase change has a decision in all arms. First NEAR-entry pictures are equal across arms that share the far view, 56 of 56.
- Job list: 45 cells x initial states 0, 1 x 4 arms = 360 distinct episodes, seeds 5000 and 5001; families match the benchmark's own classification; all 45 cells are in E-0032's panel.
- analyze.py: ran to the end on 360 relabelled smoke logs with invented outcomes; separate code reproduced I, S, I - S and CC - PP, with intervals within 1 point. test_analyze.py passes, including rule order, the 30- and 45-cell verdicts and both rule metrics.
- Image probe and coverage probe: checked by reading only, not run (no GPU allowed).

Note, not blocking: rule_resolved and rule_nogap can both be 1, e.g. PC alone gains one episode in 4 of the 30 cells: verdict IMAGE, CC - PP = 0. scripts/score.py:253 then returns kill while analyze.py names the IMAGE action. The scorer's order is fixed, and the expected gap (about 34 points on these 30 cells, from review_1) makes this very unlikely. If the PI wants it written down: "if both are 1, kill stands and no training action is taken".

```fix_check
issues:
- {issue: 1, status: closed, clause: "a step is NEAR when (a) the gripper is open and the hand is within 8 cm horizontally of a goal object not yet delivered [...] or (b) a goal object is held and the hand is within 8 cm horizontally of that object's destination. All other steps are FAR.", why: "drift during cell 211's long carry is now FAR, so PP and PC fail, CP and CC succeed: STATE, not IMAGE; missed grasps fall in NEAR and all 90 units are analysed"}
- {issue: 2, status: closed, clause: "Coverage probe, required before acting on STATE or BOTH [...] Coverage is supported only if this distance is larger in PC than in CC (95% cell bootstrap lower bound > 0). Otherwise STATE means \"prevent the early picture error\"."}
- {issue: 3, status: closed, clause: "Held the same in all arms: [...] the instruction string of the perturbed cell (as in E-0032)"; sanity (1) "CC equals the clean environment given the same string"}
- {issue: 4, status: closed, clause: "At every decision both input frames are rendered in the view of the current phase (the previous physical state is re-rendered). Sensor corruption draws come from their own generator, seeded by unit and step."}
- {issue: 5, status: closed, clause: "The action follows the 30-cell verdict, for appearance changes. Camera (15 cells, a moved viewpoint) is reported apart, descriptive. If the two verdicts differ, no common action is taken."}
ok_to_lock: true
```
