# E-0038 review 2 (Claude Opus subagent; design review, read-only)

Read: prereg.md (later lines override), review_1.md, report.md, E-0034 prereg/report, scripts/score.py, results/*, and the existing
per-step traces of the sanity and smoke runs (/SSD/dl_imp_vla/work/E-0038/out). No run was started. The code was being edited, so it is
cited only for behaviour already visible in finished traces. Numbers marked (calc) are my arithmetic or small synthetic draws, not data.

**Verdict: do not lock yet. 5 blocking issues; 1 and 2 can each reverse the conclusion on their own.**

## Blocking issues

### 1. I = R_move / R_static is biased against OURS by construction: an equal success loss is scored as RIVAL
- What is wrong: a failure costs 60 s in both arms, but a static success costs OURS about 6.8 s and TV about 20.2 s (smoke, S0). Near
  the static ceiling, one lost success therefore cuts OURS's throughput by a much larger factor than TV's. I measures how fast each arm
  was when static, not how much motion hurt it. (Review 1 proposed this ratio of ratios; that proposal was wrong near the ceiling.)
- Flip: GO or INCONCLUSIVE becomes RIVAL ("motion hurts OURS at least as much as TV"), which triggers the kill text.
- Bound (calc; 100 units, both arms 100% static, success times unchanged by motion, +0.5 smoothing):

  | moving success OURS / TV | R_static | R_move | I | change in OURS - TV success, moving minus static |
  |---|---|---|---|---|
  | 50 / 50 | 2.97 | 1.20 | **0.40** | 0 pp |
  | 50 / 30 | 2.97 | 2.38 | **0.80** | +20 pp |
  | 50 / 25 | 2.97 | 2.97 | 1.00 | +25 pp |
  | 70 / 40 | 2.97 | 3.37 | 1.13 | +30 pp |
  | 0 / 0 | 2.97 | 1.00 | **0.34** | 0 pp |

  With identical losses (50 / 50) the registered interval gives I upper < 1 in about 91% (M1) and 93% (M2) of synthetic draws. At 50 / 30,
  where TV loses 20 pp more, it still gives about 21% / 26% RIVAL and 1-2% GO. At 70 / 40, GO is reached in only 17-20%.
- Zero successes: +0.5 removes the infinities but not the bias. If both arms score 0 moving, I = 1 / R_static with almost no spread,
  so a family that nobody can do counts as firm evidence for RIVAL.
- TV static floor: parity gave TV 0/5 on task 5, which is in the M1 panel. Where TV already fails at speed 0 it cannot lose anything, so
  such a task can only count against OURS (a 50 pp OURS loss there moves the 9-task mean by 5.6 pp).
- Fix (analyzer only, no new runs):
  - Make the mechanism contrast the success@60 s difference-in-differences already listed as secondary in revision (3):
    D = (OURS - TV, moving) - (OURS - TV, static), in pp, equal weight per task. Equal loss gives D = 0.
  - Compute D on tasks where both arms reach >= 50% at speed 0 (decided from S0 only); fewer than 4 such tasks = family undecided.
    R_move and the moving success difference keep all tasks.
  - Floor guard: if both arms have <= 10% moving success, the family is undecided.
  - Keep I and R_static as reported numbers without a decision. Also report time retention, (60 - mean episode s) moving / static per
    arm, which keeps the time cost and is also neutral to an equal success loss.
  - Claim wording: D measures motion under a 60 s limit, including the extra retries a faster arm gets; it is not a per-decision
    staleness effect.

### 2. Losses on both families can come from simulator artefacts, and the new gate does not see them
- What is wrong, from the existing traces:
  - **The bowl sticks to one open finger.** TV's M2 smoke episode init 45 is scored as a failure. From about step 180 the bowl touches
    only the right finger and never both. With the gripper commanded open it still rises 9 cm with the hand, and it moves outward
    with the opening finger. This repeats until the cap (401 such steps). The LIBERO goal was true for 192 steps, always with gripper
    contact, so it never counted. It starts while the belt pushes the bowl against the finger.
  - The same signature appears in OURS M1 smoke init 46 (625 steps; the only OURS smoke failure) and OURS M2 sanity task 8, episode 1
    (768 steps). I searched for: open command, gripper contact, no table or plate contact, >= 3 cm up. Long cases (> 100 steps): 3 of
    63 moving episodes, 0 of 55 speed-0 episodes. The speed-0 episodes nearly all ended early in success, so they had little exposure.
    Finger-bowl interpenetration is the likely cause; I did not verify it.
  - **Launches after gripper contact.** Report: 3 of the 7 failed M2 sanity episodes launched only after the gripper had touched the
    bowl. Clearance ranges cannot prevent these; revision (1) gates only launches before contact and only for OURS.
  - **Ranges become wrong after a drop.** The belt offset is counted from the start pose. A bowl dropped elsewhere rides the old offset
    range around a new place, where nothing was checked. The arm with more drops gets more collisions.
- Flip: a GO on M2 could mean "the paused hand gets the bowl driven into its finger", not "stale observations cost TV"; on M1, or through
  repeated drops, the same class of artefact can produce a false RIVAL.
- Bound: TV is paused 24 of every 36 steps. At 5 mm of position-written travel per step, one pause can drive the bowl up to 12 cm into a
  finger that does not yield. If contact artefacts fail 15% of OURS episodes (3/20 in sanity) and 35% of TV's (assumed; unmeasured),
  that alone is +20 pp in D. In the smoke, 1 of TV's 2 M2 failures has the signature.
- Fix:
  - While the bowl touches any gripper geom, do not write its position; set only the belt velocity, so the contact solver limits the push.
  - After every belt write, test contacts. If the bowl touches anything except the table or the gripper, undo the write and reverse. This
    also covers bowls dropped at a new place.
  - Stuck rule, same for all arms, families and S0: open command for >= 10 steps while the bowl hangs from the gripper with no support
    -> switch off bowl-gripper collision until the bowl has dropped clear. Log the count per arm.
  - Gate on 20 moving episodes **each of OURS and TV**, per family, outside the panel: launches (> 1 m/s) and unresolved stuck episodes
    <= 1 of 20 in each arm. Otherwise the family is not run as a decision family.
  - The decision must be the same with all pairs and without pairs where either arm had a launch or stuck event, before or after
    contact; if not, INCONCLUSIVE.

### 3. The rule is undefined when M2 drops out, and the predictions block does not encode it
- What is wrong:
  - RIVAL needs "both families". If (d2) fails, M2 is not a decision family and RIVAL has no definition; the analyzer read here
    returns INCOMPLETE. The launch gate in revision (1) has no stated consequence at all.
  - GO on one family with RIVAL on the other is not addressed. Actions uses "FUTILE", which the rule never defines.
  - The predictions use one metric, `motion_interaction_I`, with no family. `score.py` computes a difference of per-unit means
    (OURS - TV) and compares the point value with the threshold. I is a ratio of ratios with no per-unit value, and the interval,
    R_move and success conditions are missing.
- Flip: an M1-only result with I upper < 1 is kill under one reading and INCONCLUSIVE under another. `score.py` would return hold for lack
  of data; if OURS and TV rows were supplied, it would test a difference of > 1.0.
- Bound: the M2 gate is a live risk (the first (d) failed 14 of 21 holds; 7 of 20 M2 sanity episodes failed). A point value just above
  the threshold with an interval such as [-10, +14] pp would be promoted by a point rule and not by the registered one.
- Fix: write one rule over the set F of families that passed their gates, fixed before the full run:
  - GO: at least one family in F has D lower > 0, R_move lower > 1.25 and moving success difference lower > -10 pp. Checked first;
    a family in F that meets RIVAL is named in the claim, which is limited to the GO family.
  - RIVAL: F is not empty and every family in F has D upper < +10 pp (or another margin fixed now). With M1 only, the conclusion is
    limited to M1.
  - Otherwise INCONCLUSIVE; F empty = not run. Replace FUTILE by RIVAL in Actions.
  - Analyzer writes `rule_go` and `rule_rival` (0 or 1, group `rule`, one unit) to per_unit.jsonl. Predictions: win = `rule_go` above 0.5;
    kill = `rule_rival` above 0.5. The scorer then repeats the registered decision.

### 4. The percentile task bootstrap is too narrow with 9 clusters, and more so with 5
- What is wrong: resampling 5 tasks gives only 126 distinct samples, and percentile intervals omit the small-sample correction.
- Flip: a chance result on M2 becomes GO, because one family is enough.
- Bound (calc, normal task effects, no true effect): the nominal 95% interval covers about 84% with 5 clusters and 90% with 9. The lower
  bound is above 0 in 8.2% and 5.5% of cases instead of 2.5%, so D passes on at least one family in about 13% instead of 5% (the other
  GO conditions reduce this somewhat).
- Fix: decide with a t interval on the per-task values (df = tasks - 1: 2.78 for 5, 2.31 for 9). For D and the moving success difference use
  per-task differences; for log R_move use leave-one-task-out jackknife values. Report the bootstrap beside it. No more units are needed:
  with binomial noise only, a +30 pp D has a half-width of roughly 16-19 pp. Large differences between tasks will widen it, which is the
  correct result.

### 5. The replacement of sanity (d) is right in purpose but loosened in form
- Legitimate part: the first (d) mixed two things, the belt pulling a held bowl (artefact) and a poor first closure on a moving bowl (part
  of the task). In report.md the belt velocity left at the stop was <= 0.8 cm/s, and holds starting from the normal rim position mostly
  stayed near 1 cm. Separating the two is justified, and the prereg says openly that it was done after seeing the result.
- Loosened part: (d1) is true by construction, because the latch turns the belt off during two-finger contact. (d2) counts only grasps
  whose finger opening is already stable for 5 steps, so a bowl that slips, jams or is lost leaves the denominator.
- Flip: M2 passes and can deliver the GO although most first closures fail for a reason nobody has classified.
- Bound: in the old data 14 of 21 holds moved > 1 cm, 6 lost both fingers and 9 of 30 episodes never reached a hold. If 8 holds settle and
  all 8 pass, (d2) reads 100% while 22 of 30 episodes are unseen.
- Fix: keep (d2), and add
  - the denominator: all 30 episodes listed as settled / closure failed / never closed, for OURS **and** TV, moving and speed 0;
  - at least 15 settled holds per arm, otherwise (d2) is not passed;
  - (d3): among closures that failed, at most 10% may show a launch, a stuck bowl (issue 2) or a belt-driven step within the 1.2 s after
    first two-finger contact. Failures without these signs count as task difficulty.
  - Fix these numbers before the rerun; no second redefinition after seeing it.

## Checked, not blocking
- Per-unit belt ranges and dropped units: no bias between arms by themselves. They come from a no-arm dry run and apply equally to every arm
  and to S0. Narrow ranges limit how stale an observation can get and so dilute D; report D by range width (under / over 10 cm).
- Dropping units leaves unequal task sizes (about 18, 20, 19, 20, 20): use per-task rates, not a fixed 20.
- M2 success should also require the lift provenance used for M1; in finished traces M2 "rest" does not depend on it, so a bowl pushed onto
  the plate could count.
- "Lifted" is also set by launches (zmax > 3 cm in episodes the gripper never touched), so failure phases after a launch are unreliable.
- TV parity (88% vs 97%) passes only by 1 pp; state task 5 (0/5) next to any TV number.
- The Estimand line still says "10 task clusters" and the Threshold line "100 paired seeds"; update them at the lock.

## Summary
1. I is biased against OURS (equal loss gives I = 0.40): decide on the success difference-in-differences, with static-floor and double-floor guards.
2. Bowl stuck to an open finger and launches after contact, in TV and OURS, both families: velocity-only belt at gripper contact, contact
   test on every write, stuck rule, gate on both arms, same decision without affected pairs.
3. Rule undefined without M2, and predictions cannot be scored: one rule over the gated families, with 0/1 rule rows for the scorer.
4. Bootstrap too narrow at 5 and 9 clusters: t interval on per-task values.
5. (d2) hides failed closures: full denominator, both arms, minimum settled holds, artefact check on the failures.

## Re-check (text of "Revision after review_2" and the predictions block only)

**Issues 1, 3, 4 resolved. Issue 2 resolved, and declining the rule that frees a stuck bowl is acceptable: (g2) plus the sensitivity rule
covers it. Issue 5 is resolved except for gate (g4), which is the one point that still blocks.**

### Still blocking: (g4) can remove M2 because TV is hurt by motion
- What is wrong: (g4) needs >= 15 settled holds from 20 moving episodes, per arm. My issue 5 asked for >= 15 per arm out of 30; that was
  already risky, and 20 episodes makes it stricter. Whether an arm reaches a settled grasp on a moving bowl is part of what M2 measures,
  so the gate depends on the outcome. Also, the hold test used so far ends the episode after the hold, so the same 20 episodes cannot
  serve (g1)/(g2) over a full episode.
- Flip: a real M2 effect (TV cannot grasp the moving bowl) becomes "M2 failed its gate". With no further repair round, a GO is lost, and
  the decision rests on M1 alone.
- Bound: OURS reached any hold in 21 of 30 old moving episodes (70%); settled holds can only be fewer. At 70%, P(>= 15 of 20) = 42%; at
  60%, 13%. TV made no two-finger contact in either of its 2 moving smoke episodes.
- Fix: run hold tests separately from the (g1)/(g2) episodes, up to 40 moving episodes per arm. (g4) passes if there are >= 15 settled holds
  **pooled over OURS and TV** and >= 90% of them stay within 1 cm. Report settled / failed closure / never closed per arm as a result, not as
  a gate. If one arm has < 5 settled holds, say that its hold physics was not tested separately; (g2), (g3) and (g5) still apply to it.

### Clarify at the lock (one line each, not blocking)
- Stuck definition: add "and the bowl has no table, plate or other support". A TV pause lasts 24 steps, longer than the 20-step limit, so a
  bowl resting on the plate against one open finger during a pause would count as stuck for TV only. The 8 TV smoke episodes show no such
  false case; the one that fires is a real stuck bowl, with an unsupported run of 42 steps.
- Tasks used for the success margin and R_move: say all panel tasks, df = tasks - 1. The text gives df = eligible tasks - 1 for the margin;
  dropping a task where OURS fails at speed 0 would hide that loss (0% vs 90% on 1 of 9 tasks is -10 pp).
- Sensitivity rule: remove a flagged unit from all four cells (both arms, moving and static), so D stays paired.
- Predictions: with `vs: TV`, the scorer takes OURS minus TV, and a missing TV row gives hold. The analyzer must write value 0 for TV on both
  metrics (or drop `vs`).
- If only one family passes the gates, the verdict text must name it; RIVAL on M1 alone says nothing about M2.
