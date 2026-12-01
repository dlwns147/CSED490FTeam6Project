## Observation

**P-XINST’s grounding verdict stands for both Object heads.** On the Pi, each had named-first-lift rate \(H=11/20\) in the original layout and \(6/20\) in the swapped layout. Each completed the required instruction switch in just \(1/20\) task–layout pairs, \(C=0.05\), with task-bootstrap 95% CI \([0,0.15]\). Both missed the registered thresholds of \(H\ge0.75\) in each layout and \(C\ge0.60\). The trained-slot occupant was lifted in 29/40 BCall episodes and 28/40 dagger2 episodes.

One wording correction matters. \(C\) counts a **correctly directed switch** from lifting A under name A to lifting B under name B. A change from A to another object or to no lift also changes behavior, but earns zero. Thus “changing the name changed the lift in only 1/20 pairs” overstates the result. Equal aggregate scores also leave cell-level agreement and head equivalence unresolved. The registered “dagger2 ignores language” claim is **inconclusive**. This Object panel gives no grounding-based explanation for the LIBERO-10 paraphrase reversal. Fixed-goal paraphrase scores alone cannot distinguish grounding from slot following.

**The original P-REF stop also stands.** On init 10–14 the expert delivered 50/50 named first lifts in every cell and 50, 47, 50, 50 named placements. It failed the registered nominal-A style gate on horizontal grasp point, approach angle, close-to-lift time, and second-close frequency. The 1.36 cm horizontal discrepancy and the 1.3 versus 2.7 cm vertical grasp heights are separate measurements. Tuning height alone need not correct the horizontal miss.

## Research Gap

First certified lift identity can be **scored** without matching grasp styles. Its **probability** still depends on execution. A head can approach the requested object under both names and lose a switch because one grasp slips. Giving FAC-BC and π0.5-SWAP-BC identical recorded states controls the inputs to supervision. Their action labels still differ in both target choice and grasp mechanics, and their closed-loop trajectories can diverge after the first action.

That distinction determines the claim. A fidelity-only audit would suffice to ask whether the **whole scripted-expert training recipe** improves named lifts. P-REF also seeks evidence about referent supervision. For that purpose I would retain a limited check on nominal grasp geometry and timing. Even a pass only checks comparability on nominal-A successes.

## Hypothesis

**Approve one prospective amendment.** Tune approach angle and grasp offsets on init 0–4, then qualify one frozen expert on init 15–19. Keep a two-sided tolerance for geometry and timing. Make second-close frequency **one-sided**. Excess retries would undermine the proposed expert’s suitability, while requiring a minimum retry rate would reward adding unnecessary closes. A second close records a recovery action and by itself does not establish that the first grasp failed.

## Falsification

Freeze the expert, scorer, and following rule before inspecting init 15–19. **Every condition must pass.**

1. **Fidelity.** Run all 200 expert episodes, 10 tasks × 5 resets × 2 layouts × 2 names. In **each** 50-episode layout–name cell, require at least **45 named first certified lifts** and **45 named placements**. Use the existing certificate of a grasp and rise of at least 2 cm for three steps. Score placement by the named object lying within 5 cm of basket centre at the last pre-terminal step. The environment’s original-A success flag cannot score name B.
2. **Nominal comparison.** Run BCall on the same 50 original-layout, name-A resets. Require **at least 40 shared successes**. Use those same matched episodes for every style statistic and the original audit’s pairing and aggregation for the existing geometry measures.
3. **Geometry.** Require horizontal grasp-point discrepancy at first close **≤1.0 cm** and approach-angle discrepancy over the last ten pre-close steps **≤15°**, using the original audit scorer. Add an explicit vertical check since height is now a tuning target. Require the **absolute median paired difference** in hand height above the object origin at first close to be **≤1.0 cm**. Height supplements the horizontal check.
4. **Timing and retries.** For first-close step and close-to-certified-lift duration separately, require the expert median divided by the BCall median to lie in **[0.80, 1.20]**, inclusive, using unrounded values. Require **expert second-close share minus BCall second-close share ≤10 percentage points**, with no lower bound. Report both shares. At the old values, 0% versus 16% passes this amended retry check, while 11 versus 9 steps still fails timing.

A miss on any condition closes amended P-REF before a student fit. A pass authorizes the registered comparison. Interpret any gain as improved **instruction-conditioned first-lift behavior**. Report named lift, wrong lift, and no lift by layout and name alongside \(H\) and \(C\), so a reader can see how much of the gain accompanied improved grasp completion.

## Minimal PoC

| Item | Verdict | Next | Cost |
|---|---|---|---|
| P-XINST, g331 | Grounding criterion missed by both heads. Differential language-ignoring claim inconclusive. | Correct the interpretation of \(C\) and scope the result to the Object panel. | 0 new episodes |
| P-REF, g334 | Fidelity passed. Original qualification failed. | Retain g334 as the failed audit. Use init 0–4 for development. | Development simulation only |
| Amended qualification | Approve one fresh test with the gate above. | Freeze one expert, then audit init 15–19 once. | 200 expert + 50 BCall sim episodes |
| Student comparison | Conditional on qualification. | Train on init 20–24. Apply the registered FAC-BC, π0.5-SWAP-BC, and REF sim gate on init 30–34. Advance to the board only on a pass. | Registered ≤6 GPU-h budget, then 120 board episodes per evaluated head on init 40–42 |