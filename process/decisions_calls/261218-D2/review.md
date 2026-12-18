# Decision review 261218-D2

## 1. Own choice (written before opening decision.md)

Take the D2 acceptance test to the board, in this order:
1. Finish the E-0040 sanity run. It decides whether the board chain is the same experiment as the sim: median decision
   54-63 ms means 2 control steps per decision on the board, against 1 step in 93% of sim decisions.
2. Repair the task so that the target keeps moving until the success check (G-10). facts.md says the present belt does not
   do this (a touched bowl moves about 1 cm/s), and CHARTER 1.2 makes continuous motion a condition for D2 claims. This
   is a validity repair, checked in simulation with all three policies at their timing.
3. Freeze the prediction for each arm, then run ours, TurboVLA and pi0.5 (at its measured timing) on the one board chain:
   throughput and success at 60 s, task-cluster intervals, speed 0 and moving.

Why: D2 is the only goal whose acceptance test has a working route now, and it has no board number at all. The sim already
gives a prediction to test: throughput ratio ours / TurboVLA 3.17 [2.69, 3.74] at speed 0 and 2.71 [0.98, 7.68] moving
(E-0038). Success at 60 s is close (89 / 80 / 91), and the motion effect is carried by one task, so the defensible
expected claim is throughput, not better handling of motion.
On the free GPU lane: a D1 or D3 first test, not another variant of moving first grasps.

## 2. After reading the options

**Revision of my own choice.** I had put the G-10 repair before the board comparison. decision.md adds that two belt or
launch gates already failed and that the build is about a day at high risk. I now put the board comparison first, with a
narrower claim, and the repair after a cause analysis. The rest stands.

### O1, board head-to-head: first, with three corrections
- **It cannot by itself decide "whether D2 is met".** CHARTER 1.2 (G-10) says motion must continue until the success
  check; facts.md says the present belt fails this. The valid claim is "target still, or moving until first touch". That
  is still a board head-to-head at deployment timing, which the charter's main goal asks for, and the first board number.
- **The moving result will probably not be decisive.** In simulation, with 97 units over 5 tasks, the moving throughput
  ratio was 2.71 [0.98, 7.68], which includes 1. The same 5 tasks on the board cannot be expected to do better, since the
  width comes from differences between tasks. The clear result, 3.17 [2.69, 3.74], is at speed 0, which is not a dynamic
  task. The prereg must say now what an unclear moving ratio means, and must not let speed 0 stand in for it.
- **The prediction must use board timing.** The board takes 2 control steps per decision, the simulation mostly 1.
  Re-run our arm in simulation at 2 steps before freezing predictions; otherwise a board-sim gap has two explanations.
- Credit: E-0033 (no audit) found that, without a deadline, a 1.2 s stop-and-think copy of our head matches or beats the
  50 ms one, and E-0039 found that 60 s success hardly differs between timings. A lead over TurboVLA is therefore a
  result for the whole system, not evidence that on-board speed caused it. E-0034 (no audit) had ratios of 1.23 and 0.83
  on other task families, so the lead also depends on the family.
- Label pi0.5 as emulated timing (it does not run on the Pi), and say whether TurboVLA really runs on the Pi or has its
  1.2 s injected.
- Cost check: 97 units x 3 arms x 2 speeds x 60 s is 9.7 h if every episode runs to the cap. "About 3 hours" needs early
  stops or fewer units; state which. The charter cap is 12 board-hours.
- Portfolio: five of the last six first tests are dynamic, and the packet shows only E-0040 as registered. O1 is
  defensible as the acceptance run of a user goal (G-7, G-0), not as a new idea, and only if it does not take the D1
  start. The PI should quote that basis in the record.

### O4, D1: start its design now, in parallel; do not leave D2 for it
- The Portfolio rule sends the next discretionary start away from dynamic tasks. No D1 test is qualified yet (O4 "needs a
  gated design"), so the rule's fallback applies: scope the next batch to D1. Design work does not compete with O1 for
  the board.
- **The stated target is not established for the current head.** The evidence that pi0.5 beats us comes from older heads:
  E-0027 uses the predecessor (5 of 8 Robot-init failures), E-0021 an "earlier head" (5/100 against 22/100).
- **Little room on the present panel.** The incumbent has 187/210 on the board, 89.0%. The charter gives pi0.5 89.5% on
  the 210 Plus Spatial cells in simulation, about one cell more. If these are the same cells, imitating the teacher
  better cannot raise the total much unless the two fail on different cells.
- Crossed names have a low ceiling under distillation: the teacher itself reaches only 22/100. Robot-init is the better
  lead. First compare the incumbent's 23 board failures with pi0.5 cell by cell, then choose.

### O3, continuous motion: needed for a full D2 claim, but not as written
- It is a validity repair of a user direction, so the Portfolio rule does not block it. But two attempts failed, and the
  project rule then asks for a cause analysis before a third build.
- It may not need a belt that drives a grasped bowl. See `missing`.

### O2, tracking: last
- It is a new discretionary start on the topic that already holds five of the last six, and follows E-0039 and head N on
  the same object, moving first grasps.
- Its payoff is bounded by our own numbers: the post hoc model gives 73 to 77% first grasps for full tracking of the last
  observation, while 60 s success, part of the acceptance measure, hardly moved across timings. Training on dynamic
  states gave +1.1 pp [-7.1, +9.2]. The lag-versus-partial-response test is well posed, but no answer to it changes
  whether D2 is met soon.

### Recommended sequence
1. Board: finish E-0040, then O1 with the narrower claim and predictions frozen at 2-step timing.
2. Meanwhile: the D1 failure comparison and a gated D1 design, which takes the next discretionary start.
3. Then the G-10 repair, starting from the cause analysis. D2 stays "not met" until that comparison exists.

## 3. Not verified
I read only the packet. I could not check the E-00xx reports, why the two belt gates failed, whether O1 has a prereg, the
basis of the 3-hour estimate, the incumbent's failures by family, or whether the 187/210 and 89.5% panels are the same
cells. E-0033 and E-0034 are unaudited; the E-0039 tracking model is post hoc. No paper was opened; frontier.md was
used only as background. PROMPT.md says to write no files; this file was written on the caller's explicit instruction.

```decision_review
own: {choice: "Finish E-0040, then run the three-arm board head-to-head (O1) claimed only for targets still or moving until first touch; design the D1 test in parallel as the next discretionary start; G-10 repair afterwards. Before reading the options I had put the G-10 repair ahead of the board run.", why: "D2 has no board comparison and this is the only ready route to one; a few board-hours (up to 9.7 h if all 97 units run to the cap); D2 stays not met until motion continues to the success check"}
ranking: [O1, O4, O3, O2]
reasons: {O1: "first board head-to-head at deployment timing; clear sim lead only at speed 0 (3.17 [2.69, 3.74]), moving 2.71 [0.98, 7.68] may stay unclear; cannot alone meet D2 under G-10", O4: "D1 is due the next discretionary start, but no design is qualified, its evidence is from older heads, and the incumbent (187/210) is about one cell below pi0.5 (89.5%, sim); start the design now, do not drop O1 for it", O3: "required for a full D2 claim and allowed as a validity repair; after two failed gates it needs a cause analysis first; about 1 day, high risk", O2: "explains moving first grasps but cannot settle D2; modelled gain 73 to 77%, dynamic training gave +1.1 pp [-7.1, +9.2]; about 2 GPU-h plus undesigned training"}
violations: [{option: O2, rule: "Portfolio", line: "before a fourth discretionary start on one topic within the last six first tests, the next start goes to a qualified first test of the longest-waiting goal"}, {option: O1, rule: "user scope", line: "motion must continue until the success check (CHARTER 1.2, G-10) - broken only if O1 is reported as meeting D2; avoided by the narrower claim"}]
missing: ["Continuous-motion family with a receptacle that keeps moving through release until the success check, scored relative to the receptacle, so no belt has to drive a grasped bowl (CHARTER 1.2: the E-0033 receptacle stops on release; E-0036: about 1/3 of releases within 8 cm). Check first that it is not one of the two failed attempts", "Simulation of our arm at the board's 2 steps per decision before freezing O1's predictions (E-0040)", "Cell-by-cell comparison of the incumbent's 23 board failures with pi0.5 before choosing O4's target (facts.md D1; CHARTER 3; E-0027)"]
```
