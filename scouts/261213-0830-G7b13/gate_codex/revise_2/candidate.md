# Re-gate of K2 — LAST REPAIR (author's revision; the repair block lists what changed and why)

## K2

- **title:** Does a distilled head's place failure follow a learned destination prior or the physical reachable boundary? A mirror-displacement test with the reach confound removed
- **root_question:** The original field decision is whether D2 should spend its next effort on timing and foresight (RTC, async queue, event triggers, WM4VLA-style forecasting), on placement-position coverage, or on recovery-state coverage. The rival that makes this consequential is the frontier account that moving-target place failures are staleness or velocity-perception failures. E-0037 argues against it: 48 of 49 failing episodes re-grasp and never place on a receptacle that has stopped. The repaired question is whether a 21.5M π0.5-distilled head's release point on a **static, verified-reachable** displaced receptacle is biased toward the task's nominal position. Placement-position coverage is worth building if the bias slope β is at least 0.3 and predicted success loss is at least 30 pp.
- **contribution:** If it wins, the result would read: "In a compact distilled policy, the loss on a moving receptacle that has stopped is a learned destination prior, not a timing problem. Static displaced controls belong in every dynamic benchmark." Teams building dynamic-task policies would then compare position-coverage training with student-state DAgger before buying faster inference or foresight.
- **source_type:** bridge (our observation × a paper's account)
- **source:**
  - E-0037 (receptacle static for ~1000 steps, 48/49 re-grasp and never place) creates the question. Without it there is no static re-place phase to explain.
  - arXiv:2611.32206 (the direct instruction path sends the arm to the training location) gives the mechanism and a training-free comparator, but it covers object reach only.
  - arXiv:2612.08215 (Active Noise Maps, π0.5, +56 pp on dense object-placement grids) is new in this repair. It shows that spatial position generalization is a recognised, fixable failure for π0.5. It targets the approach phase, not receptacle placement, and I did not open the full text.
  - LIBERO-MAX (arXiv:2609.36518 per the gate's opened primary) has no static displaced control. This supports novelty only.
  - Removing E-0036 changes nothing now, because the cosine pre-test is replaced. I drop it as a source.
- **first_pass:** Stage-1 entry 1, repaired after the value gate. The three changes follow.
  - Codex's workspace-clipping counterexample is answered by excluding positions near the reach boundary and by a mirror design.
  - The cosine pre-test is replaced by per-axis slopes on post-re-grasp hover points, as Claude's gate asked.
  - Success differences become secondary, because the stated 28% discordance could not support a 30 pp paired effect.
- **thesis:** New. How much of a compact policy's moving-target loss is position prior that timing methods cannot reach? This bears on D2.
- **hypothesis:** I considered two mechanisms and kept the first.
  - **Kept: learned destination prior.** The place-phase target is the observed receptacle regressed toward the task's training receptacle location. When the receptacle is displaced by d along an axis, the release lands at nominal + (1 − β)·d, with β ≥ 0.3 predicted. The bias slope β is the sign-resolved fraction of the displacement the head fails to track.
    - **Prediction 1 (mirror).** For positions +d and −d about nominal, both inside the verified-reachable set, the signed release error flips sign: always toward nominal.
    - **Prediction 2 (teacher).** If π0.5 shows the same slope, the prior is inherited and teacher-label DAgger cannot remove it.
  - **Weaker, not used: a state-dependent arm-pose prior after re-grasp.** It predicts failures that depend on the post-failure snapshot but not on receptacle position. It is already covered by Rival B and the P-arms, so it needs no separate mechanism.
- **rival:**
  - **Reach-boundary or workspace clipping** (the Codex objection). It predicts release errors toward the boundary or the robot base, with the same sign on both mirror sides. The WIN excludes this in two ways. Every displaced position is first verified reachable with a margin, and the release error must flip sign across the mirror.
    - Verification (zero GPU): an IK or scripted-reach check with a ≥5 cm margin inside joint limits and no occlusion. Positions π0.5 itself fails to place on (in under 50% of ≥5 episodes) are excluded as geometry-limited. This does not remove the inherited-prior case, because the teacher still succeeds where it is not biased.
  - **Rival B, post-failure state.** It predicts β ≈ 0 from a clean start and low success from the restored snapshots at every receptacle position.
  - **Timing or foresight rival.** It predicts static arms at nominal rates in both factors.
  - **Counterexample test.**
    - *Failed case:* nominal 90%, displaced 45%, and release error toward the robot base on both mirror sides (cosine toward nominal ≈ 0.6 on one side, −0.6 on the other). Success drops, but clause 2 (sign flip) fails, so there is no WIN.
    - *Surviving case:* an image-regression bias. The head localises an unfamiliar pixel region badly and regresses toward the mean, which is also a pull toward nominal. I count this as the "learned destination prior" the claim names, and it is not separable from the instruction-path account by this test. The mechanism read is therefore secondary: pathway versus visual regression. It cannot change which recipe class ships, because both are fixed by position coverage.
- **estimand:** Primary: bias slope β per axis (along-belt and across-belt separately), on release and hover points from fresh static cells, with a task-cluster bootstrap. Secondary: success difference S-disp − S-nom, and the sign-flip across the mirror.
- **poc:**
  - **Step 0 (0 GPU, under 1 h, existing E-0034/E-0037 traces).**
    - Take each task's nominal receptacle coordinates from the LIBERO init file and record how they were taken.
    - On post-re-grasp hover points, where the receptacle is static, fit β per axis and per task.
    - Gate: sign agreement ≥75% per axis and a pooled β ≥ 0.2 → Step 1. Agreement ≤60% or β < 0.1 → anchoring retired.
    - The across-belt offset matches the along-belt offset in E-0037, so I score axes separately instead of by cosine. The cosine ≈ 0.7 cap no longer applies.
  - **Step 1 (about 2.5 GPU-h, readable in under 4 h).**
    - Units: 10 tasks × 10 inits × {S-nom, mirror pairs at ±d, d in {8, 12 cm} along-belt and across-belt}. That is about 100 nominal cells plus 200 mirror cells, all verified reachable, for roughly 300 head episodes.
    - Primary: release error per cell (continuous, so the effective n is far larger than for a binary endpoint). Scorer: simulator release point plus success at 60 s.
    - Precision: with ~20 cells per task and between-task spread ≈ 3 cm (not measured, an assumption), β half-width ≈ ±0.15. This is what Step 0 must supply, and the gate stops the run if the half-width exceeds 0.2.
    - Success is secondary. A paired 30 pp effect needs discordance of at least 30%, which the borrowed 28% does not support, so success is not the decision variable.
  - **Step 2 (about 5 GPU-h, conditional).** π0.5 on the same S-disp cells (300 episodes at 120.7 ms). The restored-snapshot P-nom / P-disp arms are run only if β ≥ 0.2 and snapshots exist. The π0.5-on-snapshot arm doubles as K1's teacher crossover. Total ≤8 GPU-h, no board time.
  - **Missing feasibility facts:**
    - Whether E-0034 traces store the receptacle and gripper pose at 20 Hz. Cheapest check: open one trace.
    - The place-success radius. Cheapest check: read the environment's success predicate, which sets how β maps to a success loss.
    - Per-task nominal receptacle coordinates.
- **win_kill:**
  - **WIN:** Step 0 passes, and in Step 1 the pooled β is ≥ 0.3 with a lower bound > 0.15 on both mirror sides, sign-flipped across the mirror, in the verified-reachable region. The predicted success loss from β and the success radius is at least 30 pp.
    - **Ships next, a matched-cost contest on F3 units (same 200 cells as E-0035 and the same 12M head, so 27–32 ms per decision on the board):** (a) base 54.5%, (b) N, student-state DAgger, 61.5%, (c) position-coverage fine-tune (static receptacle at randomised positions over the F3 range, matched frame count to N), and (d) a third recipe that serves both settings, N plus (c) at the same total frames.
    - Position coverage is chosen if (c) − N has a lower bound ≥ +5 pp. Otherwise a tie goes to N.
    - If β is also high for π0.5, the teacher-label route is excluded for (c); the coverage data must be scripted or randomised.
    - Forecasting, velocity and event-trigger methods are retired as remedies for the re-place failure, over the tested F3 range only.
  - **KILL:**
    - β < 0.1 with the interval excluding 0.2 → destination-prior correction is retired; D2 moves to recovery-state coverage and the event-triggered comparator (arXiv:2609.22587).
    - A one-sided sign (no flip) with an interval excluding a flip → the reach or base-pull geometry account holds; this is a known limitation, not a gap.
    - Step 0 itself fails → anchoring is retired.
  - **Inconclusive:** β between 0.1 and 0.3, or a half-width above 0.2, is reported as such. The mirror design is then widened to ±d at a third distance, and no recipe ships.
  - **Why this order:** every D2 method contest first needs to know which recipe class is eligible, and Step 0 costs nothing.
- **arithmetic:**
  - Cost is in episodes. Step 1 is about 300 head episodes at roughly 30 ms per decision.
  - **Borrowed numbers, with source and population:** E-0037 (our F3 sim): first-release offsets of 0.095–0.159 m in failures versus 0.045–0.083 m in successes. PSG (π0.5, LIBERO-PRO Object-Position): reach 22.0 → 52.6 and success 16.6 → 40.8, a different policy and phase, used only to show that pathway effects exist. ANM (π0.5, dense-grid object placements): +56 pp, object reach and a frozen policy.
  - **Unmeasured assumptions, to be checked in Step 0:** between-task spread (3 cm), the success radius, and the nominal positions.
  - Success-based precision is not used, because the previous ±12–15 pp assumed a 28–35% discordance taken from board LIBERO-10 contrasts.

```repair
repair:
- {id: "K2", answers: ["Codex: workspace clipping satisfies WIN (release at the reach boundary has cosine 1 toward nominal) -> the margin-verified reachable set and the mirror sign-flip clause; one-sided pull excludes WIN", "Codex: a 30 pp paired effect needs discordance of at least 30%, and the borrowed 28% fails -> the primary endpoint is the continuous release-offset slope β, with success secondary", "Codex: intervene on the prior independently of deployment geometry -> mirror +d / -d about nominal at the same physical reach, with π0.5 as a teacher check", "Codex: a remedy claim must be compared with N at matched cost -> the matched-frame contest (a-d) on the E-0035 F3 units, with the tie going to N", "Claude: Step 0 must use post-re-grasp hover points, not first releases -> Step 0 is specified on static hover points and gates Step 1", "Claude: the across-belt offset equals the along-belt offset, so cosine is capped near 0.7 -> per-axis slopes replace cosine", "Claude: report nominal coordinates and how they were taken -> a Step 0 requirement from the LIBERO init file", "Claude K1: fold the teacher crossover into K2 -> π0.5 on S-disp and on the snapshots in Step 2"], changed: "Test: continuous bias slope β plus a mirror sign-flip inside a margin-verified reachable region, replacing the success difference and cosine. Comparator: a four-recipe matched-cost contest after a WIN. Remaining counterexample: image-regression bias is not separable from the instruction pathway, a secondary read that does not change which recipe ships.", dropped: ""}
```

```searches
searches:
- {query: "arXiv:2612.08215 abstract (fetch)", where: "arXiv", hits: ["arXiv:2612.08215 From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies"], open: "object placement shifts and approach reachability for a frozen π0.5; receptacle or goal placement, small distilled students and per-step noise-intervention cost are not covered in the abstract"}
refs:
- {id: "arXiv:2612.08215", title: "From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies", url: "https://arxiv.org/abs/2612.08215", checked: "2026-12-13"}
papers:
- {id: "arXiv:2612.08215", title: "From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies", date: "2026-12", result: "AIMS-VLA: noise tickets steer a frozen π0.5 toward a good interaction state; a Gaussian-process reachability map picks base policy or ticket per placement; +56.00 pp full-task success in simulation and +52.22 pp on a real robot", assumption: "placement shifts mainly break the early approach phase and are fixable by steering plus fewer than six new demos per task", endpoint: "full-task success on dense LIBERO placement grids and a real disassembly task", open: "receptacle or goal displacement, small distilled students, per-step intervention cost", contradicts: ""}
```

**Not verified:**
- I did not open full texts for ANM, LIBERO-MAX or PSG.
- I do not know whether the E-0034 traces store gripper and receptacle poses.
- The between-task spread and the place-success radius are assumptions until Step 0.
- The ±0.15 half-width on β is a projection, not a measurement.

