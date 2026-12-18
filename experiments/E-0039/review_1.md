# Review 1 of E-0039 (design; Claude Opus subagent)

Numbers marked [trace] were recomputed for this review from the E-0038 step traces (/SSD/dl_imp_vla/work/E-0038/out/full, 97 units per cell, tasks weighted equally).
**Verdict: 4 blocking issues.** All are fixable with existing flags and analyzer changes, with no extra units.

## 1. The KILL branch is nearly unreachable when the rival is true
- **Wrong:** NOT-TIMING needs the A_TV upper bound below +10 pp. Within-task paired SDs [trace] put the SE of A_TV at about 5.5 pp with 150 units (moving minus speed 0 per unit: SD 0.48 for TV; two such differences). The 97.5% half-width is then 12.3 pp, so KILL needs an estimate below -2.3 pp.
- **Flip:** if the pause has exactly no motion-specific effect (A_TV = 0, the rival), the verdict is INCONCLUSIVE about two times in three instead of KILL.
- **Bound:** P(KILL | A_TV = 0) = 0.34 (0.41 at SE 5.0, 0.27 at SE 6.1).
- The threshold basis is also off. The "+29 pp" comes from the audit's label, not from this prereg's (issue 2).
- **Fix:**
  - Use 95% intervals. WIN needs both policies, and KILL tests TV only, so neither needs a two-policy correction.
  - Set the NOT-TIMING margin to 17 pp: half of TV's own motion loss on first grasps (91% at speed 0 to 58% moving = 33 pp [trace]). It then reads "the pause explains less than half of TV's loss".
  - P(KILL | 0) becomes about 0.87, and P(A_TV lower bound > 0 | true 17 pp) is also about 0.87.

## 2. The first-grasp label is ambiguous, and the choice of label moves the effect by a factor of two
- **Wrong:** three parts of the definition are open.
  - "Completed closure" has no threshold.
  - Two-finger contact can come while the gripper is still commanded open (11 of 97 OURS and 13 of 97 TV moving episodes [trace]). "Lifted before the gripper is commanded open" is then already false, or undefined.
  - OURS sometimes sends a 1-2 step open command just after its first close (6 moving and 5 speed-0 episodes; TV none). The fingers barely move and the same grasp lifts the bowl, yet a literal "first close" label calls it a miss.
- The audit's label (rise > 3 cm within 4 s of the first close) is not a safe substitute. It leaves time for a second attempt by a fast arm, but not by a paused one. In 12 OURS moving episodes the fingers closed fully on nothing (opening about 2 mm), reopened, and the second grasp lifted the bowl inside the 4 s. The audit counts these as first-grasp successes; TV has none.
- **Flip:** the same traces give OURS moving 93/97 (audit), 75/97 (literal first close) or 77/97 (one reading of this prereg). The OURS-TV motion effect is +29, +16 or +15 pp. A window in seconds would favour every fast arm and could turn OPEN into TIMING.
- **Bound:** up to about 13 pp of apparent effect from the label alone, more than the registered 10 pp margin.
- **Fix:** lock this label, the same for all arms, with no time window other than the 60 s cap:
  - **Attempt** starts at the first step where the gripper is commanded closed for 3 consecutive steps, whatever object is there. Contacts before that (brushing, open fingers) are ignored.
  - **Success** = the target bowl rises >= 3 cm with two-finger contact within the last 5 steps, before the gripper has been commanded open for 3 consecutive steps.
  - **Everything else is a failure:** wrong object, empty close, never closing, cap reached.
  - On E-0038 this gives OURS 97/97 at speed 0 and 76/97 moving, TV 88/97 and 56/97, effect +12 pp. Put these values in the threshold basis instead of +29, and use them as a known-answer test of the new code.

## 3. "Only timing differs within a policy" is not true: the fast arms also change the execution scheme
- **Wrong:** the pause arms are synchronous: a chunk runs from its first action (TV 0-11, OURS 0-7), starting from a stopped arm. The fast arms are asynchronous and time-aligned: the first action of every chunk is dropped (two when the delay is 2 steps), TV runs actions 1-11 and replans every 11 steps, OURS runs 1-8, and each plan is computed while the old one is still moving the arm. E-0033, E-0034 and E-0038 give no reference value for TurboVLA run this way. The speed-0 cells remove this only if its cost is the same for a still and a moving bowl.
- **Flip:**
  - If dropped actions or chunk seams hurt TV mainly near a displaced bowl, A_TV shrinks and KILL is declared although the pause does cost grasps.
  - If they hurt TV mainly at speed 0, A_TV grows without any benefit from removing the pause.
- **Bound:** suppose removing the pause truly gives +20 pp moving and 0 at speed 0. An async cost of 15 pp on the moving bowl only leaves A_TV = +5, read as OPEN or NOT-TIMING. An async cost of 15 pp at speed 0 and 5 pp moving turns a true +5 into +15.
- **Fix:**
  - Make the decision contrast synchronous on both sides, changing one number: `--mode sync --d 1` against `--mode sync --d 24`, same E (OURS 8, TV 12), for both policies. Both flags exist in rt_eval_e38.py.
  - Keep OURS async (the deployed mode) as a reported reference, moving and at speed 0, with no role in the rule. It also keeps the E-0038 reproduction test.
  - TV async is optional. The cost is 2 extra cells of a cheap arm.
  - Check in the sanity test that the number and indices of executed actions per decision are identical in the d = 1 and d = 24 arms.

## 4. The rule has gaps, and one task can carry a WIN
- **Wrong:**
  - (a) TIMING and NOT-TIMING can both hold (A_P interval [+1, +9] under the registered margin), and no order is given.
  - (b) KILL looks at TV only, so it fires even when OURS is TIMING. Its action, "drop the speed argument for moving targets", would then contradict the experiment's own result for the on-board head.
  - (c) NOT-TIMING ignores the moving difference. A pause that costs 25 pp both moving and at speed 0 gives A = 0 and KILL, although speed matters.
  - (d) Treating the five tasks as fixed is justified for a claim about this panel, but not for a mean carried by one layout. In E-0038 the sign of D hung on task 8.
- **Flip and bound for (d):** TV first grasps on task 8 are 15% moving against 70% at speed 0 [trace]. If only task 8 gains, by 70 pp, A_TV = +14 pp with zero effect on the other four tasks. TIMING is then declared about 62% of the time (72% with 95% intervals), and the board work starts on one plate-side layout.
- **Fix:** register this order.
  1. Per policy, TIMING = A_P lower bound > 0, moving difference lower bound > 0, and the A_P point estimate still >= +5 pp after dropping whichever task lowers it most. If only the last condition fails, the label is "carried by one task" and counts as OPEN.
  2. NOT-TIMING = not TIMING, and the upper bounds of both A_P and the moving difference < 17 pp. If A_P is small but the moving difference is not, the label is "pause costs grasps regardless of motion" and counts as OPEN.
  3. Experiment: WIN = both TIMING. KILL = TV NOT-TIMING and OURS not TIMING. OURS TIMING with TV NOT-TIMING is INCONCLUSIVE, reported as "policy-specific".
  4. State that analyze.py writes rule_win and rule_kill as 0/1 on the OURS rows and 0 on the TV rows, as in E-0038. The predictions block then matches the rule.

## Checked, not blocking
- **Ceiling and floor:** TV has room (58% moving, 91% at speed 0). OURS is at 100% at speed 0, so its pause can only lower the rate, which the estimand allows.
- **Later closing in the pause arms:** TV closes at about 8.6 s and OURS at about 2.5 s. The bowl's mean distance from its start is already flat from 2 s on (3.8-4.7 cm over 2-7 s [trace]), so the extra belt time alone does not bias A_P.
- **Units:** all 150 units (inits 20-49) have a belt range >= 5 cm in E-0038's m2_ranges.json.
- **Repetition:** not a repeat of E-0033. That run swapped timing for an older head only, on other belts, with an action cap and no first-grasp measure; TV without the pause is new. The outcomes lead to different next steps once issue 4 is fixed.
