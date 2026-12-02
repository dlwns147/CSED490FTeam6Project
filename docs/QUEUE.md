# Experiment queue

**Loop rules (selection, checklist, reporting, self-improvement): [LOOP.md](LOOP.md).** This file holds only the items. The loop runs the top **approved** item, else the top **proposed** one, and never stops on its own.

| # | Item | State | GPU cost |
|---|---|---|---|
| Q3 | Settle mild-blur vs. noise-only with more episodes | **done 2026-11-17: not adopted** (clean 10 cm/s −3.9 < −3; blur +13 / +20 passed) | 1.4 h |
| Q2 | Aim ahead of moving objects: oracle upper bound first | **done 2026-11-17: NO-GO** (best oracle +8.3 at 10 cm/s after baseline fix; need +10; underpowered) | 1.1 h |
| Q5 | Why grasps of moving objects fail | **done 2026-11-17**: no single dominant class → reported, loop stopped (taken as approved when the loop was restarted at 11:49 UTC) | 45 min |
| Q6 | Partial co-motion, powered test | **done 2026-11-17: NO-GO** (10 cm/s −2.6 [−8, +3]; 5 cm/s +5.6 [+1, +10]) → co-motion closed, Q7 dropped | 2 h |
| Q8 | What causes drops (g59 traces) | **done 2026-11-17: slide-out 80%**, grip off the rim at lift (AUC 0.78) → Q9 | none |
| Q9 | Feel a bad grip, re-grasp | **done 2026-11-17: NO-GO** (finger opening AUC 0.54; the robot cannot feel it) → Q10 | ~20 min + ~1.5 h |
| Q7 | Do the policy's keypoints see motion? | **dropped** (Q6 NO-GO) | — |
| Q10 | Can the policy *see* a bad grip? | **done 2026-11-17: nominal GO (0.81), but confounded**; on moving bowls 0.69-0.72 → step 2 not run | 45 min |
| Q11 | Is the motion gap data or latency? | **probe A: data route GO** (zero delay −3.1; motion costs 40 at zero delay); closed loop also −2.4 (g64) → **data route confirmed**; probe B (expert) in progress (ceiling: the whole 30-point still → 10 cm/s gap) | ~1.5 h |
| Q12 | Fair big-model baseline: SmolVLA at zero latency, current setup | **done 2026-11-18: claim holds** (recipe +18 / +26 / +24 over zero-latency SmolVLA) | 4 h |
| Q13 | Self-imitation round 3 at scale, moving-belt heavy | **done 2026-11-18: not adopted** (10 cm/s −6.2; 5 cm/s +6.3) → Q14 | ~2-3 h |
| Q14 | Self-imitation round 3 without the 10 cm/s episodes | **done 2026-11-18: adopted** (5 cm/s +5.0 [+1.9, +8.2]; 10 cm/s −0.8; still +0.3) | 3 h |
| Q15 | Is the simulated belt too harsh? Sensitivity run | **done 2026-11-18: yes** (release +17.9 at 10 cm/s) → **user decision: switch benchmark?** | ~1.5 h |
| Q16 | LIBERO-Object check for `si3v` before the Pi recommendation | **done 2026-11-18: passes** (−1.7 / +3.0 / −0.6) → new Pi head recommended | ~1.5 h |
| Q17 | Self-imitation round 4: speed curriculum | **done 2026-11-18: not adopted** (5 cm/s +2.7, 10 cm/s −3.5) → self-imitation closed | ~6 h (collection 3.5 h) |
| Q18 | Policy ranking under the alternative belt rule (for the Q15 decision) | **done 2026-11-18: ranking holds** (+25 / +28 under release; +24 / +31 standard) | 4 h |
| Q19 | Self-imitation with a grip-quality filter (keep 10 cm/s successes only if the grip was on the rim) | **done 2026-11-18: not adopted** (10 cm/s −2.1) → 10 cm/s data route closed | 6 h |
| Q20 | Camera robustness of the adopted head (noise 2%, blur 1.5 px) | **done 2026-11-18: noise OK, blur −5.8 still → caveat** | 2 h |
| Q21 | True-reward residual (ES) on top of the frozen policy at 10 cm/s | **stopped: diverged** (step too large; not a test) | 1.5 h |
| Q22 | Theory: an open-loop grasp model for the speed limit (CPU only, g61 traces) | **draft result** | none |
| Q23 | Full RL fine-tuning of the flow head with the true reward | **closed: both runs collapsed** (run 2: 0.50 → 0.64 at it 3 → 0.33 at it 12); best checkpoint −3.7 on held-out → RL closed | ~8 h + eval |
| Q24 | Theory test: does a faster gripper fix 10 cm/s? (Q22 prediction) | **done 2026-11-19: not confirmed** (4× −6.3, 2× −4.7 at 10 cm/s) → Q26 | 4 h |
| Q25 | Pi-in-the-loop check of the new head (stated default, 12:00 UTC) | **done 2026-11-19: passes** (35 ms median, success within 2-3 points of the old head) | Pi 2.5 h |
| Q26 | Co-design: retrain the policy for a 4x faster gripper | **done 2026-11-19: NO-GO** (10 cm/s −6.3 vs. normal gripper; retraining adds 0.0) | 7 h |
| Q27 | Release-belt speed curve, ours vs. SmolVLA (2.5 / 5 / 7.5 cm/s) | **done 2026-11-19: claim holds at every speed** (+23 to +28) | 5 h |
| Q28 | Proper RL: PPO with a value baseline and potential-based shaping | **done 2026-11-20: null at both step sizes** (replications −6.0 and +0.2) → **RL closed** | ~20 h |
| Q29 | Fair hardware for SmolVLA: its vision encoder on the Hailo-8L, like ours (user request) | **compiling** | DFC ~1-2 h + Pi + sim |
| Q30 | Measure recent baselines in our harness: MINERVA (0.54M), TurboVLA (0.2B), VLASH and PPC (execution methods) | **setting up** | days |
| Q1 | Measure blur / noise of the real camera | waiting on Part 1 (teammate); **now decides x4dn3 vs. x4dnb1** | none |
| Q4 | One results page for the presentation | **done 2026-11-17**: [results page](https://claude.ai/artifact/8hFgrVZcCoBeZSQ2E5fpd7) (source `results.html`, figures from `figures/`) | writing only |

Approval: the user started this queue loop on 2026-11-17 after these four were proposed; order is by what GS11 can run now.

---

## Q3. Mild-blur (`x4dnb1`) vs. noise-only (`x4dn3`): more episodes on the two failed checks

**Why:** g56 failed two checks narrowly, both inside noise (10 cm/s clean −5, interval −14 to +5; blur at 5 cm/s +9, interval −4 to +23; that blur reference was one recipe seed). One more batch either settles it or closes it.

**Batch g57 (320 jobs):**
- recipe seeds 1 and 2 under 1.5 px blur, still and random 5 cm/s, scene seeds 1000/2000 (80 jobs), so the blur reference has 3 seeds like everything else;
- both models, 3 seeds each, scene seeds 3000/4000, clean random 10 cm/s and blur random 5 cm/s (240 jobs).

**Rule (fixed 2026-11-17 08:40 UTC, before launch).** Pool all scene seeds available for each cell (still: 1000/2000; random cells: 1000-4000), 3 seeds per model. Adopt `x4dnb1` only if all hold:
1. clean, random 10 cm/s: diff ≥ −3;
2. blur 1.5 px, random 5 cm/s: diff ≥ +10;
3. blur 1.5 px, still, now against the 3-seed reference: diff ≥ +10;
4. then on the Pi chip: ≤ 12 ms per frame, cosine ≥ 0.99.

The other g56 checks (clean still / 5 cm/s, 2% noise) already passed and are not re-run.
Otherwise keep `x4dn3` and close the question. `x4dnb1` stays a fallback only if Q1 shows a blurry camera.

**Init-state note (12:45 UTC):** scene seed 2000 normally starts from `--init0 5`; g57 used `--init0 0`, so in the blur cells the two models were partly measured on different initial states. On matched states only, the blur gains are +16 (still), +14 and +13 (random 5); check 1's cell was balanced. Verdict unchanged.

**Result (g57):** checks 2 and 3 pass (+13.1, +19.7); check 1 fails (−3.9, interval −11 to +3). Kept `x4dn3`. The blur gain is firm, so Q1 (real camera) now decides between the two.

---

## Q2. Aim ahead of a moving object: oracle upper bound first

**What is already known (PART2 2a):** no policy aims ahead (plan shift ≈ 0 per unit of object motion), and making motion visible with a 4- or 8-step-old frame did not help (g17, NO-GO). So training the policy to *see* motion is closed. The open question is whether aiming is the bottleneck at all.

**Principle:** if the arm moves with the object (actions expressed in the object's moving frame), a stale plan stays valid. Test that with the true belt velocity first. If even the oracle doesn't help, the whole aim-ahead family is dead and we know motion failures come from something else (grasp dynamics, belt pushing the object out of the closing gripper).

**P0a, oracle feed-forward (batch g58, ~240 jobs, ~1 h).** New flag `rt_eval.py --ff k`: while the object is on the belt and not yet lifted, add k × (true belt velocity in m/s) to the translation part of each executed action. Nominal k = 1 (OSC moves 0.05 m per unit action per 50 ms step, so +v units co-moves the arm with the object). Sweep k ∈ {−1, 0.5, 1, 2}; −1 checks the axis sign. *Calibration before launch (10:09 UTC):* the controller's real gain is 0.0127 m per step per unit of action (measured, linear for 0.05-0.2; not the nominal 0.05), so k = 1 adds 3.9 × v units; the robot base frame equals the world frame, so the belt axis is action axis 1. `--ff 0` reproduces a g44 episode set exactly. Recipe `x4dn3`, seed 0, scene seeds 1000/2000, cells back-and-forth 5, random 5, random 10. k = 0 is the existing g44 run (same code path).

**Rule P0a (written in the 09:41 UTC tick, before g57 finished at 10:01 and before any code or launch):** GO to P0b if the best k gives ≥ +10 at random 10 cm/s over k = 0. Otherwise NO-GO for the aim-ahead family; write up "aiming is not the bottleneck" and move to Q4.
**P0b:** best k on 3 seeds, scene seeds 3000/4000. Confirm if the gain at 10 cm/s ≥ +8 and still unchanged (by construction).
**Result (g58):** best k = 0.5 gives +0.9 at 10 cm/s (k = 1: −21, k = 2: −38, k = −1: −17). **Corrected 12:45 UTC:** the k = 0 baseline's scene seed 2000 used other initial states (`--init0 5`); on the same states the best gain is +8.3 (−13 to +27), k = 1 −13, k = 2 −30. Still NO-GO by the rule; P0b and P1 are not run. Failure split (recipe, 3 seeds): at 10 cm/s, 20% of episodes fail after the lift and 19% never lift; the oracle fixes neither. Details in PART2 2a, probe 3.

**P1 (only after P0b GO):** replace the true velocity with one estimated from the policy's own spatial-softmax keypoints over the last k frames (no extra model, runs on the Pi's CPU). Its own rule is written before launch. Related: Pace-and-Path correction (training-free, chunk-level) is the closest prior work; this would be its first edge-board test plus a delay-aware variant.

## Q1. Real-camera blur and noise (Part 1)

About 50 frames from the Pi camera at the robot's working distance and lighting; estimate blur (σ in px at 224×224) and pixel noise. Decides: blur σ ≥ 1 px → re-open `x4dnb1`; otherwise `x4dn3` stays.

## Q4. Results page

The main figures, the head-to-head with related work, and the Pi-loop numbers on one page for the presentation.

## Q5. Why do grasps of moving objects fail?

**Why:** Q2 showed about half the success lost to motion happens after the object is lifted (placing or dropping it), and the other half is not a reaching problem. This is the real bottleneck on moving objects, and no related work separates the two.
**Probe (~20 min, no training):** record per episode the object pose relative to the gripper at the lift, the end pose relative to the plate, and whether the object was dropped (`rt_eval.py` rows only, `--ff 0` unchanged). Recipe, still vs. random 10 cm/s, 2 scene seeds.
**Decides:** off-centre grasps (belt moves the object while the fingers close) → the fix is a grasp-timing or close-on-contact rule, testable in one batch; drops or misplacement with centred grasps → the fix is in the placing phase, and self-imitation data at speed is the lever.

**Batch g59 (180 jobs):** `rt_eval.py --trace 1` (per-step object and hand position, gripper command, belt velocity; checked to reproduce a g44 episode set exactly). Recipe `x4dn3`, 3 seeds, still / back-and-forth 5 / random 10, scene seeds 1000/2000 — the same episodes as g44/g46, now with traces.

**Classification, fixed 2026-11-17 11:55 UTC before launch** (failed episodes, belt-collision episodes excluded):
- *missed reach:* hand never within 3 cm (xy) of the object;
- *off-centre close:* when the gripper command first turns to close near the object, the hand-object xy offset is > 2 cm;
- *slip while closing:* centred close (≤ 2 cm), but the object moves > 1.5 cm relative to the hand between close and lift (the belt keeps pushing until the 3 cm lift);
- *drop:* object lifted ≥ 3 cm, then back within 1 cm of its start height, more than 5 cm from the plate;
- *misplaced:* lifted, not dropped, ends more than 5 cm from the plate;
- *other:* anything else (e.g., ends on the plate but the task check fails).

**Decision:** if off-centre close + slip are the largest share of moving-object failures and at most 5% of still episodes, the next item is a grasp-timing fix (close only when the hand-object offset is small, or co-move only during closing), one batch with its own rule. If drop + misplaced dominate, the next lever is self-imitation on the placing phase. Otherwise report the split and stop.

**Result (g59, 12:39 UTC):** failures, % of episodes — still: drop 6, never lifted 2; back-and-forth 5: drop 14, never lifted 9; random 10: drop 15, never lifted 26. The pre-set "off-centre > 2 cm" threshold was wrong for bowls (successful grasps close on the rim, 4-4.7 cm from the centre), so off-centre and slip cannot be separated as planned. Robust measures: never-lifted closes at 7.4 cm from the centre at 10 cm/s (≈3 cm, ≈300 ms late); drops pass much closer to the centre before closing (0.8-1.1 vs. 1.9-2.7 cm). Neither class dominates at both speeds, so per the rule: reported, stop. Details: PART2 2a, probe 4.

## Q6. Does partial co-motion help? A powered test

**Why:** after the baseline fix, k = 0.5 oracle co-motion gave +8.3 at 10 cm/s with an interval of −13 to +27, and Q5 found 10 cm/s failures are closes about 3 cm late, which is what co-motion should fix. The g58 test (n ≈ 70) could not see a +8 effect.
**Batch (~1.5 h):** k ∈ {0, 0.5}, recipe 3 seeds, random 10 cm/s and back-and-forth 5, scene seeds 1000 (`--init0 0`) / 2000 (`--init0 5`) / 3000 / 4000 (`--init0 10`, `15`): n ≈ 450 per arm at 10 cm/s, enough to see about 8 points.
**Batch g60 (480 jobs):** both arms run fresh on identical episodes (k = 0 is not borrowed from older batches, so the init-state mix-up cannot recur): 2 k × 2 cells × 3 seeds × 4 scene seeds × 10 tasks × 5 episodes = 600 episodes per arm per cell before exclusions. Smoke (k = 0.5, back-and-forth 5, scene 4000 / `--init0 15`) recorded the intended settings.
**Rule (fixed 2026-11-17 14:46 UTC, before launch).** Diff = success(k = 0.5) − success(k = 0), %, belt-collision episodes excluded per arm, 95% bootstrap over the 120 paired task files per cell. GO if random 10: diff ≥ +8 and interval lower bound > 0, and back-and-forth 5: diff ≥ −3. GO → next item is P1 (velocity from the policy's own keypoints, Pi CPU). NO-GO → oracle co-motion is closed; the next lever is the grasp itself (Q5: late closes at 10 cm/s, drops at 5 cm/s).
**Result (g60, finished 16:47 UTC):** random 10: k = 0 56.0 vs. k = 0.5 53.4, diff −2.6 [−8.0, +2.7] (411 / 416 episodes); back-and-forth 5: 70.4 vs. 76.0, +5.6 [+1.0, +10.3]. **NO-GO.** Co-motion cuts never-lifted episodes at both speeds (23.4 → 20.9, 8.9 → 5.2) but adds drops at 10 cm/s (lifted-then-failed 20.7 → 25.7). Oracle co-motion is closed; Q7 is dropped. PART2 2a, probe 6.

## Q7 (proposed, runs next). Do the policy's own keypoints see the object move?

**Why:** if Q6 is GO, P1 needs a velocity estimate on the Pi with no extra model; the policy already computes 32 spatial-softmax keypoints per camera (`SpPolicy.cam`). If none of them follow the object, P1 needs a different estimator (frame differencing). The answer is useful before Q6 finishes, and it costs no training.
**Probe (~40 jobs, ~15 min, CPU-heavy, can share the box with g60's tail):** `rt_eval.py --trace 1` plus a new `--kp 1` that also logs the keypoints of the newest frame each step. Recipe seed 0, random 10 cm/s, scene seeds 1000/2000. Per keypoint, regress its displacement over the last 4 steps on the object's true displacement (belt axis), pooled over episodes before the lift.
**Rule (to be fixed before launch):** P1 is feasible as planned if the best single keypoint, or a least-squares mix of ≤ 4 keypoints fit on scene 1000 and tested on scene 2000, reaches R² ≥ 0.5 for object velocity. Otherwise P1 switches to a frame-difference estimator.

## Q8. What causes drops? Analysis of the g59 traces, no new runs

**Why:** drops are 14-15% of moving-object episodes and 6% even when still. More moving-belt self-imitation data is not the lever: self-imitation already includes moving-belt successes, and up-weighting them was NO-GO (g21/g22, PART2). So first find the mechanism.
**Probe (CPU only, minutes):** for each dropped episode in g59, check (a) does the gripper command reopen before the drop (policy releases early), or (b) does it stay closed while the bowl falls (bowl slides out of a shallow rim grasp), and where on the rim it was gripped relative to the belt's direction of motion.
**Decides:** (a) dominant → the release timing is the target (a chunk-level gripper hysteresis rule, testable in one batch); (b) dominant → grasp depth (close lower on the rim), a self-imitation filter on grasp depth or a gripper-hold rule. **Rule (fixed 2026-11-17 14:48 UTC, before the analysis):** drop episodes as classified by `grasp_failures.py` (all three g59 cells, pooled). Fall start = first step after the height peak where the bowl is > 1 cm below the peak. (a) *release*: the gripper command is open (≤ 0) at any step between the lift and the fall start; (b) *slide-out*: closed throughout. A class is dominant at ≥ 60% of drops; otherwise both are reported and Q8 adds no fix item.
**Result (14:50 UTC):** slide-out 80% of 83 drops (release 20%) → slide-out is dominant. The predictor is the grip position at the lift: 67% of slide-outs vs. 20% of successes hold the bowl outside 3.6-5.0 cm from its centre (AUC 0.78); grasp height and timing do not differ. Next: Q9. Details: PART2 2a, probe 5.

## Q9 (proposed, runs after Q6). Can the robot feel a bad grip, and does a re-grasp fix drops?

**Why:** Q8 shows drops are decided at the grasp (fingers off the rim), on still and moving bowls alike. A real gripper reports its finger opening (the last two numbers of the robot state the policy already reads), so a grip check needs no camera or extra model.
**Step 1 (~60 short jobs, ~20 min):** add the finger opening to `--trace`; re-run g59's still and random-10 cells for seed 0. Test whether finger opening 3 steps after the close separates slide-outs from successes (AUC).
**Step 1 batch g61 (queued 15:23 UTC, starts automatically when g60 finishes):** the same 180 job lines as g59 (recipe 3 seeds, still / back-and-forth 5 / random 10, scene seeds 1000/2000 with g59's init states, so episodes reproduce g59) with `rt_eval_q9.py`, which only appends the two finger joint positions to each trace row. Checked: one g59 episode reproduces exactly; a held bowl leaves the fingers at about 2 mm (rim thickness), open is about 39 mm.
**Rule step 1 (fixed 2026-11-17 15:23 UTC, before g61 runs):** episodes labelled by `grasp_failures.py` + the Q8 release/slide-out split. Feature = finger opening (sum of the two joints' absolute positions) at the lift step. AUC of slide-out vs. success, either direction, pooled over the 3 cells; also a threshold fit on seeds 0-1 and tested on seed 2. Step 2 goes ahead if pooled AUC ≥ 0.75 and the held-out seed keeps ≥ 0.70.
**Result step 1 (g61, finished 17:31 UTC; reproduces g59 episode for episode):** finger opening at the lift: AUC 0.54 pooled (66 slide-outs, 562 successes), 0.59 on held-out seed 2 → **fails (needs 0.75)**; step 2 as designed is not run. Checked before closing: no other time point works either (exploratory, 3 to 10 steps after the close and 3 to 6 after the lift: best 0.65). Both kinds of grip close the fingers to the same ~5 mm, because the rim is thin wherever it is held. So the robot cannot *feel* a bad grip. Also found: after a slide-out the policy reopens the gripper in 63 of 66 episodes, with ~200 steps (10 s) left, but lifts the bowl again in only 6.
**Step 2 (only if step 1 passes):** a re-grasp rule in `rt_eval.py`: if the opening says "bad grip" before the lift, reopen and let the policy re-plan. One batch, recipe 3 seeds, still / back-and-forth 5 / random 10. Rule written before launch; target: drops halved with no loss elsewhere.
**Related work:** detecting grasp success from the finger opening is a standard trick when collecting learned-grasping data; the new part is using it as a re-grasp trigger for a delayed real-time policy on moving objects.

## Q10. Can the policy *see* a bad grip? A free probe on its own features

**Why:** Q8: slide-outs are decided by where the fingers hold the rim (AUC 0.78 from the true hand-bowl distance), but Q9: the finger opening can't tell. The cameras can see the grip, and the encoder already computes features of every frame, so a linear probe on those features costs nothing on the Pi. If it works, it triggers a re-grasp before the bowl is carried (lower, reopen, re-plan). That matters more because, after a drop, the policy almost never recovers (6 of 66).
**Related work:** learned visual grasp-success classifiers are common in grasp learning; new here: a probe on a deployed policy's own (distilled, chip-run) features, used mid-episode as a re-grasp trigger under delay.
**Batch g62 (180 jobs):** g61's job lines plus `--rec`, which stores the policy's encoder features each step. Smoke: one job (random 10, 5 episodes) reproduces g61 exactly, traces included; ~8 MB per job.
**Rule (fixed 2026-11-17 17:36 UTC, before launch).** Episodes and labels as in Q9 (slide-out vs. success). Input: both cameras' features at the lift step, flattened, PCA to 32 dimensions fit on the training folds only; L2 logistic regression, C from {0.01, 0.1, 1} by inner cross-validation. Three folds by checkpoint seed (train on two, test on the third). GO for step 2 (re-grasp rule, its own rule before launch) if the mean held-out AUC ≥ 0.75. Otherwise: the grip can't be checked cheaply, and the drop lever becomes training (the grasp itself).
**Result (g62, finished 18:21 UTC):** mean held-out AUC **0.81** (seeds 0.73 / 0.93 / 0.78) → GO by the rule. **Checked before acting, and it does not hold up where it matters.** The folds hold out the checkpoint seed but share scenes, and g59/g62 used the same initial placements for scene seeds 1000 and 2000. Still-belt episodes are near-duplicates across seeds, so the still cell scores 0.99 by recognising the scene. Within the moving cells the probe reaches only 0.72 (back-and-forth 5) and 0.61-0.69 (random 10), and it tracks the true grip position weakly (Spearman 0.25). Per the Q11 note, step 2 (re-grasp trigger) is not run. Lesson for the generator rule: hold out scenes with distinct placements, not checkpoint seeds.

## Q11 (proposed, next). Is the motion gap a data problem or a latency problem?

**Why:** the recipe drops from 89% (still) to 57% (random 10 cm/s). The cost study found motion costs 20-30 points *even at zero latency* (old harness), and every inference-time fix since (aim-ahead, co-motion, grip checks) has failed or been small. LIBERO's demonstrations never show a moving object being grasped, so the policy may simply not know how. If so, the lever is data: a scripted expert that sees the true object state, run on the moving belt, gives unlimited moving-object demos to distill into the policy (privileged-teacher distillation).
**Probe A (~45 min):** recipe 3 seeds at delay 0 vs. delay 2, random 10 cm/s, ≈ 400 episodes per arm. If delay 0 is within a few points of delay 2, latency is not the problem.
**Probe A batch g63 (240 jobs, made by `rt_gate/gen_jobs.py`; smoke through the batch wrapper recorded d = 0, init0 0; starts automatically after g62):** recipe 3 seeds at delay 0, random 10 cm/s and still, scene seeds 1000-4000. The delay-2 random-10 arm is g60's k = 0 (same jobs except `--d`).
**Rule probe A (fixed 2026-11-17 18:13 UTC, before launch).** Success %, belt-collision episodes excluded, paired bootstrap over task files. *Latency share* = random 10 at d0 − at d2. *Motion cost at zero delay* = still d0 − random 10 d0. **Data route GO** (probe B next, then demos for training) if the latency share ≤ +5 and the motion cost at zero delay ≥ 20. **Latency route** (cut delay: smaller head, fewer flow steps) if the latency share ≥ +10. In between, report both and run probe B anyway.
**Result probe A (g63, finished 19:23 UTC):** random 10: delay 0 **52.8** vs. delay 2 56.0 → latency share **−3.1 [−8.3, +2.1]**; never-lifted is the same at both delays (23.2 vs. 23.4%). At zero delay: still 92.6 vs. random 10 52.8 → motion cost **+39.8 [+34.1, +45.4]**. By the rule: **data route GO.** This corrects the Q5 reading: never-lifted closes at 10 cm/s are *not* caused by the 100 ms inference delay.
**Sanity check before acting (LOOP.md §4), batch g64 (120 jobs, fixed 19:28 UTC before launch):** at delay 0 the plan still runs open-loop for 8 steps (400 ms), so probe A removed the inference delay but not the chunk. g64 replans every step (delay 0, E = 1), random 10, same seeds and scenes. If it beats delay 2 / E 8 by ≥ 10, the chunk length is the problem (latency route: shorter chunks), and the data route waits. Otherwise the data route stands. Smoke through the wrapper: one inference per step (162 / 162).
**Result sanity check (g64, finished 20:10 UTC):** replanning every step at zero delay: **53.5** vs. 56.0 (delay 2, 8-step chunks), **−2.4 [−8.6, +3.7]**; never-lifted 26.4%. Neither the inference delay nor the open-loop chunk explains the 10 cm/s failures. **The data route stands.** The policy fails moving grasps even with perfect feedback: it has never been taught them.
**Probe B (~1 h of my time, CPU):** a scripted state-based expert (approach the rim, descend, close, lift, carry to the plate) on the same belt at delay 2. Its success at 10 cm/s is the ceiling for moving-object demos.
**Probe B status (20:34 UTC), development runs, not a pre-registered test.** Two ways to get moving-object demonstrations, both failing so far at 10 cm/s (random belt, task files of scene 1000, ~25-30 scored episodes each):
- scripted expert with the true state: 50% with delay 2 and 8-step chunks (still: ~90%); worse when it replans every step (11%) or adds velocity feed-forward (22-24%). Below the policy's 56%, so it can't teach.
- replaying the policy's own *still-bowl* successes on the moving belt with co-motion (`--ff 1`): 15%, vs. 28% without co-motion. Co-motion halves the hand-bowl path error (1-1.6 vs. 2.7-3.8 cm) but the arm lags belt reversals by ~2 cm, which is enough to miss a rim grasp.
Reading: open-loop or lagging co-motion is not enough on a randomly reversing belt; a moving-object demonstrator needs fast feedback on the grasp itself. Until a demonstrator works, the available moving-object data is the policy's own successes: Q13.
**Rule:** written before launch. Q10's step 2 (re-grasp trigger) is not run even if Q10 passes, unless Q11 closes the data route: its ceiling is the drop rate (6-15%).

## Q12. Fair big-model baseline: SmolVLA at zero latency in the current setup

**Why (LOOP.md scoreboard threat):** the headline "small beats big" compares against SmolVLA at its real Pi latency (30 s), and the only zero-latency SmolVLA number (40% at 5 cm/s) is from the old setup. Q11 showed latency isn't our bottleneck, so the fair question is whether the big model is better *at all* on moving objects when given zero latency. Ceiling: it can't add points, but it protects (or corrects) the main claim.
**Batch g65 (120 jobs, `gen_jobs.py`):** `smolvla_libero`, delay 0, sync, its native 50-step chunk, still / back-and-forth 5 / random 10, scene seeds 1000-4000, 5 episodes. Smoke through the wrapper recorded policy smolvla, d 0, E 50, init0 0.
**Rule (fixed 2026-11-17 20:14 UTC, before launch).** Compare with the recipe on the board setting (delay 2: g60 k = 0 for random 10 and back-and-forth 5; for still, the recipe at delay 0 from g63, which favours neither side's latency). The claim "small beats big even when the big model has zero latency" holds for a cell if recipe − SmolVLA has a 95% interval above 0, and is "tie" if the interval spans 0. If SmolVLA wins any moving cell, README finding 1 and the results page get rewritten to say the win comes from latency only.

## Q13. Self-imitation round 3 at scale, on the moving belt

**Why:** Q11 says the 10 cm/s gap is a skill gap that more data should close, and neither demonstrator works yet (probe B). The recipe was made with two self-imitation rounds on only 600 recorded episodes (383 kept, a few dozen at 10 cm/s). Its own moving successes at 5x the scale are the cheapest real moving-object data. Ceiling: the 30-40 point motion gap; prior evidence: one self-imitation round gave +15 at 5 cm/s.
**Collection g66 (100 jobs, 3000 episodes):** recipe `si2_x4dn3`, random belt, speed drawn per episode from 0 / 5 / 7.5 / 10 / 10, init states 20-49 (evaluation uses 0-19), `--rec` features. Smoke through the batch wrapper recorded ckpt, speed list and init0 20.
**Training:** `selfimit.py --init si2_x4dn3[_s1,_s2].pt --recs r2_x4dn3 --demo_feat rn50x4 --seed 0/1/2 --out si3_x4dn3[_s1,_s2].pt`, other settings as round 2.
**Rule (fixed 2026-11-17 20:36 UTC, before collection).** Evaluate `si3` vs. `si2`, 3 seeds each, delay 2, scene seeds 1000-4000 with `gen_jobs.py`, still / back-and-forth 5 / random 10 (si2 random 10 and back-and-forth 5 = g60 k = 0, still run fresh for both). **Adopt `si3`** if random 10 ≥ +5 with the 95% interval above 0, back-and-forth 5 ≥ 0, and still not worse by more than 3. Otherwise keep `si2` and record that self-imitation has saturated.
**Chained (23:10 UTC):** `g68.sh` waits for the collection, trains the 3 seeds in parallel (training smoke on 300 episodes, 50 iterations: ran and saved), then runs the 480 evaluation jobs (si3 × 3 cells + si2 still, all from `gen_jobs.py`).
**Result (g68, finished 02:23 UTC; 3 seeds, ~410-600 episodes per arm, no failed jobs):** random 10: si3 **49.8** vs. si2 56.0, **−6.2 [−11.7, −1.0]** (all 3 seeds lower: 44/53/53 vs. 56/58/54); back-and-forth 5: 76.7 vs. 70.4, **+6.3 [+3.0, +9.7]** (all 3 seeds higher); still 91.5 vs. 92.2, −0.7. **Not adopted** (check 1 fails). It is a trade, not saturation: more 5 cm/s successes, fewer at 10 cm/s, where never-lifted fell slightly (23.4 → 21.7) but lifted-then-failed rose (20.6 → 28.5). The 10 cm/s successes it imitates (41% of those episodes) seem to teach grips that drop. Next: Q14.
**Result g65 (all 120 jobs, finished 21:55 UTC), NOT VALID as the fair test:** recipe − SmolVLA = +37.7 (random 10), +40.7 (back-and-forth 5), +40.9 (still); SmolVLA at zero latency scored only 51.8% still. **Checked before using it:** SmolVLA's own config has `n_action_steps = 1` (it replans every step; the cost study measured 77% that way). I ran it with 50-step open-loop chunks, which handicaps it. My rule text called 50 its "native" chunk; that was wrong.
**Rerun g67 (fixed 2026-11-17 22:07 UTC, before launch):** same jobs with `--E 1` (replan every step, its native setting), 16 at a time; smoke of 8 parallel jobs passed (no OOM, 280 inferences per 280 steps). Same rule as above.
**Result g67 (finished 00:51 UTC; SmolVLA still 74.4%, matching the cost study's 77% for every-step replanning, so the setting is right):** recipe − SmolVLA = **+24.3 [+13.2, +35.5]** (random 10; SmolVLA 31.6%), **+26.1 [+17.9, +33.7]** (back-and-forth 5; 44.4%), **+18.2 [+12.2, +24.6]** (still; 74.4%). All intervals above 0 → **the claim holds in every cell.** The old caption "the gap is speed, not model quality" was wrong in the current setup; README finding 1 and the results page now say so.

## Q14. Self-imitation round 3 without the 10 cm/s episodes

**Why:** Q13 gained +6.3 at 5 cm/s on all 3 seeds but lost 6.2 at 10 cm/s, where lifted-then-failed rose. If imitating the lucky 10 cm/s successes is what teaches drop-prone grips, dropping them should keep the 5 cm/s gain without the 10 cm/s loss. Ceiling: +6 at 5 cm/s, on the scoreboard. Cost: training only, on the Q13 recordings.
**Batch g69:** `selfimit.py --vmax 7.5` (new flag: drops episodes faster than 7.5 cm/s; previous version kept as `selfimit_v1.py`), otherwise Q13's settings and seeds; 360 evaluation jobs from `gen_jobs.py` (3 cells × 3 seeds × 4 scene seeds); si2 references as in Q13.
**Rule (fixed 2026-11-18 02:24 UTC, before launch).** Adopt `si3v` if back-and-forth 5 ≥ +4 with the interval above 0, random 10 ≥ −2, and still ≥ −3. Otherwise keep `si2`, and self-imitation at speed is closed.
**Result (g69, finished 03:58 UTC, no failed jobs):** back-and-forth 5: si3v **75.4** vs. si2 70.4, **+5.0 [+1.9, +8.2]** (seeds +2 / +8 / +4); random 10: 55.2 vs. 56.0, **−0.8 [−6.8, +5.2]**; still 92.5 vs. 92.2, +0.3. **All three checks pass → `si3v` adopted for LIBERO-Spatial.** Dropping the 10 cm/s episodes kept the 5 cm/s gain and removed the 10 cm/s loss (never-lifted 23.4 → 20.8%). Pi head file built: `handover/part1/x4dn3si3v_pi_full.pt` (same architecture and normalisation as `x4dn3_pi_full.pt`, so chip and CPU timing are unchanged; not yet run on the Pi). **Before recommending it to Part 1:** round 3 used LIBERO-Spatial episodes only, and the Pi recommendation rests on LIBERO-Object too → Q16.

## Q15 (proposed, runs after Q14). Is the simulated belt too harsh?

**Why (found 03:12 UTC from the g61 traces):** the belt moves the bowl by setting its position every step until it is lifted 3 cm. So after the gripper has closed, it keeps pushing a *gripped* bowl sideways: median 8.5 cm of belt travel between close and 3 cm lift at 10 cm/s (4.4 cm at 5 cm/s), in successes and drops alike. A real conveyor can't push an object out of a closed gripper; friction is lost within millimetres of lift. If this is a large part of the 40-point motion gap, the moving-object numbers are pessimistic. That changes how the headline is read, not the comparisons, because all policies share the belt.
**Batch (~1.5 h):** recipe 3 seeds, `--grel 0.06` (the belt lets go once the gripper closes within 6 cm of the bowl: rim grasps sit at 4-4.7 cm), random 10 and back-and-forth 5, scene seeds 1000-4000, `gen_jobs.py`. Reference: g60 k = 0 (same jobs without `--grel`).
**Batch g70 (240 jobs, queued behind g69; smoke through the wrapper recorded grel 0.06).** Note: with `--grel`, `t_lift` is set at a 5 mm rise instead of 3 cm, so the belt-collision exclusion (`t_lift < 30`) can differ; exclusion counts are reported for both arms.
**Rule (fixed 2026-11-18 03:44 UTC, before launch):** a sensitivity row, not a replacement. If `--grel` raises random 10 by ≥ 10, report the harshness in README/results ("moving-object numbers are a lower bound"), and ask the user whether to switch benchmarks (a user decision: it changes every moving number). Otherwise note that the belt rule is not what limits 10 cm/s.

**Result (g70, finished 04:57 UTC, no failed jobs):** recipe with the belt letting go once the gripper closes near the bowl: random 10 **73.9** vs. 56.0, **+17.9 [+13.1, +22.7]** (+12.3 [+8.7, +16.0] counting every episode, since exclusions differ slightly: 194 vs. 189 of 600); back-and-forth 5 77.0 vs. 70.4, +6.5 [+3.7, +9.5]. **Triggers the rule (≥ +10).** `--grel` releases at the close *command*, before the fingers have closed, so it is an upper bound on a friction belt. Between about 12 and 18 of the ~37-point 10 cm/s gap come from the simulated belt pushing a bowl that is already gripped. Reported in README/results as "moving-object numbers are a lower bound". **Switching the benchmark is the user's decision** (it changes every moving number; comparisons between policies stay fair under either rule).

## Q16. LIBERO-Object check for `si3v` before the Pi recommendation

**Why:** `si3v` was trained further on LIBERO-Spatial episodes only; the Part 1 recommendation (`x4dn3`) rests on it also keeping object identity (LIBERO-Object 93 / 78 / 69). Forgetting would show up there.
**Batch g71 (360 jobs, `gen_jobs.py`, g55's settings `--suite libero_object --grel 0.02`):** si3v vs. si2, 3 seeds each, random belt 0 / 5 / 10 cm/s, scene seeds 1000/2000. Smoke through the wrapper recorded suite libero_object, grel 0.02, ckpt si3v. Starts after g70.
**Rule (fixed 2026-11-18 04:03 UTC, before launch):** recommend `x4dn3si3v_pi_full.pt` to Part 1 if every LIBERO-Object cell is ≥ −3 against si2 (pooled seeds). Otherwise `si3v` is the Spatial result only, and the Pi keeps `x4dn3_pi_full.pt`.

**Result (g71, finished 05:53 UTC, no failed jobs):** LIBERO-Object, si3v vs. si2 (≈300 episodes each): still 94.0 vs. 95.7 (−1.7 [−3.7, 0.0]); 5 cm/s 75.0 vs. 72.0 (+3.0 [−1.3, +7.7]); 10 cm/s 73.5 vs. 74.1 (−0.6). Every cell ≥ −3 → **`x4dn3si3v_pi_full.pt` recommended to Part 1** (PART1_HARDWARE.md updated). Copying it to the Pi and a live check are Part 1's (or need the user's go-ahead for Pi access).

## Q17. Self-imitation round 4: a speed curriculum

**Why:** Q13/Q14 show that imitating the policy's own successes helps at speeds where it already succeeds often (5 cm/s: +5), and hurts where it mostly fails (10 cm/s at 41%). That is the expert-iteration pattern: raise the speed only as the policy's success there rises. Round 4 collects with `si3v` and trains on episodes up to 7.5 cm/s again. 7.5 cm/s now sits where 5 cm/s did before (54%), so this tests whether the gain climbs one speed step per round. Ceiling: the 10 cm/s cell via 7.5 cm/s skill. The scoreboard target is 10 cm/s ≥ +5.
**Chain g72.sh (launched 05:31 UTC; starts after g71):** collection `g72c` (100 jobs, 3000 episodes, `si3v`, speeds 0/5/7.5/10/10, init states 20-49, belt seeds 8000-8900; smoke through the wrapper recorded ckpt si3v, speed list, init0 20), training from the `si3v` seeds with `--vmax 7.5`, then 360 evaluation jobs (`gen_jobs.py`) against `si3v` (g69, same scenes).
**Rule (fixed 2026-11-18 05:31 UTC, before launch).** Adopt `si4v` if random 10 ≥ +4 with the 95% interval above 0, or back-and-forth 5 ≥ +4 with the interval above 0, and no cell worse than −3. If neither moves, the curriculum has stalled after one step: stop self-imitation rounds. Belt rule: current (strict) belt, pending the user's Q15 decision.
**Result (g72, finished 09:58 UTC, no failed jobs):** si4v vs. si3v: random 10 51.7 vs. 55.2, **−3.5 [−9.1, +1.8]** (seeds −3 / −1 / −7); back-and-forth 5 78.1 vs. 75.4, **+2.7 [+0.1, +5.4]**; still 94.0 vs. 92.5, +1.5. **Not adopted**: no cell reaches +4, and random 10 is below −3. The curriculum stalled after one step, so **self-imitation rounds stop here**, as pre-registered. `si3v` stays.

## Q18. Policy ranking under the alternative belt rule (for the user's Q15 decision)

**Why:** if the user switches to the belt that lets go of a gripped bowl, the headline comparisons must be re-measured. This batch has the numbers ready either way, and it checks the claim that "comparisons are unaffected by the belt rule".
**Batch g73 (launched 09:58 UTC):** `--grel 0.06`, random 10 and back-and-forth 5, scene seeds 1000-4000. `si3v` (3 seeds, 240 jobs, 32 at a time) and SmolVLA at zero latency with every-step replanning (80 jobs, 16 at a time). Not smoked as a new combination: both settings were smoked separately (g70, g67). Checked from the first logs instead.
**Rule (written 09:58 UTC, at launch; descriptive, nothing is adopted from it):** the ranking claim holds if ours − SmolVLA keeps a 95% interval above 0 in both cells under the release belt. If it doesn't, README finding 1 gets a belt-rule caveat.
**Result (g73, finished 11:48 UTC, no failed jobs):** release belt: ours (si3v) 74.7 vs. SmolVLA 49.3 at 10 cm/s (**+25.4 [+16.1, +35.4]**), 77.4 vs. 49.7 at 5 cm/s (**+27.7 [+17.5, +37.4]**). Standard belt, same scenes: +23.6 and +31.0. **The ranking claim holds under both belt rules**; releasing the bowl helps both policies about equally at 10 cm/s (+19.5 ours, +17.7 SmolVLA). Whichever rule the user picks, the comparisons stand; only absolute moving numbers change.

## Q19. Self-imitation with a grip-quality filter

**Why (improve track; expected value: ceiling +5 at 10 cm/s × P ≈ 0.2 / ~6 GPU h; the best open improve item):** Q13 showed imitating 10 cm/s successes hurts, and Q8 showed slide-outs come from grips off the rim (AUC 0.78 from the true hand-bowl distance). If the harm comes from *lucky* successes with bad grips, keeping only 10 cm/s successes whose grip at the lift sat on the rim should give 10 cm/s data that helps. The filter uses the simulator's true positions only to *select training data*. The policy itself still sees only its cameras.
**Collection g74 (100 jobs, 3000 episodes; first launch through `launch.py`: structure OK, 2 smoke jobs OK, traces and features recorded):** `si3v`, random belt, speeds 0/5/7.5/10/10, init states 20-49, belt seeds 9000-9900, `--trace 1 --rec`.
**Training (after collection):** from the `si3v` seeds, keeping all successes ≤ 7.5 cm/s (as Q14) **plus** 10 cm/s successes whose hand-bowl distance at the lift is 3.6-5.0 cm. Needs a `--keep` list option in `selfimit.py`, to be added between batches.
**Rule (fixed 2026-11-18 11:51 UTC, before launch).** Against `si3v` (g69, same scenes), 3 seeds: adopt if random 10 ≥ +4 with the 95% interval above 0 and no cell below −3. Otherwise the 10 cm/s data route is closed for this project.
**Progress (14:35 UTC):** collection done (100 jobs, no errors); keep list 1540 episodes (still 492, 5 cm/s 388, 7.5 cm/s 358, 10 cm/s rim grips 302; 199 off-rim 10 cm/s successes dropped); 3 seeds trained (kept 1540 each); evaluation g75 launched through `launch.py` (4 smoke jobs OK; differs from g69 only in ckpt).
**Result (g75, finished 15:58 UTC, no failed jobs):** si4q vs. si3v: random 10 53.2 vs. 55.2, **−2.1 [−7.1, +2.9]** (seeds +1 / +3 / −10); back-and-forth 5 74.1 vs. 75.4, −1.3; still 94.6 vs. 92.5, +2.2 [+0.1, +4.4]. **Not adopted** (random 10 needed ≥ +4). Filtering 10 cm/s successes by grip quality did not make them useful. As pre-registered, **the 10 cm/s data route is closed for this project.** `si3v` stays.

## Q20. Camera robustness of the adopted head (deliver track)

**Why:** the Pi recommendation rests on the head being robust to camera noise (and possibly blur, Q1). `si3v` changed the head, and only clean and LIBERO-Object numbers were checked (Q14, Q16). The presentation's "robust student" figure also still shows `si2`. This needs no user decision and protects a deliverable.
**Batch g76 (480 jobs, `gen_jobs.py`, through `launch.py`, launched 16:32 UTC, 4 smoke jobs OK):** `si3v` and `si2` fresh, 3 seeds each, 2% pixel noise and 1.5 px blur, still and random 5 cm/s, scene seeds 1000/2000.
**Rule (fixed 2026-11-18 16:31 UTC, before launch):** `si3v` keeps the recommendation if every noise / blur cell is ≥ −3 against `si2`. Otherwise the Pi recommendation gets a caveat ("for a noisy camera, use the previous head") until Q1 measures the real camera.
**Result (g76, finished 18:23 UTC, no failed jobs):** si3v vs. si2, 3 seeds each, scene seeds 1000/2000: 2% noise still 90.3 vs. 89.3 (+1.0), random 5 75.9 vs. 73.2 (+2.7); **1.5 px blur still 63.4 vs. 69.2 (−5.8 [−11.7, 0.0])**, random 5 52.0 vs. 54.9 (−3.0 [−8.4, +2.6]). Blur still is below −3 → **caveat**: `x4dn3si3v_pi_full.pt` is recommended for a clean or noisy camera; for a blurry camera keep `x4dn3_pi_full.pt` until Q1 measures the real one. Checked per seed: the blur loss is almost all seed 0 (still 57 vs. 71, random 5 49 vs. 60); seeds 1 and 2 are within ±3. The Pi file was built from seed 0. Building it from seed 1 instead would be choosing a seed on this same test, so it is noted, not done.

## Q21. Learning from the true reward: a residual trained with evolution strategies (new method family)

**Why:** every improve item since Q13 was a self-imitation variant, which learns only from successes; at 10 cm/s more than half the episodes fail and teach nothing. This is the cheapest probe of the root-cause hypothesis "optimising the actual task reward at the board's delay fixes 10 cm/s grasps", before building full RL fine-tuning of the flow policy (DPPO / ReinFlow-style). Related: residual RL on a frozen BC policy (ResiP, Ankile et al. 2024; Policy Decorator 2024).
**Method:** linear residual r = Θ·φ on x/y/z/gripper of every chunk (normalised units), φ = the policy's own 2×32 keypoints now, 10×(now − previous frame), robot state, bias (265 inputs, 1060 parameters; zero Θ reproduces the base exactly, checked on a g69 job). Evolution strategies: 24 antithetic pairs per iteration with common random numbers (same task / belt seed / placement for + and −), 6 episodes each, σ = 0.01, Adam lr 0.02, 25 iterations, random 10 cm/s, delay 2, frozen `si3v` seed 0, training placements 20-49 only (`rt_gate/es_resid.py`, `rt_eval_exp.py --resid`). Smoke: one iteration with 2 pairs ran end to end.
**Rule (fixed 2026-11-19 05:29 UTC, before launch).** Held-out evaluation of the final Θ on the g69 jobs for seed 0 (scene seeds 1000-4000, 3 cells, ~140-200 episodes per cell) against `si3v` seed 0 (g69 s0 files). **Signal** if random 10 ≥ +6 with the 95% interval above 0 and still ≥ −3 → next: full RL fine-tuning of the flow head (and residuals for seeds 1-2). Otherwise the true-reward residual can't fix 10 cm/s, and the next family is a new action representation (object-relative targets with a fast servo).

**Result (stopped 07:07 UTC after 5 of 25 iterations; diverging):** mean training success per iteration 0.33 → 0.29 → 0.23 → 0.08 → 0.10 while |Θ| grew 0.65 → 1.74. The step was too large: Adam moves every one of the 1060 weights by ~lr = 0.02 per step, so the residual saturates at its ±0.5 clip within a few iterations. Stopped through a stop-file guard in `rt_run_exp.sh` (no kill). **Not a test of the hypothesis** (a broken run, not a null). Q23 (full RL, smaller steps, trust region) tests the RL family instead; a fixed ES rerun (lr 0.002, centred-rank fitness) only if Q23 needs a fallback.

## Q22. Theory: why grasps fail with speed (CPU only, on the g61 traces)

**Question:** can a no-training model, built only from still-belt measurements, predict how capture (lifting the bowl) falls with belt speed? If it can, it explains the limit and says what must change (a shorter open-loop grasp, or tracking).
**Measured (g61, recipe):** the fingers take 8 steps (0.4 s) to close, at every speed. The hand barely follows the bowl while closing (tracking fraction 0.12 / 0.17 / 0.02 at 0 / 5 / 10 cm/s). The bowl slides 1.8 cm relative to the hand during closing at 10 cm/s. But that slip alone does not predict success (success by slip bin is non-monotone, 51-81%).
**Model:** the grasp is open-loop in the bowl's frame for T seconds, so the hand-bowl offset at the close = a still-belt offset (empirical, 294 episodes) + v·T in a random belt direction. Capture iff the shifted offset lands where still grasps were captured (nearest-neighbour on the still offsets).
**Draft result (exploratory, not a pre-registered test):** measured lift rates 91% (5 cm/s) and 77% (10 cm/s) correspond to T ≈ 0.38 s and T ≈ 0.26 s. That is the same order as the 0.4 s finger-closing time, and independent of inference latency, which fits Q11 (zero latency changes nothing). A single T does not fit both speeds, so the model is incomplete (partial tracking, or the capture window is not a fixed shape). **Implication:** at 10 cm/s the bowl moves 2.5-4 cm during a ~0.3-0.4 s open-loop grasp, which is about the rim's capture width. Fixes must shorten the open-loop part (faster closing, or closing triggered by contact) or make the policy track during closing. Self-imitation can't add tracking it never shows. That is consistent with Q13-Q19.

## Q23. Full RL fine-tuning of the flow head with the true reward (the real test of the RL family)

**Why:** Q21's linear residual is a cheap probe; a null there would not refute RL on the whole policy, which can learn tracking during the close (the mechanism Q22 points to). Related: DPPO (Ren et al. 2024) and ReinFlow (2025) fine-tune diffusion / flow policies with policy gradients. New here: at the board's real delay, with the result deployable on the Pi unchanged (same head size).
**Method (`rt_gate/rl_flow.py`; rollouts via `rt_eval_exp.py --rlrec`):** each decision keeps the flow's start noise; the executed chunk = deterministic flow output + Gaussian exploration (σ = 0.1, normalised). REINFORCE with a per-task baseline on the log-likelihood of the executed steps (gradient through the 4 flow steps), Adam lr 3e-6, trust-region penalty (λ = 10) to the previous policy's output. 48 workers × 5 episodes per iteration at random 5 / 10 / 10 cm/s, training placements 20-49, 20 iterations, from `si3v` seed 0. Smoke: 1 iteration × 4 workers ran end to end (129 decisions updated).
**Rule (fixed 2026-11-19 06:36 UTC, before launch).** Held-out evaluation of the final head as in Q21 (g69 seed-0 jobs, 3 cells) against `si3v` seed 0: **GO** (3 seeds, then the Pi file) if random 10 ≥ +6 with the 95% interval above 0 and no cell below −3. **Collapse guard (added 07:07 UTC, before Q23 starts):** if batch success falls more than 10 points below iteration 0 on two iterations in a row, the run is stopped (`STOP_RL`) and restarted with half the learning rate, once. Otherwise the RL family is closed at this budget; the next family is a new action representation (object-relative targets with a fast servo, or contact-triggered closing as Q22 suggests).
**Run 1 (07:22-08:57 UTC): collapse rule triggered.** Batch success by iteration: 0.50, 0.59, 0.61, 0.50, **0.37, 0.26** (≈170 episodes each). The last two are more than 10 points below iteration 0, so the run was stopped (`STOP_RL`). As pre-registered, it restarts once with half the learning rate (1.5e-6; `RL_LR`), output `es/q23b`, as soon as run 1's last jobs exit. If run 2 also collapses, the RL family is closed at this budget.

**Held-out check of the best RL checkpoint (g80, finished 14:35 UTC; seed 0, ~140-200 episodes per cell):** `rl_q23b_it003` vs. `si3v` seed 0: random 10 −3.7 [−13.8, +5.6], back-and-forth 5 −2.7, still −1.5. The early batch rise (0.64) was noise. **RL is closed for this project**; no early-stopped variant.

## Q24. Theory test: does a faster gripper fix 10 cm/s? (new family: hardware/design lever, predicted by Q22)

**Why:** Q22's model says capture at speed is limited by an open-loop grasp of ~0.3-0.4 s, of which finger closing alone is 0.4 s (8 steps). If that's right, a faster gripper should raise 10 cm/s with the policy unchanged. That would make the project's point sharper: *the speed that matters is the gripper's, not the network's.* It is a falsifiable prediction, not a tuning knob.
**Setup:** `rt_eval_exp.py --gspeed k` scales robosuite's Panda gripper ramp (checked: closing takes 8 / 5 / 4 steps at k = 1 / 2 / 4). Batch g78 (360 jobs, `gen_jobs.py`, `launch.py --exp`): `si3v` 3 seeds, k = 4 at random 10 and still, k = 2 at random 10, scene seeds 1000-4000; reference k = 1 = g69 (same jobs). The policy was trained with the normal gripper.
**Rule (fixed 2026-11-19 10:00 UTC, before launch).** The gripper-speed lever is confirmed if k = 4 gives random 10 ≥ +8 over g69 with the 95% interval above 0 and still ≥ −3 (k = 2 reported as the dose-response point). Confirmed → it goes into the presentation as a design result, and Part 1 is told the gripper's closing time is a first-order spec. Not confirmed → Q22's open-loop-closing account is wrong or incomplete, and is reported as such.
**Result so far (12:55 UTC; the 4× cells are complete or nearly so):** 4× gripper at random 10: **48.9 vs. 55.2 (−6.3)**, never-lifted up 20.8 → 23.1%; still 94.3 vs. 92.9 (102 of 120 files). **The prediction fails:** a faster gripper does not help at 10 cm/s with the policy unchanged; it hurts. Analysis: the policy was trained with an 8-step close and appears to time its close command around that delay. Closing twice as fast then closes before the fingers are around the rim. So Q22's "open-loop time" is partly *learned timing*, not just a physical limit. The model as written is wrong. A faster gripper would need retraining with that gripper to test the physical claim. Formal scoring when g78 finishes (2× point pending).
**Final (g78 finished 14:02 UTC, 360 jobs, no failures):** random 10: 4× **−6.3 [−11.6, −0.9]**, 2× −4.7 [−10.2, +0.7]; still 4× +1.3 [−0.5, +3.3]. Not confirmed, as above. Dose-response: the faster the swap, the worse, which is consistent with learned close timing. Q26 retrains for the fast gripper.

## Q25. Pi-in-the-loop check of the new head (deliver track; default stated 05:12 UTC, no objection by 12:00)

**What was done on the Pi (no installs, no deletions):** copied `x4dn3si3v_pi_full.pt` into `~/llm_cost/vla_rt/`; started the existing `npu_server.py x4dn3` and `pi_policy_server.py x4dn3si3v_pi_full.pt`, both with a 3 h self-stop (`NPU_SERVER_HOURS` / `PI_SERVER_HOURS`); the SSH tunnel runs `sleep 10800` so it closes by itself. The Pi was idle (load 0).
**Batch g79 (40 jobs, launched 12:02 UTC via `launch.py`, 1 smoke job OK, identical to g45 except the head the Pi serves):** still and random 5 cm/s, clean and 2% noise, scene seed 1000, 5 episodes, real Pi timing (`--dauto`).
**Rule (descriptive, fixed at launch):** report median and p99 decision time and success per cell next to g45 (old head on the Pi). The Pi recommendation stands if the decision time matches (±5 ms) and no cell drops by more than 15 points (n = 50 per cell, so only a large drop is meaningful).
**Scope note (12:24 UTC):** with GS11's CPUs shared by Q23 and Q24, each Pi job takes ~8 min, so in the servers' 3 h only the ~20 clean jobs (still, random 5) will finish. The noise jobs will fail once the servers stop by themselves; they are not rerun unless needed. Clean cells are the equivalence check that matters.
**Run 2 (half lr), stopped 12:55 UTC by the collapse rule:** batch success 0.50, 0.58, 0.62, **0.64**, 0.51, 0.48, 0.43, 0.44, 0.42, 0.37, 0.42, **0.36, 0.33** (iterations 11-12 both > 10 below iteration 0). Same task / seed draws as run 1, so iteration by iteration it ran higher than run 1 early (0.64 vs. 0.50 at it 3) and then declined. **Decision: the RL family is closed at this budget (2 of 2 runs collapse).** Analysis before closing: an early rise and a later decline is the classic sign of a high-variance policy gradient with sparse 0/1 reward drifting the whole 12M-parameter head (the trust region didn't stop it). **One exploratory check** (not pre-registered as a decision): held-out evaluation of the checkpoint that produced the best batch (`rl_q23b_it003`, g80, after Q24). If it beats `si3v` at 10 cm/s, an early-stopped variant is worth one more run; if not, the early rise was noise.

## Q26. Co-design: retrain the policy for a faster gripper (the proper test of Q22's physical claim)

**Why:** Q24 showed that swapping in a faster gripper *without* retraining hurts, because the policy's close timing is learned around the slow gripper. Whether a faster gripper helps *physically* needs a policy trained with it. If yes, the project gets a design result: on moving objects, the gripper's closing time matters more than the network's speed (hardware-policy co-design). New family (design lever + retraining), principled by Q22.
**Plan (chained, launched 13:31 UTC):** collection g81 (`si3v` with `--gspeed 4`, random belt 0/5/7.5/10/10, init states 20-49, 3000 episodes, `--rec`; 2 smoke jobs OK; starts after g80), then self-imitation exactly as Q14 (`--vmax 7.5`, from the `si3v` seeds) → `si3g4`, then evaluation g82 (360 jobs, `--gspeed 4`, scene seeds 1000-4000).
**Rule (fixed 2026-11-19 13:31 UTC, before launch).** Compare `si3g4` with a 4× gripper against `si3v` with the normal gripper (g69). **Co-design GO** if random 10 ≥ +6 with the 95% interval above 0, and back-and-forth 5 and still ≥ −3. Also reported: `si3g4`@4× vs. `si3v`@4× (g78), the effect of retraining alone. NO-GO → the closing time is not the limit even with a matched policy, and Q22's model is rejected.
**Result (clean cells, 14:34 UTC; 20 jobs, ≈45 episodes per cell):** new head on the Pi: still 95.9%, random 5 78.6%; decision time median 35.5 / 35.0 ms, p99 45.5 / 44.6 ms. Old head on the same jobs (g45): 98.0% / 81.0%, 34.0 / 34.4 ms. **Passes** (time within ±5 ms; no cell down more than 15). The new head runs on the Pi at the same speed. Its 5 cm/s gain is not visible at this sample size (n ≈ 45). The noise jobs are not run (the servers self-stop at ~15:00).
**Shutdown (16:35 UTC):** the servers did not stop at 3 h as I expected. `pi_policy_server` keeps serving a connected client, and when `npu_server` hit its limit mid-session the policy server blocked and the current job (noise, still, task 5) hung from 14:58. I stopped both Pi servers (`pkill`, my processes only) and the hung local job. The remaining noise jobs fail fast (no tunnel). Result: clean cells complete (above), noise cells partial (5 of 20 jobs), not used. Lesson for the next Pi run: give the NPU server a longer limit than the policy server, and give the client socket a timeout.
**Result (g82, finished 18:42 UTC, 360 jobs, no failures):** `si3g4` with the 4× gripper vs. `si3v` with the normal gripper: random 10 **48.9 vs. 55.2, −6.3 [−11.6, −0.9]**; back-and-forth 5 71.3 vs. 75.4, −4.1 [−7.5, −0.6]; still 93.6 vs. 92.5, +1.2. Retraining alone (vs. `si3v` with the 4× gripper): 0.0 at 10 cm/s, −0.2 still. **NO-GO: Q22's open-loop-closing model is rejected.** A faster gripper is worse on moving bowls even with a policy trained for it (one self-imitation round). Reading: faster closing does not buy capture. If anything, the fast close strikes or pushes the moving rim; the slow close lets the fingers settle. So the 10 cm/s limit is not the closing time.

## Q27. The headline speed curve under the release belt (measurement)

**Why:** the simulated belt inflates the moving-object gap by 12-18 points (Q15). The presentation's speed curve should exist under both belt rules so the claims hold whichever the user picks. Q18 gave 5 and 10 cm/s; this adds 2.5 / 5 / 7.5 cm/s.
**Batches (launched 19:15 / 19:20 UTC via `launch.py`, smokes OK):** g83a `si3v` 3 seeds, `--grel 0.06`, random 2.5 / 5 / 7.5, scene seeds 1000-4000 (360 jobs, 32 at a time); g83b SmolVLA at zero latency, every-step replanning, same cells (120 jobs, 16 at a time).
**Rule (descriptive, fixed 2026-11-19 19:20 UTC):** report both curves. The ranking claim holds at a speed if ours − SmolVLA has a 95% interval above 0.

**Result (g83a / g83b, finished 21:11 / 22:30 UTC, no failures):** release belt, ours (si3v, 3 seeds) vs. SmolVLA zero latency: 2.5 cm/s 82.7 vs. 59.4 (**+23.3 [+15.8, +30.8]**), 5 cm/s 78.7 vs. 50.9 (**+27.9 [+19.4, +36.0]**), 7.5 cm/s 71.8 vs. 48.0 (**+23.7 [+16.9, +30.8]**), 10 cm/s (Q18) 74.7 vs. 49.3 (**+25.4**). Every interval above 0 → **the ranking claim holds at every speed under the release belt.** Under that belt our policy loses only 10-20 points from still (92%) to 2.5-10 cm/s, flat beyond 5 cm/s. Figure: `figures/belt_curve.png`.

## Q28. Proper RL: PPO with a value baseline and potential-based shaping (replaces the weak Q23 attempt)

**Why:** Q23 used plain REINFORCE with a 0/1 reward and no value function, the weakest form of RL, and collapsed. Closing the RL family on that basis was premature (user review 2026-11-19). The standard strong form is PPO with a learned value baseline, clipped updates and a dense *potential-based* shaping reward (Ng et al. 1999; it leaves the optimal policy unchanged): Φ = −(hand-bowl distance) + lift height, on top of the success reward. Every few iterations it is evaluated on a fixed held-out probe (LOOP.md rule).
**Setup:** σ = 0.1 exploration; PPO clip 0.2, 4 epochs, policy lr 1e-6, value lr 1e-3; γ = 0.99, GAE λ = 0.95; shaping weights W_D = 10 per m, W_L = 20 per m of lift (capped at 5 cm); 40 workers × 5 episodes per iteration at random 5 / 10 / 10 cm/s, placements 28-45; 20 iterations, from `si3v` seed 0. Probe: 8 fixed jobs (placements 20-27, fixed belt seeds, 10 cm/s, 40 episodes, no exploration) every 3 iterations; the starting policy scores 0.425 on it, and it reproduced exactly across two runs. Smoke: one iteration ran end to end, with transitions built and an update applied. (The first smoke found a stale `STOP_RL` file blocking workers, now removed.) Chained to start when g83a finishes.
**Rule (fixed 2026-11-19 19:58 UTC, before launch).**
- Collapse guard: if the probe is ≥ 15 points below 0.425 on two probes in a row, stop (`STOP_PPO`).
- Selection: the checkpoint with the best probe score. The probe placements (20-27) are disjoint from the evaluation scenes.
- Decision: held-out evaluation of that checkpoint on the g69 seed-0 jobs (scene seeds 1000-4000, 3 cells) against `si3v` seed 0. **GO** (3 seeds, Pi file) if random 10 ≥ +6 with the 95% interval above 0 and no cell below −3.
- Otherwise RL is closed with a proper attempt behind it.
**Mid-run check (2026-11-19 23:26 UTC, iteration 8 of 20):** probe 0.425 at iterations 0, 3, 6, the same success count with different episodes, so the policy is changing. But the weights moved only 0.06% (relative) in 6 iterations: at lr 1e-6 the run is probably too timid to change behaviour in 20 iterations. **Pre-stated follow-up (written before the final evaluation):** if Q28 ends with the probe within ±5 of 0.425 and the held-out evaluation is null, run Q28b once with policy lr 1e-5 (10×), same collapse guard and probe, before closing RL. A null at a step size that barely moves the weights would not be a test.
**Q28b started early (2026-11-19 23:57 UTC):** the probe is still 0.425 at iteration 9 (4 probes), so the pre-stated follow-up is very likely. I started it now on the spare CPUs instead of waiting 2 h. 24 workers, policy lr 1e-5, otherwise identical (same probe, same collapse guard, same held-out decision rule, same task / seed sequence). If Q28 itself turns out positive, Q28b is still reported as the step-size check.
**Tie rule (fixed 2026-11-20 01:59 UTC, before the iteration-18 probe):** if several checkpoints share the best probe score, the latest one is evaluated. It is the most trained, and the choice uses no held-out information. Probes so far: Q28 0.425 (it 0-9), 0.475 (it 12, 15); Q28b 0.425 (it 0), 0.475 (it 3).
**Decision (g84, finished 03:26 UTC, no failures; `ppo_q28_it015` vs. `si3v` seed 0, scene seeds 1000-4000):** random 10 **58.4 vs. 54.4, +4.0 [−4.1, +11.9]** (n 137); back-and-forth 5 −0.8 [−5.1, +3.3]; still +0.5. **Not GO by the rule** (needs ≥ +6 with the interval above 0). It is the first RL result pointing the right way, with no cost elsewhere, but one seed and n ≈ 140 cannot resolve +4.
**Replication on fresh episodes (fixed 2026-11-20 03:27 UTC, before running; decided on the new data only):** g85, the same checkpoint vs. `si3v` seed 0 at random 10, new belt seeds 5000-8000 on the evaluation placements (init0 0 / 5 / 10 / 15; training used 20-45), 10 episodes per task (≈ 280 scored per arm). **Confirmed** if PPO − base ≥ +4 with the 95% interval above 0. Confirmed → PPO for seeds 1-2 and a 3-seed evaluation; not confirmed → Q28 is a null at this budget (Q28b still decides the step-size question).
**Replication (g85, finished 04:46 UTC, no failures):** PPO 49.6 vs. base 55.7 at random 10 on fresh belt seeds (282 episodes each): **−6.0 [−13.9, +1.4]**. **Not confirmed:** the +4.0 was noise. Q28 is a null at this budget. A properly built PPO (value baseline, clipped updates, potential-based shaping, held-out probe) does not improve 10 cm/s over 20 iterations at lr 1e-6. Q28b (10× lr) is the last RL check.
**Q28b decision (g86, finished 05:48 UTC, no failures; `ppo_q28b_it012` = best probe 0.525):** random 10 58.1 vs. 54.4, **+3.7 [−5.7, +13.0]**; back-and-forth 5 −2.2; still −1.0. **Not GO.** Both PPO runs land at about +4 on this held-out set, while Q28's fresh-episode replication was −6.0. For symmetric treatment, the same replication runs for Q28b (g87, identical jobs with this checkpoint; fixed 2026-11-20 05:48 UTC; confirmed only if ≥ +4 with the 95% interval above 0). Not confirmed → **RL closed for this project** after a proper attempt (value baseline, clipping, shaping, held-out probe, two step sizes).
**Q28b replication (g87, finished 06:37 UTC, no failures):** PPO (10× lr) 55.8 vs. base 55.7 at random 10 on fresh belt seeds (283 episodes each): **+0.2 [−7.4, +7.6]**. Not confirmed. **RL is closed for this project.** PPO with a value baseline, clipped updates, potential-based shaping and a fixed held-out probe, at two step sizes, does not improve 10 cm/s over 20 iterations (≈ 3000 episodes each). The +4 seen on the first held-out set twice did not replicate on fresh episodes either time. That set happened to favour the PPO checkpoints, which is a reminder to always replicate a borderline result.

## Q29. SmolVLA with its vision encoder on the Hailo-8L, like ours (user request 2026-11-20)

**Why:** our policy runs its encoder on the NPU; SmolVLA was timed with everything on the Pi CPU (30.3 s: vision 9.2 s, the rest 21.1 s). Same hardware treatment for both is the fair comparison.
**Done so far:** SmolVLA's vision tower is SigLIP ViT-B/16 at 512 px (86.4M), plus a pixel-shuffle connector (11.8M). Its own code builds position ids with bucketize/ScatterND for variable image sizes, which the Hailo parser rejects. I re-implemented it statically for a full 512×512 image: patch conv, the exact position term SmolVLM adds (taken from the module itself), 12 encoder layers with eager attention, post-LN. Max difference to the original 7e-5. The connector stays on the CPU (my conv rewrite of the pixel shuffle did not match the token order). DFC 3.34: parse OK; optimization (level 1) and compile running (`/SSD/dl_imp_vla/dfc3/compile_cvit.log`).
**Rule (descriptive, fixed 2026-11-20 07:17 UTC):**
- Measure on the Pi: Hailo ms per frame (two cameras), the CPU connector, and the rest of SmolVLA as measured (21.1 s, FP32 PyTorch).
- Re-run SmolVLA in simulation at that total latency (delay = latency / 50 ms) at 0 / 2.5 / 5 cm/s, the cells of the original speed figure.
- Report next to ours on the Pi. Prediction, from the earlier breakdown: ~21 s per decision instead of 30 s, which is still fully stale (anything past ~2 s is), so moving-object success stays near the 2-4% floor. Only a much faster language/action part on the CPU would change that; that part is reported as the remaining gap.

**Q29 progress (07:58 UTC):** optimization (level 1, 128 calibration frames) took 29 min, but the 8-bit emulator output is poor: cosine **0.36** to the float model (err/var 1.7). An 8-bit ViT needs more than the default recipe on this compiler (16-bit LayerNorm/softmax, a higher level). The compile then stopped on a missing `USER` variable, now fixed. **For the timing the user asked for, the quantized graph is enough** (chip time does not depend on accuracy), so the HEF is compiling from it. In simulation SmolVLA keeps its float encoder at the measured total latency. That favours SmolVLA, since a deployed 8-bit encoder at cosine 0.36 would be worse.

## Q30. Measure recent baselines in our own harness (user request 2026-11-20)

**Why:** citing is not comparing. Every recent baseline with released code or a reproducible method gets run on our scenes, belt rules, delays and Pi timing.
**Selected (2026-11-20 07:20 UTC), by availability:**
- **MINERVA** ([2609.03715](https://arxiv.org/pdf/2609.03715), 0.54M parameters, 95.75% on static LIBERO, LeRobot fork, LIBERO-Spatial checkpoint public): the smallest published policy; tests whether "even smaller" also wins on moving objects and on the Pi.
- **TurboVLA** ([2607.27205](https://huggingface.co/papers/2607.27205), 0.2B, 97.7% LIBERO, 31 ms on an RTX 4090; code and LIBERO-Spatial weights public): the strongest compact VLA; its Pi latency is unknown.
- **VLASH** ([2512.01031](https://arxiv.org/html/2512.01031v1), MIT; condition on the robot state rolled forward through the already-issued actions): an execution / fine-tuning method for asynchronous VLAs. Applied to ours (and SmolVLA where feasible).
- **Pace-and-Path Correction** ([2605.11459](https://arxiv.org/pdf/2605.11459), training-free chunk correction for moving objects): applied to ours.
- **Not runnable:** DSDyn-VLA (no code found), Intercepting the Future / SE(3) forecasting (GPU world models, no LIBERO checkpoints). Cited only.
**Harness:** `rt_eval_exp.py --policy remote` sends each observation over a local socket to a baseline server in the baseline's own environment (`baselines/serve_*.py`), so every method runs in exactly our scenes, belt and delays. Each baseline runs at its published settings (MINERVA: temporal ensembling 0.01, one action per step).
**Measured for each:** success at still / 5 / 10 cm/s on both belt rules (scene seeds 1000-4000), latency on the Pi CPU (and Hailo where its encoder compiles), parameters. Rules per item before launch.

**MINERVA in our harness (Q30a):** server `baselines/serve_minerva.py` in its own Python 3.12 environment; 545,048 parameters (matches the paper's 0.54M); smoke 4 / 4 on still bowls (tasks 0-1). Batch g88 (240 jobs): its published execution (replan every step, temporal ensembling 0.01) at **delay 2 asynchronous (the board setting ours is measured at)** and at **delay 0 synchronous (its paper's setting)**, still / back-and-forth 5 / random 10, scene seeds 1000-4000, 16 servers.
**Rule (descriptive, fixed 2026-11-20 08:30 UTC):** compare with ours (`si3v`, delay 2) on the same jobs: 3 seeds pooled and seed 0 alone (MINERVA released one seed). "Ours beats MINERVA" in a cell if the 95% interval is above 0, "MINERVA beats ours" if below; otherwise tie. Its Pi CPU time is measured separately.

**TurboVLA in our harness (Q30b):** official LIBERO checkpoint (216.1M parameters: DINOv3 ViT-B/16 85.7M, BERT 109.7M, fusion 14.2M, action head 5.3M; chunk 12). DINOv3 weights are gated on HF, so the backbone *architecture* was rebuilt locally and every weight comes from the TurboVLA checkpoint (strict load, no missing or unexpected keys). Image orientation checked on still bowls: LeRobot's frames as-is 4 / 4, rotated 0 / 4. Server `baselines/serve_turbovla.py` (GPU, bf16). Batch g89 (240 jobs, 16 servers): its published execution (synchronous, all 12 actions, delay 0) and the board setting (asynchronous, delay 2, 8 actions), same cells as MINERVA.
**Rule (descriptive, fixed 2026-11-20 09:11 UTC):** same comparison as MINERVA. TurboVLA's Pi time is measured separately. At delay 2 it is given our board's latency, which favours it: a 216M model will not decide in 100 ms on the Pi.
**MINERVA result (g88, finished 11:05 UTC, 240 jobs, no failures):** ours (si3v) − MINERVA, 3 seeds pooled; seed 0 alone agrees within 1 point.

| Setting | Still | 5 cm/s back-and-forth | 10 cm/s random |
|---|---|---|---|
| Board delay 2, async | +2.5 [−0.1, +5.7] (89.9 vs. 92.5) | **+21.9 [+14.2, +29.9]** (53.5 vs. 75.4) | **+13.6 [+5.4, +21.7]** (41.6 vs. 55.2) |
| Its paper's setting, delay 0, sync | +1.5 [−1.3, +5.0] (91.0) | **+16.5 [+9.2, +24.0]** (58.9) | **+15.9 [+7.7, +24.5]** (39.3) |

**Reading:** MINERVA (0.54M) matches us on still bowls (a tie), as its paper's static LIBERO result predicts. On moving objects ours wins by 13-22 points even when MINERVA gets zero latency. "Small enough for static LIBERO" is not enough for moving objects. Our extra capacity (a pretrained, distilled encoder plus self-imitation at speed) is what pays there.
**TurboVLA result at equal latency (g89, finished 11:09 UTC, 240 jobs, no failures):** ours − TurboVLA, 3 seeds pooled: delay 2: still +3.0 [−0.2, +6.5], 5 cm/s −2.4 [−8.7, +4.2], 10 cm/s −5.2 [−15.2, +4.0]; delay 0 (its paper's setting): +2.5, −2.3, −4.1 (all intervals span 0). **A tie at equal latency.** TurboVLA (216M) is as good as ours (21.5M) when both get the same 100 ms.
**TurboVLA on the Pi, measured (2026-11-20 11:13 UTC):** its per-decision graph (vision, fusion and action head; the BERT text features are computed once per task and excluded) exported to ONNX and run with the Pi's existing onnxruntime, 4 threads: **1180 ms per decision** (median of 5; min 1177, max 1191). Nothing was installed; the file is in `~/llm_cost/q30_timing/` on the Pi. At its real Pi latency that is a 24-step delay. Batch g90 (240 jobs): TurboVLA at delay 24, asynchronous and synchronous (each policy gets its better mode), same cells.
**Rule (descriptive, fixed 2026-11-20 11:13 UTC):** same comparison with ours at the board's real delay (2). This is the "fast vs. big at real hardware speed" test against a strong compact VLA.
**MINERVA Pi time:** not measured (its code's tensor-size rounding blocks ONNX and TorchScript export; 8.5 ms per decision on GS11's CPU). It would be fast, but it already loses on moving objects at zero latency, so its Pi time cannot change the comparison.

**Fair deployment of the competitors (critique item 1, 2026-11-20 12:11 UTC):**
- **SmolVLA's ViT on the Hailo-8L:** the 512-px / 1024-token graph does not map on this chip with DFC 3.34 (format conversion of 1024 tokens fails, after two rewrites). The same ViT-B/16 at 224 px (196 tokens) compiles into 18 contexts (144 MB HEF) and runs at **8.99 FPS ≈ 111 ms per frame** on the Pi's Hailo-8L (`hailortcli run`). Even at that speed SmolVLA would need ~21.3 s per decision (two frames + its measured 21.1 s CPU language/action part). Moving its vision to the NPU cannot fix its latency; the CPU part is the bottleneck.
- **TurboVLA's CPU part on the Pi:** projection + fusion + action head (everything but the DINOv3 backbone) = **108 ms** (onnxruntime, 4 threads). Its backbone is a ViT-B/16 on 2 × 261 tokens; scaled from the measured ViT-B/16 time (111 ms for 196 tokens), about 150 ms per view on the Hailo. **Estimated fairly deployed TurboVLA ≈ 0.4 s per decision (delay 8 steps)**, vs. 1.18 s CPU-only and our ~35 ms.
- Batch g92 (240 jobs): TurboVLA at delay 8, asynchronous and synchronous. **Rule (descriptive):** the "fast beats big" claim holds against a fairly deployed compact VLA if ours (delay 2) beats TurboVLA (delay 8, better mode per cell) with the 95% interval above 0 on the moving cells; if not, the claim narrows to "10× smaller and ~10× faster at equal success".
- **Critique item 2:** g91 runs our policy *without* self-imitation (`enc_x4dn3_flow`, same encoder and head) in the same cells, so every baseline table can separate our moving-belt training from architecture and speed.
**g90 stopped (12:55 UTC, a harness corner case found by checking a log):** asynchronous execution with TurboVLA's 12-action plan and a 24-step delay never executes anything. Each plan is indexed from its observation time, so by arrival all 12 actions are in the past; the robot holds for the whole episode (acts 0, holds 6000). It also held all 16 TurboVLA servers, which stalled g92. Stopped by PID. Re-queued as g90s, stop-and-think only (the meaningful mode at that delay), after g92. Lesson for LOOP.md: check one finished episode's `acts`/`holds` before leaving a new delay / chunk combination running.
**Critique C2 settled (g91, finished 13:04 UTC, 120 jobs, no failures): our policy *without* self-imitation** (`enc_x4dn3_flow`, same encoder and head, seed 0) at the board delay, vs. ours and each baseline on the same jobs (no-SI minus other):

| Cell | no-SI | vs. ours (si3v) | vs. MINERVA d2 | vs. TurboVLA d2 | vs. SmolVLA zero latency |
|---|---:|---|---|---|---|
| still | 87.0 | −5.5 [−8.6, −2.3] | −2.9 (tie) | −2.5 (tie) | **+12.6** [+6.8, +19.0] |
| 5 cm/s b&f | 65.3 | −10.1 [−16.4, −4.0] | **+11.8** [+4.1, +19.8] | **−12.6** [−21.7, −3.3] | **+20.9** [+12.0, +29.8] |
| 10 cm/s random | 44.2 | −11.0 [−21.8, −0.1] | +2.6 (tie) | **−16.2** [−29.5, −2.6] | +12.6 [−0.2, +25.8] |

**What this changes:** self-imitation on the moving belt is worth +5 / +10 / +11 points.
- **vs. TurboVLA:** at equal latency TurboVLA (216M, pretrained DINOv3, never trained on moving objects) **beats our base policy** on moving objects by 13-16 points. Ours only ties it *because* of the moving-belt training.
- **vs. MINERVA:** half of our moving-object lead over MINERVA is that training (at 10 cm/s the base policy only ties it).
- **vs. SmolVLA:** the lead survives without it (+13 to +21).

The honest claim: on a $100 board, our advantage over a strong compact VLA is speed (decided by g92 / g90s) plus moving-belt training, not a better architecture.
**Critique C12 settled (g93, finished 15:40 UTC, 360 jobs, no failures): the deployed setting (2 flow steps) vs. simulation's 4,** `si3v` 3 seeds, same jobs: still 94.5 vs. 92.5 (+2.0 [−0.1, +4.4]); 5 cm/s 72.9 vs. 75.4 (−2.5 [−5.9, +0.8]); **10 cm/s 48.7 vs. 55.2 (−6.5 [−11.4, −1.6])**. Two flow steps cost 6.5 points at 10 cm/s. **Decision:** deploy with 4 flow steps. That is 44.6 ms per decision on the Pi (measured earlier), still within the 2-step (100 ms) delay all results assume. The flow-step count is a run-time argument of `pi_policy_server.py` (sent by the client), so the Pi file is unchanged. README finding 6 and PART1 updated: the matching deployment is 4 steps at ~45 ms.

**Critique C11, fresh-episode replication (g94, launched 2026-11-20 16:23 UTC):** the 200 evaluation placements were also used to choose the recipe. The headline comparisons are therefore re-run on **new belt seeds 5000-8000** on the same placements (init0 0/5/10/15; training used 20-49, and LIBERO has only 50), moving cells only (5 cm/s back-and-forth, 10 cm/s random). Ours (`si3v` 3 seeds) and MINERVA now (MINERVA servers still up); TurboVLA and SmolVLA follow when g92 frees the TurboVLA servers. Placements cannot be fresh, so this tests over-fitting to belt randomness, not to placements; that limit is reported.
**Rule (fixed 2026-11-20 16:23 UTC):** a ranking claim replicates if the fresh-seed difference has the same sign with its 95% interval above 0. Intervals use a bootstrap that resamples task × placement clusters, so seeds sharing a scene are not counted as independent. Point estimates within ±5 of the original count as consistent.
**Critique C1, main result (g92, finished 17:37 UTC, 240 jobs, no failures): TurboVLA at its fairly deployed latency (~0.4 s, delay 8) vs. ours at delay 2,** ours − TurboVLA:

| Cell | TurboVLA, stop-and-think (its better mode) | TurboVLA, asynchronous |
|---|---|---|
| still | 88.0 vs. 92.5: **+4.5 [+1.0, +8.2]** | 14.0: +78.5 |
| 5 cm/s b&f | 60.2 vs. 75.4: **+15.2 [+5.5, +24.9]** | 13.3: +62.1 |
| 10 cm/s random | 37.5 vs. 55.2: **+17.7 [+7.7, +27.8]** | 4.4: +50.8 |

**By the rule, "fast beats big" holds against a fairly deployed compact VLA:** every cell's interval is above 0 in TurboVLA's better mode.

**Critic step before accepting it:**
- **Asynchronous collapse (14% even on still bowls) is our harness's time-aligned semantics (C20).** With a 12-action plan and delay 8, only 4 actions remain usable, so the async numbers are not used.
- **Latency estimate:** the delay-8 estimate may be pessimistic for TurboVLA. The bytes rule gives ~330 ms (delay 7, C14).
- **Planned before publishing the claim (g95, rule fixed 2026-11-20 17:38 UTC):**
  1. TurboVLA asynchronous with execute-from-start (`--from_start 1`, the other common async semantics);
  2. TurboVLA stop-and-think at delay 7;
  3. ours with execute-from-start (sanity).

  **The claim stands if ours still wins every moving cell (interval above 0) against TurboVLA's best of {stop-and-think d7, from-start async d8}.** Otherwise it narrows to the measured delay.
- **Remaining caveat (C2):** our side includes moving-belt training. At equal latency TurboVLA beats our base policy.
**Critique C10 settled (stock LeRobot eval, finished 18:30 UTC):** `lerobot-eval` with `HuggingFaceVLA/smolvla_libero` on LIBERO-Spatial (10 tasks × 10 episodes, no belt, standard 280-step horizon, LeRobot's own settings): **73.0% success**. Our harness gives it 74.4% on still bowls. **No harness handicap.** This public checkpoint scores ~73% on Spatial under LeRobot's own evaluation; the paper's ~90% does not reproduce with it. Finding 1's zero-latency margins stand; README caveat replaced.
**C11 fresh-seed replication, MINERVA (g94, 19:06 UTC; cluster bootstrap by task × placement, 38 clusters):** 5 cm/s ours − MINERVA **+17.4 [+8.5, +26.5]** (original +21.9); 10 cm/s **+15.8 [+6.1, +25.5]** (original +13.6). **Replicates**: same sign, intervals above 0, point estimates within ±5. TurboVLA (fairly deployed, delay 8, stop-and-think) and SmolVLA (zero latency) on the same fresh seeds are queued as g96, after g95.
**Incident (2026-11-20 19:37 UTC): a NAS write error ("Bad file descriptor") emptied `rt_gate/rt_eval_exp.py` while I added `--paraphrase`.** Running jobs kept going (Python had loaded the file), but every new job in g95 / g90s / g96 would have failed. Stopped the launchers, rebuilt the file from `rt_eval.py` plus the documented patches (scratchpad `rebuild_exp.py`), installed it by copy + `mv`, backup at `/SSD/dl_imp_vla/rt_eval_exp_backup.py`. **Verified by reproducing two finished episodes exactly** (g69 ours 10 cm/s: t 282 / acts 280 ×2; g95 TurboVLA from-start: t 288 / acts 280 ×2). The scripted expert (`--policy expert`, parked Q11 probe) was not restored; its results stay. Remainders requeued as **g98** (231 g95 + 41 g90s jobs), then g96. New checklist line: atomic writes on the NAS.
**Critique C21, language probe (g97, launched 2026-11-20 19:50 UTC, 360 jobs):** is LIBERO-Spatial too easy for VLAs to show their value? Its 10 instructions are fixed, and each task has its own layout, so a policy can identify the task from the image and treat language as a task ID. On still bowls (4 scenes × 10 tasks × 5 episodes = 200 per cell), ours (si3v, delay 2), TurboVLA (delay 2, async) and SmolVLA (zero latency) get three instruction variants: **paraphrase** (hand-written before any run, `baselines/paraphrases_spatial.json`), **swap** (task i gets task i+1's instruction; the env still scores task i) and **blank**. MINERVA embeds a task index, so it cannot take new text and is left out. Originals: ours 92.5, TurboVLA d2 still (g89), SmolVLA 74.4.
**Rule (fixed 2026-11-20 19:50 UTC):**
- A policy **uses language** if swap success is more than 10 points below its original. If it does not, this suite cannot test language for that policy.
- A policy **generalises to new wording** if paraphrase success is within 10 points of its original.
- **Outcomes.** If the VLAs generalise to paraphrases and ours drops by more than 10, the VLAs have a measured advantage we must report, and the headline is scoped to "a fixed instruction set". If ours also holds, language is not a differentiator on this suite, and C21's remaining test is a language-dependent suite (LIBERO-Goal) on the belt.
- Smoke (1 episode each): SmolVLA paraphrase 1/1, swap 0/2. SmolVLA follows the swapped instruction, so it does read the text.
**Critique C21(b), harder LIBERO suites (g99, launched 2026-11-20 19:57 UTC, 400 jobs).** All five policies were trained on the same LeRobot LIBERO data: 40 tasks from 4 suites, 1,693 demos. This includes ours: `train_sp.py` reads every chunk. So our policy is not a Spatial specialist, and the comparison uses equal data.
- **Suites (still objects):** LIBERO-Goal (one scene, 10 goals: language decides the task) and LIBERO-10 (long horizon, 520 steps).
- **Policies:** ours si3v (delay 2); ours without self-imitation; TurboVLA (delay 2, async); MINERVA (its published every-step replanning, delay 0); SmolVLA (delay 0).
- **Sample:** 4 scenes × 10 tasks × 5 episodes = 200 per cell.
- **Smoke (1 episode each, 6 jobs):** horizons 300 / 520 picked up from the env; acts / holds normal; ours succeeded on a Goal and a LIBERO-10 task.

**Rule (fixed 2026-11-20 19:57 UTC):** cluster bootstrap by task × placement.
- **VLAs better.** SmolVLA or TurboVLA beats ours by more than 10 on a suite, with its interval above 0. Then big VLAs have a measured advantage on that kind of task, and the README states it as the cost of being small.
- **No difference.** All policies are within ±10 on both suites. Then LIBERO's harder suites do not separate model size either, so LIBERO cannot show what big VLAs add. The headline is scoped to "a fixed task set", and an off-LIBERO generalisation test (new objects / scenes / instructions, as LIBERO-PRO / LIBERO-Plus do) becomes the open item.
- **Ours better.** Ours ≥ the VLAs. Then the static result extends to language-dependent and long-horizon LIBERO tasks.
**g97 / g99 interim (2026-11-20 20:27 UTC).**
- **Failures, fixed:**
  - Running both batches at once (60 jobs) filled GPU 0. 24 jobs died with CUDA out-of-memory and left no JSON.
  - 13 LIBERO-Goal jobs crashed because the task's target is a fixture (drawer, stove), which has no free joint. Fixed in `rt_eval_exp.py`: on still runs it now tracks any free object, and only the `t_lift` / `dmin` diagnostics change. Verified on Goal task 0 (1/1 success). Installed by atomic `mv`.
  - `rerun_missing.sh` reruns every job without a JSON on GPUs 1-3 once g97 and g99 finish.
- **First language numbers (partial, 105-115 episodes per cell). Reworded instructions:**
  - **ours 42.9%** (original 92.5);
  - **TurboVLA 85.2%** (original 89.5);
  - SmolVLA 26.7% (only 15 episodes).
- Ours drops to 0% on tasks 1, 2, 8 and 9, and stays at 70-100% on 0, 3, 4, 7. Our CLIP-RN50 text embedding of a new wording must land near a different trained instruction. Analysis (which task it executes instead) waits for the full batch.
**g97 / g99 interim 2 (2026-11-20 20:59 UTC).**
- **Servers.** MINERVA servers 9921-9935 hit their 12 h limit, so 15 LIBERO-Goal MINERVA jobs got "connection refused". Restarted them with a 6 h limit. The TurboVLA servers on 9950-9965 expire at ~21:13. `baselines/turbo_respawn.sh` restarts each one on GPUs 1-3 as its port goes down. Failed jobs go to `rerun_missing.sh`.
- **Out-of-memory on GPU 0.** 51 more jobs died. GPU 0 is full; its processes are not visible from this container (shared GPU).

**Swapped instructions (task i gets task i+1's text; the env still scores task i):**

| Policy | Success with swapped text | Reading |
|---|---|---|
| Ours | **7.5%** | follows the instruction: it does the other task |
| TurboVLA | **70%** | 100% on tasks 0 / 2 / 4, 0% on 5-7: it ignores the text where the layout identifies the task |

**Reworded instructions (n = 175-200):**

| Policy | Reworded | Original |
|---|---|---|
| Ours | 40.0% | 92.5% |
| TurboVLA | 86.0% | 89.5% |
| SmolVLA | **8.4%** | 74.4% (n = 95) |

SmolVLA's drop is suspiciously large, so control **g97c** passes the original instructions through `--paraphrase`. Ours and SmolVLA, 2 scenes, launched 20:59 UTC. If the control does not reproduce the no-flag success, the path is broken and SmolVLA's paraphrase / swap numbers are void.
**C21 mechanism + fix probe (2026-11-20 21:38 UTC, `rt_gate/analysis/c21_snap.py`).**
- **Why ours fails on rewordings.** In CLIP-RN50 text space, the 10 Spatial instructions sit at cosine 0.93-0.98 from each other, so the margins between tasks are a few hundredths. A rewording moves the embedding by a similar amount.
  - My rewordings for tasks 1 and 2 land nearest another task (rank 2 / 4). Ours scores 0% on both.
  - Tasks 8 and 9 stay nearest their own instruction, yet ours scores 0-5% on them. So the flow head does not act as a nearest-instruction classifier: it reacts to small continuous shifts of the embedding.
- **Control:** the original instructions passed through the same `--paraphrase` path give **92.2%** (n = 90) vs. 92.5%. The ours drop is real, not a harness bug.
- **Instruction snapping.** Read the instruction once per task with a small text encoder, map it to the nearest of the deployed instructions, and give the policy that instruction. Snap accuracy on my 10 rewordings + 30 held-out rewordings (a fresh agent wrote these blind, three styles):

  | Snapper | Mine | Held-out |
  |---|---|---|
  | CLIP-RN50 (ours) | 8/10 | 24/30 |
  | all-MiniLM-L6 (23M) | 9/10 | 22/30 |
  | **bge-small-en-v1.5 (33M)** | **10/10** | **30/30** |
  | bge-base (109M) | 10/10 | 29/30 |
  | Small chat LMs asked to pick a number, Qwen 0.5B-3B | 1-5/10 | 4-20/30 |

  The chat LMs were worse than embeddings; prompt format possibly at fault, not pursued.
- **What follows:** with a 33M snapper run once per task, ours should get exactly the identity-control condition, i.e. **~92% on reworded instructions vs. TurboVLA 86%**, at no cost to the control loop. **Scope stays closed-set:** snapping maps any request onto a known task, including requests that match none. It needs a rejection threshold and does not add new skills. This is the honest form of the claim: "language once per task with a small encoder; control fast".

**GPU fix (21:38 UTC).** `rt_eval_exp.py` now calls `torch.cuda.set_device(N)` for `--dev cuda:N`. Setting `CUDA_VISIBLE_DEVICES` breaks robosuite's EGL device check. Verified: g69 episode reproduced exactly (dmin 0.000899), SmolVLA on GPU 2 runs. SmolVLA control relaunched as g97c3.
**g97 / g99 interim 3 (2026-11-20 22:13 UTC).**
- **The GPU 0 cause, found.** SmolVLA's config says `device: cuda`, so every SmolVLA job loaded the VLM onto GPU 0 first. `set_device` alone did not fix it (g97c3: 12 of 14 jobs failed again). `SmolP` now loads with `config.device = --dev`; a known episode reproduced exactly (t_ok 74). The identity control is relaunched as g97c4.
- **Language test (n = 25-200 per cell):**

  | Policy | Original | Identity control | Reworded | Swapped | Blank |
  |---|---|---|---|---|---|
  | Ours | 92.5 | 90.0 | 40.0 | 9.1 | **0.0** |
  | TurboVLA | 89.5 | - | 86.0 | 62.4 | **75.6** |
  | SmolVLA | 74.4 | 73 (n = 30) | **7.2** | 1.5 | 0.0 |

  - Ours and SmolVLA cannot act without the text, and both break on rewordings.
  - SmolVLA's path is valid (its identity control gives ~73%), so its 7% is real. A 450M VLM fine-tuned on 40 fixed instructions has lost its wording robustness.
  - TurboVLA works with no instruction at all (76%). On Spatial it mostly reads the task from the scene, and that is why it survives rewording.
  - None of the three shows "language understanding" in the sense large VLAs advertise.
- **LIBERO-10, early (n = 40-45):** ours 82.5, ours without self-imitation 85.0, MINERVA 85.0, TurboVLA 91.1. LIBERO-Goal: ours 95.2, MINERVA 93.7, TurboVLA 86.5, SmolVLA 69.5.
**C21 snapping, harder candidate list (2026-11-20 23:47 UTC).** With all 40 LIBERO instructions as candidates instead of the 10 deployed ones, bge-small maps 38/40 rewordings correctly and bge-base also 38/40. Three of the four errors go to the LIBERO-Goal task "put the bowl on the plate", which belongs to a different scene. Restricting candidates to the deployed task list (10/10 + 30/30) is what a deployment would do, but the 40-way number is the one to quote for a larger task list.

**Interim (23:46 UTC):**
- **LIBERO-10:** ours 80.0 (n = 155), MINERVA 88.6, TurboVLA 79.2, SmolVLA 52.2.
- **LIBERO-Goal:** ours 95.2, MINERVA 94.0, TurboVLA 86.5, SmolVLA 69.5.
- **g95 remainder, TurboVLA stop-and-think at delay 7:** still 90.0 / 5 cm/s 59.0 (n = 200), close to delay 8 (88.0 / 60.2). So the C14 latency-estimate concern does not change C1.
**C1 check verdict, g95 complete (2026-11-21 00:49 UTC).** Ours (si3v, delay 2, 3 seeds, g69) − TurboVLA, paired by scene and task, collision exclusion as in g92, bootstrap over scene × task pairs:

| TurboVLA setting | still | 5 cm/s | 10 cm/s |
|---|---|---|---|
| stop-and-think, delay 8 (g92) | +4.5 [+1.0, +8.2] | +15.2 [+5.5, +24.9] | +17.7 [+7.7, +27.8] |
| **stop-and-think, delay 7 (its best)** | +2.5 [−0.9, +6.3] | **+7.9 [−0.8, +16.7]** | **+15.1 [+4.3, +25.4]** |
| async from-start, delay 8 | +83.5 | +65.3 | +50.1 |

- **By the pre-registered rule the claim narrows.** Against TurboVLA's best setting (delay 7, the bytes-rule estimate of ~330 ms), ours wins at 10 cm/s with the interval above 0. At 5 cm/s it is ahead by 7.9 points, but the interval includes 0.
- **Wording from now on:** "fast beats big at 10 cm/s; at 5 cm/s and on still objects, ours is ahead or tied, depending on whether TurboVLA's Pi latency is ~0.35 s or ~0.4 s".
- **Execute-from-start (C20) also costs ours:** still 78.0% vs. 92.5% time-aligned (n = 200). Time-aligned is right for relative actions. C20 closed.
**C21(b) interim verdict (g99 done, 2026-11-21 01:29 UTC; reruns of the missing cells in g97r).** Ours − X, paired by scene × task cell, bootstrap over cells:

| Suite | vs. no-SI | vs. MINERVA | vs. TurboVLA | vs. SmolVLA |
|---|---|---|---|---|
| LIBERO-Goal | +5.5 [−1.4, +13.1] | −1.1 [−6.7, +5.6] | **+9.1 [+4.8, +13.9]** | **+29.5 [+17.9, +43.2]** |
| LIBERO-10 | +0.0 [−6.3, +6.3] | **−12.1 [−20.0, −4.7]** | +1.0 [−11.8, +13.8] | **+30.9 [+20.6, +41.1]** |

- **Rule outcome:** the "VLAs better" branch does not occur. Neither TurboVLA nor SmolVLA beats ours on either suite. TurboVLA ties on LIBERO-10 and loses on Goal; SmolVLA loses by ~30.
- **The harder LIBERO suites do not reward size.** The best LIBERO-10 policy is the 0.54M MINERVA, 12 points above ours.
- **Before reading that as "our policy is weak at long horizons"**, separate execution from policy: MINERVA ran at zero latency, replanning every step with ensembling. ours ran at delay 2 with 8-step chunks.

**g100 (launched 01:29 UTC, after g97r, 120 jobs).**
- **Jobs:** MINERVA at delay 2 (its board setting) on LIBERO-10; ours at zero latency with 8-step and with 1-step execution.
- **Rule:** if ours at zero latency with 1-step execution is within 5 points of MINERVA at zero latency, the LIBERO-10 gap is execution (replanning frequency), not the policy. Otherwise it is the policy.

**C1 open item started (01:23 UTC):** DINOv3 ViT-B/16 at 256 px (TurboVLA's backbone, 85.7M) is exported for the Hailo.
- The rewritten graph matches the stock model to 2.7e-5.
- Compile running: `/SSD/dl_imp_vla/dfc4/compile_dino256.log`, ~2.5 h like the SigLIP ViT. A measured per-view time settles whether TurboVLA's Pi latency is ~0.35 s or ~0.4 s.

**Process slip:** `rerun_missing.sh` remapped devices by `1 + line % 3`, and every SmolVLA line had the same residue. So all 21 SmolVLA reruns went to GPU 3 and filled it. The unread lines were rewritten in place to GPUs 0-2, same byte length. Checklist line added.
**C1 DINOv3 compile (2026-11-21 02:02 UTC).** The full DINOv3 graph failed Hailo parsing at RoPE: the slice/concat over head dimensions plus a (256, 64) constant broadcast is unsupported. Recompiling without RoPE (`dino256nr`, otherwise identical: 261 tokens, 85.7M) parsed and is optimizing. RoPE adds only elementwise multiply/adds, so this timing is a slight lower bound on the true per-view time. If the bound alone puts TurboVLA at ≥ 0.35 s per decision (2 views + 108 ms CPU tail), the delay-7 margins stand as the conservative comparison.
**g90s complete (g98 done, 2026-11-21 02:33 UTC): TurboVLA CPU-only on the Pi (1.18 s, delay 24, stop-and-think)** vs. ours, paired as in g92:

| Cell | TurboVLA at 1.18 s | Ours − TurboVLA | (at ~0.35 s, delay 7) |
|---|---|---|---|
| still | 88.5 | +4.0 [−0.2, +8.9] | +2.5 |
| 5 cm/s | 60.8 | +14.6 [+4.2, +25.0] | +7.9 |
| 10 cm/s | **15.3** | **+39.9 [+30.2, +49.8]** | +15.1 |

- **The latency cost of a compact VLA shows up at 10 cm/s:** 40 → 15% as its Pi time goes from ~0.35 s to 1.18 s. Stop-and-think shields still and 5 cm/s almost completely (60.8 at 1.18 s vs. 60.2-67.5 at 0.35-0.4 s).
- Together with g92 / g95 this is the cleanest form of finding 7. Speed matters roughly in proportion to how far the object moves during one decision: 10 cm/s × 1.18 s = 12 cm, vs. 3.5 cm at 0.35 s.
**C1 DINOv3 compile, round 2 (2026-11-21 03:08 UTC).**
- **Round 1 failed.** The no-RoPE graph parsed and quantised (emulator cosine 0.65, better than SigLIP's 0.27). Hailo mapping then failed after 17 min: the 261-token sequence cannot be laid out as an H×W grid ("Agent infeasible" at the prefix-token concat / LayerNorm reshape).
- **Two variants now compiling to bracket the time:** 256 tokens (prefix dropped, lower bound) and 272 tokens (16 prefix tokens, a 16×17 grid, upper bound). The true 261-token cost lies between them; the spread is ~6% in tokens.
**C21 final (reruns done, 2026-11-21 03:39 UTC).**

**g97 language test (still Spatial bowls), 200 episodes per cell except SmolVLA swap 150:**

| Policy | Reworded | Swapped | Blank |
|---|---|---|---|
| Ours | 37.0 | 8.0 | 0.0 |
| TurboVLA | 86.0 | 55.5 | 73.5 |
| SmolVLA | 9.0 | 0.7 | 0.0 |

**g99 harder suites, ours − X, 40 cells:**

| Suite | vs. no-SI | vs. MINERVA | vs. TurboVLA | vs. SmolVLA |
|---|---|---|---|---|
| Goal | +5.5 [0.0, +11.5] | 0.0 [−4.5, +4.5] | **+8.5 [+4.5, +13.0]** | **+19.0 [+11.5, +27.0]** |
| LIBERO-10 | +0.5 | **−11.3 [−19.0, −4.1]** | +2.0 [−10.5, +14.5] | **+34.0 [+24.5, +44.0]** |

Success rates: Goal ours 96.0 / MINERVA 96.0 / TurboVLA 87.5 / SmolVLA 77.0; LIBERO-10 ours 78.5 / MINERVA 89.2 / TurboVLA 76.5 / SmolVLA 44.5.

**Verdict by the rules:**
- On no LIBERO suite does a large VLA beat ours.
- LIBERO cannot show what large VLAs add.
- Wording robustness is absent in ours and SmolVLA. TurboVLA's robustness comes from ignoring the text.
- MINERVA's LIBERO-10 lead waits on the g100 confound check (running).
- The open C21 item is an off-LIBERO generalisation test.
**Interim (2026-11-21 04:10 UTC).**
- **g100, partial, LIBERO-10.** Ours at zero latency with 8-step chunks: 81.1 (n = 90), vs. 78.5 at delay 2, so latency is not the gap. Ours replanning every step without ensembling: **40.0** (n = 65). Per-step replanning of a flow policy without ensembling jitters between plan samples. MINERVA's every-step execution works because of its ensembling. MINERVA at delay 2 is still to come.
- **DINOv3 compile.** The 272-token variant fails mapping at the prefix concat, like 261. The 256-token variant stops in quantisation at an attention matmul ("shift delta"). `compile_retry.py` now applies the range override that the error message suggests, widened 1.5×, and retries.
**C11 fresh-seed replication, TurboVLA / SmolVLA (g96 done, 2026-11-21 04:42 UTC).** Ours (si3v, 3 seeds) − X on fresh belt seeds, cluster bootstrap over 40 task × placement clusters. By the C11 rule, a result replicates if it has the same sign, an interval above 0, and a point within ±5 of the original.

| Comparison | Original | Fresh seeds | Replicates? |
|---|---|---|---|
| vs. TurboVLA d8, 5 cm/s | +15.2 | **+2.4 [−5.7, +10.6]** | **no** |
| vs. TurboVLA d8, 10 cm/s | +17.7 | **+10.4 [−0.0, +20.8]** | **no** (interval touches 0; point −7) |
| vs. SmolVLA d0, 5 cm/s | +26 | +22.4 [+15.9, +29.0] | yes |
| vs. SmolVLA d0, 10 cm/s | +24 | +16.8 [+6.7, +27.6] | sign and interval yes, point −7 |

- **Pooled over all 8 belt seeds** vs. TurboVLA d8: 5 cm/s **+8.9 [+2.3, +15.4]**, 10 cm/s **+14.0 [+6.6, +21.3]** (80 clusters).
- **Analysis before reading it as noise.**
  - Ours did not move (75.4 → 75.1, 55.2 → 49.9). TurboVLA at 5 cm/s rose by ~12 in *every* scene set (64 / 61 / 64 / 51 → 78 / 75 / 74 / 64).
  - TurboVLA is deterministic: a regression head, seeded.
  - A uniform shift like that suggests something systematic. The two runs used different server sets (g92 on 9950-9965, g96 on 9970-9985), so run or server state is a candidate.
- **g101 (04:42 UTC, 40 jobs):** re-run g92's 5 cm/s TurboVLA cells now, half on each server set.
  - If they come out at ~60, the seeds explain it, and the pooled estimate is the number to quote.
  - If they come out at ~72, the original g92 run was handicapped, and every TurboVLA number from g92 / g95 / g90s needs re-checking.
**g101 verdict (2026-11-21 05:09 UTC): the TurboVLA fresh-seed shift is real belt-seed variation, not an artefact.**
- The 34 re-run g92 cells reproduce the original exactly: 64.6 vs. 64.6 on the same cells (TurboVLA is deterministic), on both server sets.
- So TurboVLA at 5 cm/s is ~12 points better on belt seeds 5000-8000 than on 1000-4000, while ours is flat. The belt-seed draw matters more for TurboVLA than for us.
- **Number to quote from now on (C11):** the 8-seed pooled estimate vs. TurboVLA at ~0.4 s, **+8.9 [+2.3, +15.4] at 5 cm/s and +14.0 [+6.6, +21.3] at 10 cm/s**. The 4-seed g92 numbers (+15 / +18) were optimistic.
- The delay-7 comparison (g95) exists only on the original seeds. Its +7.9 / +15.1 are likely optimistic too.

**g100 MINERVA cells lost:** the MINERVA servers' 6 h limit expired at ~03:00, before g100 reached them. 37 jobs got "connection refused". Servers restarted (10 h); g100r launched 05:09 UTC. Ours at zero latency (final, 200 episodes each): 8-step chunks 79.5, every step without ensembling 28.5.

**DINOv3 compile:** this DFC rejects `force_range_in` for two-input matmuls (KeyError). The retry now gives the offending layer 16-bit activations (`precision_mode=a16_w16`), which is slightly pessimistic for timing.
**g100 verdict (2026-11-21 05:44 UTC).**
- **Results (LIBERO-10):** MINERVA at delay 2 scores **89.5** (n = 200), the same as at zero latency (89.2). Ours at zero latency scores 79.5 with 8-step chunks and 28.5 replanning every step.
- **By the rule, the gap is the policy, not execution.** MINERVA's lead survives our board delay, and ours does not gain from zero latency.
- **A likely cause, from MINERVA's config:** `upweight_task_indices: [0..9]`, i.e. its training up-weights the 10 LIBERO-10 tasks. That is a data-weighting difference, not a size or architecture one.
- **Open, not queued:** fine-tune ours with LIBERO-10 up-weighted. It is outside the moving-object scope, so it is a proposal only.

**DINOv3 Hailo timing: NO-GO (05:44 UTC), after four attempts.**
- 261 tokens: RoPE unsupported.
- 261 tokens without RoPE: the prefix concat can't be mapped.
- 272 tokens: same mapping failure.
- 256 tokens: quantization fails at an attention matmul, and this DFC rejects both suggested fixes (`force_range_in` KeyError, `a16_w16` unsupported).

The TurboVLA Pi latency stays a bracket of ~0.33-0.41 s (delay 7-8), and both delays are reported. **To make the bracket fair on seeds, g102 (05:44 UTC, 80 jobs)** runs TurboVLA at delay 7 on fresh belt seeds 5000-8000, so the delay-7 comparison is also pooled over 8 seeds.

**Servers:** both TurboVLA sets (9950-9965 at 05:11, 9970-9985 at ~05:41) hit their limits. Both were respawned at 05:41 with 12 h limits on GPUs 1-3, and `turbo_respawn2.sh PORTLO PORTHI` is now generic. g101 lost 1 of 40 jobs to this.
**Second independent review (2026-11-21 05:50 UTC, fresh agent): CRITIQUE C22-C27. Acted on at once (no GPU), `rt_gate/analysis/c1_review.py`:**
- **Clusters (C22).** Both seed sets are now nested inside the 40 task × placement clusters. Pooled vs. TurboVLA d8: +8.9 [+1.0, +17.0] / +14.0 [+6.1, +21.5]; before, these intervals were too narrow (80 "clusters").
- **Exclusion (C25).** No exclusion, or the union of both arms' exclusions, leaves every sign unchanged. The 10 cm/s margins shrink by ~4-5 without the exclusion.
- **Training seeds (C26).** The shipped seed alone gives the same picture.
- **Training is one-sided (C23).** Ours without self-imitation vs. TurboVLA at delay 7: −2.2 / +4.1, n.s. Speed alone does not win.
- **C1 and C11 reopened.** README finding 12 is reworded to "speed plus moving-belt self-imitation", with the failed replication stated.

**g103 (launched 2026-11-21 05:59 UTC, 200 jobs), for C24.** Ours (3 seeds) vs. TurboVLA stop-and-think at delay 7 and 8, 5 cm/s on the **random** belt, where a pause cannot land back in phase.
- **Rule (fixed 05:59 UTC):** if ours − TurboVLA on the random belt at 5 cm/s is within 5 points of the back-and-forth pooled estimate (+8.9 at d8), phase luck is not the explanation.
- If it is >5 points larger, the back-and-forth cell flatters TurboVLA's pauses, and the 5 cm/s headline moves to the random belt.
**Possible TurboVLA handicap found (2026-11-21 06:41 UTC, from the C23 feasibility read).** `baselines/serve_turbovla.py` used `turbovla.evaluation.policy.TurboVLAPolicy`, whose normalisation stats are hard-coded. The official LIBERO evaluator (`third_party/vla_adapter/vla_adapter/rollout.py`) uses `suite_policy.TurboVLAPolicy` with `libero_all4_stats.json` / `libero_all4_no_noops`, which is also what training used. The two differ, e.g. state mean[4] −0.556 vs. −0.220 and std 1.23 vs. 0.91.
- TurboVLA's paper reports 97.6% LIBERO average; we measured 89.5-90% on still Spatial bowls.
- **g104 (06:41 UTC, 120 jobs):** `serve_turbovla2.py` (official stats, ports 9990-9997). It re-runs the g89 still cells (d2) and the g92 moving cells (stop-and-think d8) on the same seeds.
- **Rule:** if still-bowl success rises by more than 3 points, every TurboVLA number so far is handicapped and gets re-run with the official stats before any claim is made. Otherwise the stats difference is immaterial.

**C23 (self-imitation for TurboVLA) is feasible.** Loss: masked L1 on 12-step chunks. Data: our LeRobot copy is the same 1,693 episodes and stats, as AV1 video (decode once, ~107 GB uint8 for both cameras, or Spatial only). About 107M trainable parameters (BERT frozen); ~12-18 GB at batch 32. Recorded rollouts need raw 256 px frames exactly as fed to the policy. Waits on g104.
**g102 verdict (2026-11-21 07:08 UTC): against TurboVLA at ~0.35 s (stop-and-think, delay 7), "fast beats big" is NOT supported.** C11 rule on fresh seeds alone, 40 clusters:

| Cell | Original seeds | Fresh seeds | Replicates? | Pooled 8 seeds (post hoc) | Pooled, no exclusion |
|---|---|---|---|---|---|
| 5 cm/s | +7.9 [−0.9, +16.4] | +7.1 [−1.7, +15.9] | consistent, but never significant | +7.5 [−0.5, +15.5] | +8.3 [+1.1, +15.4] |
| 10 cm/s | +15.1 [+4.0, +25.2] | **+2.7 [−5.0, +10.6]** | **no** | +8.7 [+1.2, +15.5] | +5.4 [−0.7, +11.2] |

- TurboVLA at 10 cm/s, fresh seeds: 47.2 (vs. 40.1 on the original seeds). Ours: 49.9 (vs. 55.2).
- **Reading:** against a compact VLA deployed with its vision on the Hailo, our edge is a few points (~+5-9) whose intervals touch 0 depending on seeds and exclusion. Combined with C23 (without self-imitation ours ties it), **the speed advantage over TurboVLA is not shown**.
- **What stands:**
  - Against SmolVLA at zero latency: +20 to +27, pooled, all variants above 0.
  - Against MINERVA: +11 to +19.
  - Against TurboVLA CPU-only (1.18 s): +40 at 10 cm/s, original seeds.
- g104 (C28, official stats) may still move TurboVLA up. First 32 still cells: 94.4 vs. 93.1 old, paired.
**C23 pipeline built (2026-11-21 07:22 UTC).**
- `baselines/decode_spatial.py`: 432 Spatial demos → 52,970 frames × 2 cameras uint8 memmap, 20 GB at `/SSD/dl_imp_vla/turbo_ft`, decoded in ~1 min.
- `rt_eval_exp.py --rec_raw PREFIX`: raw frames / state / executed action per step. Successful episodes at v ≤ 7.5 are saved, as in our si3v recipe.
- `baselines/ft_turbovla.py`: TurboVLA's own loss (masked L1, 12-step chunks), stats, preprocessing and optimizer recipe (AdamW 0.9 / 0.95, EMA 0.999, clip 1.0), with 50/50 demo / self-imitation batches. Hold steps (stop-and-think pauses) are dropped from self-imitation episodes.
- **Sanity probe:** the released checkpoint scores L1 **0.051** on demo batches, so the normalisation and image orientation are consistent with its training.
- **Plan:**
  - Collect with TurboVLA under the official stats (per C28), stop-and-think at delay 7: random belt, speeds 0 / 5 / 7.5 / 10 / 10, init states 20-49, 100 jobs × 30 episodes. This is the same collection recipe as ours.
  - Fine-tune 3,000 steps.
  - Evaluate at delay 7 on all 8 belt seeds.
  - The smoke collection is queued behind g104 on the same server.
**g103 verdict (C24, 2026-11-21 07:52 UTC): phase luck is not the explanation.** On the random belt at 5 cm/s, original seeds, 40 clusters, ours − TurboVLA stop-and-think:

| TurboVLA delay | Ours | TurboVLA | Ours − TurboVLA | No exclusion |
|---|---|---|---|---|
| d7 | 77.5 | 72.7 | +4.8 [−3.1, +13.7] | +6.5 [−1.0, +14.3] |
| d8 | 77.5 | 73.8 | +3.6 [−3.4, +11.2] | +5.5 [−1.5, +12.5] |

- **By the rule** (more than 5 points larger than the back-and-forth +8.9 would have meant phase luck), the back-and-forth belt does not flatter TurboVLA. If anything, TurboVLA does as well on the random belt.
- **At 5 cm/s ours and a fairly deployed TurboVLA are within ~5 points** on both belts.

**g104 interim (C28):** with the official stats, TurboVLA at 5 cm/s (d8) scores 69.5 vs. 64.4 with the old stats, paired over 28 cells. Its still bowls are +2.0 (91.5 vs. 89.5, 40 cells). The moving-cell gain is ~5 points, so the old stats may have handicapped TurboVLA on moving objects. Waiting for all 80 moving cells.
**g106 (launched 2026-11-21 07:55 UTC, 320 jobs): a latency law (LOOP §4c.8a).** Ours (si3v seed 0) runs stop-and-think at delays 4 / 8 / 16 / 24 (0.2-1.2 s) on the 5 cm/s back-and-forth and 10 cm/s random cells. TurboVLA already has d7 / d8 / d24 stop-and-think points.
- **Hypothesis:** success relative to each policy's short-delay success depends on how far the object moves during one decision, displacement = v × latency, the same way for both policies.
- **Rule (fixed 07:55 UTC):**
  - Fit retention r(x) = success(v, L) / success(v, short L) against x = v·L, per policy.
  - **The law holds** if, at matched x (within ±1 cm), the two policies' retention differs by less than 10 points at ≥ 3 of 4 matched points.
  - **If it holds:** speed matters only through displacement, and the README states the displacement budget, i.e. the x at which retention falls below 80%.
  - **If not:** policies differ in how they tolerate delay, which is itself a finding about architecture.
- TurboVLA's points will be redone with the official stats if C28 confirms a handicap.
**C28 verdict (2026-11-21 08:32 UTC, g104 mostly in): the old stats handicapped TurboVLA, mainly on moving objects.** Official vs. old stats, paired cells:

| Cell | Official | Old | Change | Cells |
|---|---|---|---|---|
| still d2 | 91.5 | 89.5 | +2.0 | 40 |
| 5 cm/s stop-and-think d8 | 64.7 | 60.2 | **+4.5** | 40 |
| 10 cm/s stop-and-think d8 | 34.4 | 28.1 | +6.3 | 10, partial |

- The pre-registered trigger was still > 3, which this misses (+2.0). But the moving gains exceed it, and the official stats are the correct configuration in any case.
- **Decision:** all TurboVLA numbers move to the official stats. **g107 (08:32 UTC, 360 jobs, 16 new official-stats servers on ports 10000-10015):**
  - delay 7 on 8 belt seeds (the C1 / C11 cells);
  - random belt 5 cm/s (C24);
  - delays 16 / 24 for the latency law.
- Every earlier TurboVLA margin in README finding 12 is an upper bound for ours until g107 lands. The old-stats servers (9950-9985) stay up only until they expire; nothing new uses them.
**C23 collection queued as g108 (after g107; written 2026-11-21 08:32 UTC).**
- **Collection:** TurboVLA (official stats, stop-and-think d7), our self-imitation recipe: random belt, speeds 0 / 5 / 7.5 / 10 / 10, init states 20-49, belt seeds 11000-20000, 3,000 episodes. Successful episodes with v ≤ 7.5 cm/s are saved (`savez_compressed`, ~19 MB each).
- **Then:** `ft_turbovla.py`, 3,000 steps, 50/50 with the Spatial demos, followed by evaluation at d7 on 8 belt seeds.
- **Rule (fixed now):** if TurboVLA + self-imitation ≥ ours (si3v) on the moving cells (interval includes or exceeds 0), our advantage is the training recipe, not the small fast model. The README then says so.
**Interim (2026-11-21 10:06 UTC).**
- **g104 done (C28), TurboVLA official vs. old stats, original seeds:**

  | Cell | Official | Old | Change |
  |---|---|---|---|
  | still d2 | 91.5 | 89.5 | +2.0 |
  | 5 cm/s d8 | 64.7 | 60.2 | +4.5 |
  | 10 cm/s d8 | 37.5 | 37.5 | 0 |

- **g105, reproduction gate (partial).** TurboVLA at its own protocol (official stats, zero latency, 12-step open loop), still Spatial bowls: **100% (35/35)**. This is consistent with its paper. The 89.5-91.5 in our comparisons came from our execution setting (async delay 2 with 8 of 12 actions), not from a broken setup. Gate passing; awaiting all 40 cells.
- **g106 / g107 so far, stop-and-think at equal latency (delay 8), 5 cm/s:** ours 51.5 vs. TurboVLA 64.7. Ours tolerates pausing much worse.
  - TurboVLA d7 with official stats: 5 cm/s 69.3, 10 cm/s 48.3 (original seeds, partial).
  - Ours at its real setting (async d2): 75.4 / 55.2.
**Reproduction gate is FAILING (2026-11-21 10:40 UTC).**
- g105, 32 / 40 cells: TurboVLA at its own protocol in our harness scores **88.8%** (n = 160). The first 35 episodes at 100% were a lucky subset.
- The gap to its paper is ~9 points, and it is concentrated in one task. **Task 5 ("on the ramekin"): 2 / 15.** Task 8: 12 / 15. Every other task is 93-100%.
- A one-task collapse looks like a harness / protocol mismatch, not a weaker model. Candidates:
  - state conversion: LeRobot's env processor vs. TurboVLA's `quat2axisangle` (axis-angle flips sign near π, and the gripper points down);
  - image processing;
  - horizon (ours 280, official 220, which would favour TurboVLA here, not hurt it).
- **Decisive test running:** TurboVLA's own rollout script (`vla_adapter.rollout`, official env / preprocessing / seed 7) on Spatial tasks 5, 8 and 0, 20 trials each, on this machine.
  - If it scores ≫ our harness on task 5, our harness mis-feeds TurboVLA, and every TurboVLA comparison is blocked until fixed.
  - If it also fails task 5, the checkpoint is weak there, and the gate gap is explained.
**Reproduction gate resolved (2026-11-21 11:01 UTC): our harness feeds TurboVLA correctly.**
- TurboVLA's own rollout script (official env construction, preprocessing, stats and seed) on this machine also fails Spatial task 5: **3 / 10** so far, vs. 2 / 15 in our harness.
- So the ~9-point gap to its paper comes from the checkpoint on this simulator install (MuJoCo / robosuite / LIBERO versions), concentrated in one task, not from our harness.
- Our TurboVLA numbers stand as a fair measurement *on this install*. The README states the gap and its location. Tasks 8 and 0 are still running in the official script, for completeness.
**TurboVLA official script, final on this machine (2026-11-21 12:37 UTC):**

| Spatial task | Official script | Our harness |
|---|---|---|
| 5 | 5 / 20 | 2 / 15 |
| 8 | 15 / 20 | 12 / 15 |
| 0 | 20 / 20 | 19 / 20 |

Consistent, so C29 is closed.

**Latency-law design completed (12:37 UTC).** Both policies now cover stop-and-think delays 2 / 4 / 7-8 / 12 / 16 / 24 (0.1-1.2 s) on the 5 cm/s back-and-forth and 10 cm/s random cells, with TurboVLA on official stats:
- **ours:** g106 (4 / 8 / 16 / 24) and g109a (2 / 12, running);
- **TurboVLA:** g107 (7 / 16 / 24), g104 (8) and g109b (2 / 4 / 12, after g108).

**Fit (amended before any law analysis has been run):**
- success(v, L) = s_p,v · g(v·L), with a free per-policy intercept s_p,v and a monotone g.
- Both a shared g and a per-policy g are fitted; the decision uses the 10 cm/s random cell plus the 5 cm/s cell on the **random** belt where available.
- The back-and-forth belt is non-monotone in delay for ours (68 / 52 / 60 at d4 / 8 / 16), a phase effect, so it is shown but not used for the law.
- **The law holds if** a shared g fits within 10 points at ≥ 75% of the points; otherwise policies differ in delay tolerance.
**Latency-law fit, amended before the data is complete (2026-11-21 13:09 UTC).** An isotonic g with free intercepts interpolates few points exactly (zero residuals on the 5 points so far), so it cannot test anything. The fit is now parametric:
- g(x) = exp(−x / x0), with a per-policy intercept, and a shared vs. per-policy x0 (`rt_gate/analysis/latency_law.py`).
- The decision rule (shared fit within 10 points at ≥ 75% of points, 10 cm/s random belt) is unchanged.
**C30 (2026-11-21 14:12 UTC): is self-imitation's gain belt-specific?** Our self-imitation data came from the same belt (random direction along y, 0-10 cm/s, same 10 tasks, placements 20-49) that the evaluation uses, i.e. training on the test motion. The baselines never saw it.
- **g110 (160 jobs):** si3v (3 seeds) vs. no-SI at 5 cm/s with the belt along **x** (toward / away from the robot), a motion absent from all training data.
- **g110b (40 jobs):** no-SI on the trained y axis, the reference. si3v on y comes from g103.
- **Rule (fixed now):**
  - If the SI gain on x is ≥ half the SI gain on y, the skill transfers to unseen motion.
  - If the gain on x is < 3 points, self-imitation mostly fits the test belt. The README then calls it "adaptation to a known motion pattern", not a general moving-object skill.
**Third independent review (2026-11-21 14:39 UTC; CRITIQUE C31-C35). Rule changes are made before the affected batches finish.**

1. **C23 rule could not fail.** TurboVLA already ties ours at d7 without self-imitation.
   - **New primary test:** TurboVLA+SI − TurboVLA+demo-only fine-tune (same 3,000 steps, 50/50 batch, EMA), on 8 belt seeds, cluster CI.
   - **"Recipe transfers"** if the CI is above 0 and the point is ≥ half of ours' SI gain (+10 at 5 cm/s, so ≥ +5). The comparison with ours becomes secondary.
   - The demo-only control is training now (`turbo_ft/turbo_demoft.pth`, GPU 0, started 14:37). Unequal effort (ours got 3 SI rounds) is stated as a limitation.
2. **The latency law as designed could not separate displacement from latency** (one speed, free intercepts), and its two earlier amendments (12:37, 13:09) were made after partial data was seen: **post hoc**.
   - **New decision data:** both policies on the random belt at 5 cm/s (d4/8/16/24 for ours, d8/16/24 for TurboVLA). Their x = v·L matches the 10 cm/s cells at d2/4/8/12. Also still bowls at d24, to measure the cost of pausing alone.
   - **Test:** likelihood-ratio test on the binomial likelihood. Model A: success = s_p,v · exp(−x / x0_p), i.e. one decay per policy shared across speeds. Model B: separate decay per speed.
   - **The displacement law holds** if B is not significantly better (p > 0.05).
   - Separately, shared vs. per-policy x0 is compared by the same test.
   - Batches: g112 (ours, 200 jobs, after g109a) and g109b (rewritten before start: the tri cells are dropped, random 5 cm/s and still d24 added, 280 jobs).
3. **Chunk-length confound (C31).** TurboVLA executes 12 actions per pause, ours 8, so the "TurboVLA tolerates pausing better" surprise may be just fewer pauses.
   - **g111** (after g106, 160 jobs): TurboVLA at E8 and ours at E12, delay 8, random 5 / 10 cm/s.
   - **If** the gap closes within 5 points when chunks match, drop the architecture hypothesis in LOOP §4d.6.
4. **C30 rule had a dead zone.**
   - **New rule:** "transfers" if the x-axis SI gain has a CI lower bound > 0 and a point ≥ half the y-axis gain. "Belt-specific" if the CI upper bound is < half the y-axis gain. Anything else is reported as inconclusive.
   - Exclusion rates are reported per arm. no-SI has only one checkpoint seed, which is stated.
5. **Over-claims:** the MINERVA win, the "70 points vs. SmolVLA" (unoptimised 30 s), snapping "returns 90-92%" (inferred, not run), and finding 4. README fix follows.
6. **Belt-seed variance (C34).** The seed set is a random factor with only 2 levels, so pooled CIs near 0 are too narrow. More seed sets with few episodes each are queued later (C34).
7. **Contribution decision table (pre-written now, so the reframing is not post hoc):**

| Outcome | Contribution the README leads with |
|---|---|
| Law holds (shared decay across speeds and policies) and survives the chunk-matched check | **(a) Displacement budget:** success depends on how far the object moves during a decision, with the measured x0 |
| SI transfers (C23 test passes) and transfers to unseen motion (C30) | **(b) Moving-belt self-imitation** as a recipe that lifts any policy |
| SI helps only ours or only on the trained motion | Self-imitation as *adaptation to a known motion*; (b) dropped |
| Neither (a) nor (b) | **(c) The 45 ms Pi system plus the negative results:** language scope, size doesn't predict LIBERO success, speed alone doesn't beat a compact VLA |

8. **Bold experiments, next in line:**
   - **Self-imitation with motion removed:** collect at v = 0 only, fine-tune the same way, evaluate the moving cells (sharper than C30).
   - **Displacement budget from geometry:** pre-register x0 from the grasp clearance and scale the bowl 0.8× / 1.2×.
**Interim (2026-11-21 15:18 UTC).** New `rt_gate/analysis/compare.py` (cluster bootstrap, three exclusion rules, per-arm exclusion rates). It reproduces g103: +3.2 vs. +3.6 earlier.
- **Surprise, C30 reference arm (partial: 31 of 40 clusters).** On the *trained* motion (random belt along y, 5 cm/s), si3v vs. no-SI is only **+1.2 [−3.7, +6.0]** (78.3 vs. 77.0).
  - C2's +10 at 5 cm/s was measured on the back-and-forth belt. Self-imitation data came from the random belt.
  - If this holds at 40 clusters, self-imitation's 5 cm/s gain is specific to the back-and-forth cell, not the trained motion. That undercuts "moving-belt training" as the reason we beat TurboVLA / MINERVA at 5 cm/s.
  - Unseen x-axis (17 clusters): +1.9 [−2.2, +6.7].
  - Wait for the full cells, and re-check C2 at 10 cm/s random (+11) with `compare.py`.
- **C23 control.** TurboVLA demo-only fine-tune finished (3,000 steps, L1 0.051 → 0.036 on train batches). It is served on 10100-10107; evaluation is g113 (160 jobs, after g107).
**Interim (2026-11-21 15:49 UTC).** [tick: analysis, ~10 min]
- **g110b complete.** SI gain on the trained y axis, random belt 5 cm/s: **+2.7 [−1.9, +7.5]** (40 clusters; no exclusion +3.0 [−1.0, +7.2]).
- **g110, unseen x axis (28 of 40 clusters):** **+10.5 [+4.3, +17.0]**, with exclusion rates 5.0 / 5.7%.
- **Not yet a verdict (x axis incomplete).** The pattern is odd: the gain is large on the unseen axis (and on the back-and-forth belt, +10.1), but ~0 on the trained random-y cell.
- **Caveat:** the no-SI arm is one checkpoint seed, so its cell-to-cell luck enters every SI gain. A second no-SI seed would be the fix; it needs a retrain (`train_sp` + student encoder, ~20 min). Queued as a proposal under C30.
- **Correction (15:50 UTC):** the "second no-SI seed" proposal is withdrawn. All si3v seeds share the no-SI base, so the comparison is already the right one, and its noise is in the bootstrap (REVIEW.md).
**Problem → solution table (LOOP §4f, 2026-11-21 16:01 UTC).** [tick: report + experiment, ~25 min] Until now the loop mostly audited. Solutions for the top problems:

| # | Problem (evidence) | Solution: mechanism | First test / kill criterion | State |
|---|---|---|---|---|
| S1 | Ours is 11 points below MINERVA on LIBERO-10 (g99 / g100; not latency) | **Data weighting:** MINERVA samples LIBERO-10 frames 3× (`upweight_factor 3`); our head sees them at their natural ~1/4 share, so long-horizon tasks are under-trained | Retrain the base head with `UPW=3` (`train_enc.py`, ~11 min), eval LIBERO-10 + Spatial still vs. the no-SI base (78.0 / still). **Kill:** LIBERO-10 gain < 5, or Spatial still loss > 3 | **training now** (GPU 0, 16:00) |
| S2 | At its real 45 ms, ours beats a fairly deployed TurboVLA by only a few points; 10 cm/s fails from missing skill, not latency (finding 9) | **Privileged interception teacher** ("learning by cheating"): a scripted controller that reads the true bowl pose and velocity from the simulator, aims at the bowl's predicted position one grasp-time ahead, and closes on contact. It generates moving-object demonstrations that no policy has to discover by chance (self-imitation only keeps its own lucky successes) | Write the teacher; check its own success at 5 / 10 cm/s (needs ≥ 80% at 10 cm/s, otherwise the teacher is the bottleneck); generate ~1,000 episodes at placements 20-49; fine-tune like SI; eval 8 belt seeds. **Kill:** 10 cm/s gain < 5 over si3v | next: write the teacher (earlier scripted expert code was lost on 2026-11-20) |
| S3 | Rewordings break ours (37%) | **Instruction snapping** with a 33M sentence encoder, run once per task | Closed-loop on a *fresh* blind rewording set, encoder not re-picked. **Kill:** < 85% | queued (needs a fresh rewording set) |
| S4 | Ours pauses badly at long delays (51.5 vs. 64.7, possibly chunk length, C31) | If g111 shows it is not chunk length: **delay-randomised self-imitation** (collect and fine-tune with stop-and-think at random delays 0-12), so the head learns to act from a stale plan start | Only if g111 leaves a gap > 5 | conditional |
- **S2 revised (16:02 UTC) after reading Q11 probe B.** A scripted state-based teacher was already tried on 2026-11-17: 50% at 10 cm/s, below the policy's 56%. Rim grasps on a reversing belt need feedback at the grasp, so "write a better teacher" is a weak bet. **Revised S2: DAgger with a privileged *correction* labeler.**
  - Roll out our policy. Wherever the hand is within the approach phase of the bowl, relabel the action's xy (and close timing) with a privileged correction toward the bowl's predicted position. Train on the policy's own states.
  - **Mechanism:** dense supervision exactly on the states the policy visits (fixes compounding error), and the labeler only has to be locally right (tracking + close timing), not solve the task.
  - **First test:** the labeler's corrections applied online at zero latency (an oracle-corrected policy) must beat si3v at 10 cm/s by ≥ 10. Otherwise the correction signal is wrong, and S2 dies before any training.
**C30 verdict (2026-11-21 16:23 UTC; g110 complete). Self-imitation's gain transfers to an unseen motion.** [tick: analysis + experiment, ~15 min]
- **Unseen x axis, random belt 5 cm/s:** si3v − no-SI = **+8.4 [+3.7, +13.5]** (40 clusters; no exclusion +8.5 [+3.5, +13.8]; exclusion 5.0 / 5.5%).
- **Trained y axis:** +2.7 [−1.9, +7.5].
- **By the rule** (x CI > 0 and point ≥ half the y gain), it **transfers**. The SI gain is not an artefact of the test belt. The near-zero gain on the random-y cell is the outlier (both arms ~75-78% there).
- **S1 launched as g114** (after g109a, 120 jobs): the LIBERO-10-upweighted base head (`enc_x4dn3_upw3_flow.pt`, val L1 0.110 vs. 0.109 for the original) on still LIBERO-10 / Goal / Spatial.
**S2 redesigned from the traces (2026-11-21 16:57 UTC).** [tick: solution design + launch, ~30 min]
- The planned "privileged correction toward the bowl" is co-motion, which is already NO-GO (Q6, g58 / g60). So that version of S2 is killed by existing evidence.
- **The g59 traces locate the 10 cm/s failure:**
  - **Never-lifted episodes close at a median 8.5 cm from the bowl's centre.** Successful closes happen at 4.9 cm, with the hand 3.8 cm above.
  - The gripper closes on air after the rim has passed. The problem is the *close decision*, not the reach.
- **New S2 first test (g115, after g109a, 160 jobs):** a privileged close gate on si3v seed 0 (`--oclose`).
  - Mode 1 holds any close outside the rim window (xy ≤ 6 cm, height ≤ 5.5 cm).
  - Mode 2 also forces the close inside the window.
  - Cells: random 10 and back-and-forth 5, compared with g69 seed 0.
- **Rule (fixed now):**
  - **≥ +10 at 10 cm/s** (CI > 0): train a close-timing head / relabel the gripper channel from privileged geometry (DAgger), i.e. S2 proper.
  - **< +5:** the close decision is not the lever; S2 dies.
[tick 2026-11-21 17:28 UTC: infra, ~10 min] Chained batches started over the CPU budget (94 jobs). `launch.py` now inserts a budget wait at chained start (REVIEW.md).
**S1 verdict (2026-11-21 18:00 UTC): DEAD.** [tick: analysis + launch, ~15 min] The LIBERO-10-upweighted head vs. the no-SI base on LIBERO-10, still: **+2.0 [−5.5, +9.5]** (80.0 vs. 78.0, 40 / 40 clusters). Kill rule: gain < 5. Goal: +1.6 (25 / 40, no regression).
- So MINERVA's 3× weighting does not explain its LIBERO-10 lead.
- **Next, by §4f.4: S1b (g116, after g114).** MINERVA's *execution* on ours: replan every step + ACT ensembling, at delay 2. Our earlier every-step test had no ensembling (28.5%).

**S2 interim (36 of 40 clusters, mode 1 = gate only):** −1.2 [−6.7, +4.4] at 10 cm/s. The gate changed 31% of episodes (56 / 180 differ from baseline) but not the success rate: holding a late close open doesn't recover the bowl. Mode 2 (force the close on time) is the real test; pending.
**S2 mode 1 final (2026-11-21 18:33 UTC):** close gate only, random 10 cm/s, **−1.1 [−6.2, +3.9]** (40 / 40). Dead by the rule (< +5). Mode 2 (force an on-time close) is still running. The load (~100 jobs) slows everything.
**S1 final (2026-11-21 19:04 UTC, g114 done):** LIBERO-10 +2.0, Goal +1.0 [−3.0, +5.0], **Spatial still −3.7 [−9.3, +1.4]**. Dead on both kill criteria (gain < 5; still loss ≈ 3). Not adopted. S2 mode 1 on back-and-forth 5: −1.8 [−6.0, +2.3] (40 / 40), also null.
**C1 / C11 verdict with TurboVLA's official stats (g107 done, 2026-11-21 19:31 UTC).** [tick: analysis, ~15 min] Ours (si3v, 45 ms, async d2) − TurboVLA (official stats, stop-and-think d7, ~0.35 s), 40 clusters, `compare.py`:

| Cell | Original seeds | Fresh seeds (C11 rule) | Pooled 8 seeds (secondary) | Pooled, no exclusion |
|---|---|---|---|---|
| 5 cm/s back-and-forth | +6.1 [−2.5, +15.1] | +9.7 [−0.3, +20.0]: CI touches 0, **not replicated** | +7.7 [−0.0, +15.9] | +9.5 [+2.8, +16.5] |
| 10 cm/s random | +10.8 [+1.7, +19.4] | **+12.6 [+0.4, +24.1]: replicates** (same sign, CI > 0, within ±5) | **+11.7 [+2.9, +20.3]** | +6.7 [−0.3, +13.6] |
| 5 cm/s random (original seeds) | +2.0 [−6.6, +11.3] | n/a | n/a | +3.0 |

**Reading:**
- Against a fairly deployed, correctly configured compact VLA, ours wins at 10 cm/s, and that **replicates** under the pre-registered rule.
- At 5 cm/s it is ahead by +2 to +10, but not significantly.
- The 10 cm/s margin depends on the collision exclusion (+11.7 with, +6.7 [−0.3, +13.6] without). Both are reported.
- The official stats did not raise TurboVLA's moving-cell success at d7 (69.3 / 44.4 original seeds vs. 67.5 / 40.1 with the old stats; fresh 65.4 / 37.3 vs. 67.9 / 47.2). The g102 verdict (not supported) is superseded by this one.
- Why ours wins (speed or self-imitation) is still open: C23 (g108 / g113).
**Verdicts (2026-11-21 20:03 UTC).** [tick: analysis, ~15 min]
- **S2 dead.** Mode 2 (privileged on-time forced close), random 10 cm/s: **+1.5 [−8.0, +10.9]** (40 / 40); mode 1 −1.1.
  - Close timing is not the lever. With co-motion, oracle feed-forward, the close gate and 3 SI rounds, every 10 cm/s fix in this policy class has failed.
  - **10 cm/s is written up as an open problem** with its mechanism: closes land ~3 cm past the rim, and neither aiming, timing nor self-generated data fixes it here. No more 10 cm/s probes without a new mechanism.
- **C31 (chunk-length confound) resolved, mostly against the confound.** Both policies stop-and-think at d8, random belt, chunks matched at 8:

  | Speed | Ours | TurboVLA | Ours − TurboVLA |
  |---|---|---|---|
  | 5 cm/s | 68.8 | 71.7 | −2.9 [−10.5, +4.6] (gap closes) |
  | 10 cm/s | 26.5 | 41.0 | **−14.6 [−25.7, −3.5]** (gap stays) |

  - At 10 cm/s TurboVLA's tolerance of pauses is real, not chunk length.
  - **Implication for the headline:** at 10 cm/s, latency costs ours ~29 points (55.2 async at 45 ms → 26.5 at a 0.4 s pause). Ours wins against TurboVLA only *because it is fast*. At equal latency TurboVLA is better.
  - So "fast beats big" at 10 cm/s is a speed effect, and the counterfactual "TurboVLA at our latency" (g109b, d2 / d4) decides whether a fast big model would beat us.
  - The earlier "64.7 vs. 51.5" was on the back-and-forth belt, which has phase effects.
- **g108 rate:** 45 kept TurboVLA SI episodes after ~30 min. Fine-tune at ≥ 400 kept (our round 1 kept 386) rather than waiting for all 3,000 episodes. The decision is recorded now.
[tick 2026-11-21 20:39 UTC: solution, ~30 min] **S6 launched (g118, 120 jobs, budget-gated).** `rt_eval_exp.py --retry N`: when the fingers are fully closed (opening < 4.5 mm for 4 steps after ≥ 10 steps of closing) and nothing has lifted, force the gripper open for 10 steps, at most N times.
- **Threshold, from g61 finger traces:**
  - air-closes sit at ~3.9-4.3 mm;
  - successful rim grasps at 4.7-6 mm (p10) up to ~10 mm (median).
- The signal is observable to the policy (finger joint positions are in its state input), so a pass can be trained in.
- **Rule:** ≥ +5 at random 10 cm/s with CI > 0 vs. g69 seed 0 → train it in; < +5 → recovery is not the lever, and 10 cm/s stays open. Still bowls must not drop by > 3.
- Smoke: 2 / 2 successes, 0 retries triggered (still / 5 cm/s, as expected).
[tick 2026-11-21 21:12 UTC: analysis + infra, ~25 min]

**C31 correction: my 20:03 verdict was premature.** I judged it from the E8-matched arm before the E12-matched arm (ours at E12) finished. g111 complete, both stop-and-think at d8, random 10 cm/s:

| Chunk | Ours | TurboVLA | Ours − TurboVLA |
|---|---|---|---|
| 8 | 26.5 | 41.0 | −14.6 [−25.7, −3.5] |
| **12** | **37.3** | 37.5 | **−0.2 [−12.5, +12.9]** |

- Ours itself gains **+10.8 [+1.9, +21.0]** from E8 → E12 at d8; TurboVLA does not (41.0 vs. 37.5).
- **Reading:** in stop-and-think, fewer pauses per task help ours. At TurboVLA's native chunk the two policies are **equal at equal latency**.
- So "TurboVLA tolerates pausing better" holds only at our short chunk. The architecture hypothesis in §4d.6 is dropped, as C31's rule says ("if the gap closes within 5 when chunks match").
- The claims-table row "at equal latency ours is as good as TurboVLA" changes from not supported to **supported at matched chunk length (E12)**.

**S2 final:** mode 2 back-and-forth 5 cm/s −1.6 [−6.1, +2.8]. Both modes are null on both cells; dead.

**Infra:**
- The official-stats servers 9990-9997 expired at ~18:41 (12 h). 16 g108 collection jobs got "connection refused" and are lost; the collection continues on the other servers.
- `baselines/supervise_servers.sh` (LOOP §4d.7) now keeps all 32 TurboVLA ports alive for 24 h.
- g117 / g118 were moved ahead of the budget queue (`launch.py --priority`, logged in the preflight) because they decide the headline and the only live fix.
- g108 so far: 164 kept SI episodes.
[tick 2026-11-21 22:16 UTC: infra, ~20 min] **Supervisor v1 was harmful; replaced.**
- **What it did wrong:** it probed liveness with a TCP connect every 30 s. On single-client servers the probes queued in the listen backlog and filled it, so jobs got "connection timed out" (8 so far: g113 3, g117p 5). It also "restarted" busy-but-alive servers 352 times; each restart loaded TurboVLA onto a GPU and then died on "address in use".
- **v2:** liveness = the server process exists (pgrep), at most 3 restarts per port. All 32 servers are alive.
- Failed g113 / g117p jobs get rerun when their batches end.
- **Lesson** (for the LOOP checklist): never health-check a single-client server by connecting to it.
[tick 2026-11-21 22:50 UTC: analysis, ~10 min] **S6 dead.** Missed-grasp recovery (`--retry 2`), random 10 cm/s: **−1.1 [−11.0, +8.9]** (40 / 40).
- The reflex fired in 33% of episodes (66 / 200).
- With 2 retries only 6 / 40 episodes succeed: re-approaching a bowl that has moved on does not help.

**10 cm/s is closed as an open problem (decision recorded 18:33).** Four fix families failed, plus three SI rounds:
1. aim / co-motion (Q6, g58);
2. close timing (S2, both modes);
3. recovery (S6);
4. data weighting (Q13-Q19).

Every policy tested, including TurboVLA at zero latency (59%), plateaus at ~55-60% at 10 cm/s. The README states the mechanism: closes land ~3 cm past the rim, and none of aiming, timing, retrying or self-generated data fixes it in this policy class. No more 10 cm/s probes without a new mechanism (e.g. an object-velocity input trained from privileged labels).
[tick 2026-11-21 23:25 UTC: analysis + solution, ~30 min]

**C23 fine-tune started.** 399 TurboVLA SI episodes kept (44,802 frames). `ft_turbovla.py` runs on GPU 0, 3,000 steps, 50/50 with the Spatial demos. Probe L1 of the released checkpoint: demo 0.051, SI 0.045. Evaluation follows (d7, 8 seeds) against the demo-only control (g113).

**Latency law, registered test (C33) for ours, random belt, stop-and-think, 10 points at 5 and 10 cm/s, binomial likelihood:**

| Model | Fit | NLL |
|---|---|---|
| A: displacement, one x0 | x0 = 9.4 cm | 891.2 |
| B: per-speed x0 | **13.3 cm at 5 cm/s, 6.8 cm at 10 cm/s** | 887.0 (**LRT p = 0.004**) |
| C: pure latency | L0 = 1.75 s | 902.2 |

- **By the rule, the displacement law is not supported** (B beats A).
- But displacement fits far better than latency (ΔNLL 11). The per-speed decay lengths scale as **1/v**: 13.3 vs. 6.8 ≈ 2:1.
- **Exploratory (post hoc):** success ≈ s_v · exp(−v²·L / κ), with κ ≈ 66 cm²/s. Retention falls with *speed × travel during the decision*, not travel alone.
- **Pre-registered confirmation (g119, 120 jobs, after g112):** ours at 2.5 cm/s, d4 / d12 / d24.

  | Law | Predicted d24 / d4 success ratio |
  |---|---|
  | v²L | **0.91** |
  | displacement | 0.77 |
  | latency | 0.56 |

  - The law is confirmed if the measured ratio's 95% CI contains 0.91 and excludes 0.77.
- TurboVLA's law test waits for its 5 cm/s points (g109c / g109b). A guard was added: ≥ 2 delays per speed.
- The cross-policy comparison is chunk-confounded (C31) and labelled so.
[tick 2026-11-22 00:01 UTC: experiment, ~15 min] **C23 SI arm launched (g120, 160 jobs, priority).**
- **Fine-tune:** TurboVLA + SI fine-tune done (`turbo_si1.pth`, 3,000 steps, train L1 0.034; demo-only control 0.036).
- **Evaluation:** served on 10200-10207, same cells as the demo-only control g113 (d7, back-and-forth 5 / random 10, 8 belt seeds).
- **g108 stopped early:** I stopped the batch's xargs; running jobs finish. 533 episodes were kept, more than the 399 used, so its remaining slots go to evaluation. g108.done then released g109b (TurboVLA law points at d16 / d24).
- **Primary C23 test (rule 14:39 UTC):** TurboVLA+SI − TurboVLA+demo-FT. "Recipe transfers" if the CI is > 0 and the point ≥ +5.
[tick 2026-11-22 01:03 UTC: report prep, ~10 min] **Pre-written README rows for the g117p verdict (release belt, 10 cm/s, ours − TurboVLA d7).**

The rule (fixed 20:04) is on the release belt, with no exclusion: if the CI is > 0, the 10 cm/s win is robust.

- **(i) CI > 0:** "It beats TurboVLA deployed fairly … **at 10 cm/s, robustly**: standard belt +11.7 [+2.9, +20.3]; release belt +X [lo, hi]."
- **(ii) CI includes 0, point ≥ 0:** "**at 10 cm/s on the standard belt only**: on the release belt (no belt artefact) the margin is +X [lo, hi], so the standard-belt win partly reflects the belt pulling bowls out of the gripper."
- **(iii) Point < 0 with CI < 0:** "**not supported**: with the belt artefact removed, TurboVLA is better at 10 cm/s (X [lo, hi]). Our standard-belt win came from TurboVLA losing more bowls to the belt during its pauses." The headline then rests on SmolVLA / MINERVA and the CPU-only TurboVLA.

Partial (16 / 40 clusters): −10.3 [−19.5, −2.6], heading toward (iii).
[tick 2026-11-22 01:34 UTC: report prep, ~15 min] **Draft README lead if g117p ends in (iii)** (prepared, not applied):

> **What this project shows (simulation; Pi / Hailo timings measured):**
> 1. **A whole robot policy runs at ~45 ms per decision on a Pi 5 + Hailo-8L** (≈ $150): a 9.5M NPU encoder (bytes-limited: 0.6 ms per MB, r = 0.998 over 7 CNNs) plus a 12M flow head. A 450M VLA needs 30 s on the same board, and a compact 216M VLA ~0.35-0.4 s even with its vision on the NPU.
> 2. **Against VLAs that can actually run on the board, this policy wins on moving objects**:
>    - vs. SmolVLA even at zero latency: +27 / +20;
>    - vs. MINERVA: +19 / +14, mostly from our moving-belt self-imitation;
>    - vs. TurboVLA run CPU-only: +40 at 10 cm/s.
>    - Against TurboVLA with its vision on the NPU, the advantage is not robust: [release-belt result]. At equal latency and chunk the two are equal.
> 3. **Speed enters through how far the object moves during a decision.** Retention decays roughly with v²·L, not with latency alone ([g119 confirmation pending]).
> 4. **Scope and negative results:**
>    - LIBERO does not reward model size (Goal / LIBERO-10).
>    - Reworded instructions break the fine-tuned VLAs as much as ours. A 33M sentence encoder run once per task fixes ours, for a fixed task list.
>    - 10 cm/s is an open problem for every policy tested (~55-60%).
>    - Moving-belt self-imitation transfers to an unseen motion (+8.4).

Partial g117p (20 / 40): −12.6 [−21.3, −4.9]; no exclusion −7.7 [−16.0, +0.7].
[tick 2026-11-22 02:36 UTC: analysis, ~15 min]
- **C23 control complete (g113, 157 / 160; 3 lost jobs rerunning as g113s).** TurboVLA demo-only fine-tune vs. released, 8 belt seeds: 5 cm/s **+1.4 [−3.7, +6.5]**, 10 cm/s **+0.9 [−7.3, +9.3]**. Fine-tuning on Spatial demos alone changes nothing, so the control is clean for the SI arm (g120, 85 / 160).
- **g117p (31 / 40 clusters):** −9.5 [−15.9, −3.7]; no exclusion **−7.1 [−13.3, −0.6]**; union −9.5. All three rules now have CI < 0.
- **Slip:** a rerun script compared unstripped paths and relaunched all 160 g113 jobs. Caught at launch and stopped (3 jobs ran; they rewrite deterministic, identical results). g113s reruns only the 3 truly missing ones.
[tick 2026-11-22 03:08 UTC: analysis, ~15 min]
- **S1b dead.** MINERVA's execution on ours (replan every step + ACT ensembling, d2), LIBERO-10: **−0.5 [−6.5, +5.0]** (40 / 40). Neither MINERVA's weighting (S1) nor its execution (S1b) explains its LIBERO-10 lead. What is left is its training objectives (progress auxiliary loss, distillation), outside the moving-object scope. Recorded as a scope note, not pursued.
- **g117p finished at 152 / 160** (8 jobs lost to the server timeouts; rerun as g117q). Verdict at 40 / 40 after g117q. Current, 32 / 40: per arm −10.0 [−16.3, −4.3], no exclusion −6.9 [−13.1, −0.8].
- `rt_gate/rerun_missing.py` added; it prints total / done / missing before writing.
[tick 2026-11-22 03:40 UTC: analysis + report, ~25 min]

**g117p verdict (40 / 40): (iii), NOT SUPPORTED.** Release belt, 10 cm/s, ours − TurboVLA (official, d7):

| Exclusion rule | Ours − TurboVLA |
|---|---|
| per arm | **−7.4 [−13.3, −1.8]** |
| none | −5.8 [−11.2, −0.3] |
| union | −7.9 [−13.8, −2.6] |

Shipped seed alone: −8.6 [−16.2, −1.6].

- The standard-belt +11.7 came from the belt artefact, i.e. TurboVLA losing grasped bowls to the belt during its pauses.
- **README:** new lead "What this project shows" (the 01:34 draft, filled in); claims row updated; C1 closed as not supported.

**S3 verdict.** bge-small (fixed in advance, not re-picked) on a fresh blind set of 40 harder rewordings (casual / goal-first / long): **34 / 40** vs. the 10 deployed instructions, 33 / 40 vs. all 40.
- **Errors:** "beside" → "between", "on the ramekin" → "between", "cooktop" → "next to the plate", and "cupboard" → drawer, twice.
- Snapping is deterministic, so closed-loop success ≈ 0.85 × 92 + 0.15 × ~8 ≈ **79%** (vs. 37% unsnapped). This is **below the 85% kill line**: snapping helps, but is not a fix for casual wording.
- README finding updated. The set is in `baselines/paraphrases_heldout2.json`.

Independent review triggered (headline change, §4b).
[tick 2026-11-22 04:27 UTC: analysis, ~20 min, a waiting-tick backlog item (§4d.5c)] **C27 multiplicity.** `analysis/multiplicity.py` applies Holm over the 7 comparisons the README lead quotes; the family was fixed in the script before running.
- **Five wins significant** (Holm p < 0.0001): SmolVLA 5 / 10, MINERVA 5 / 10, TurboVLA CPU-only 10 cm/s.
- **Both TurboVLA-at-~0.35 s comparisons n.s. after correction:** release-belt reversal −5.8 (p 0.04 → Holm 0.075); 5 cm/s +7.7 (p 0.06 → 0.075).
- The README lead now says "no advantage" against TurboVLA at 0.35 s, rather than a significant loss.
[tick 2026-11-22 05:36 UTC: infra, ~30 min] **Harness incident, 04:41:38 → 05:19:38 UTC.**
- **What broke:** adding `--fresh` to `rt_eval_exp.py` put an inline comment *in front of* the rest of a line. That line held `plan = P.plan(...)` and `ninf += 1`, so every job that started in the window never planned: it holds still, or crashes under `--ens` (10 MINERVA jobs in g121).
- **Fixed** at 05:19, verified by replaying a known episode exactly (g69: t 282, acts 280).
- **51 broken jobs killed** (g119 / g121 / g109c / g122 smoke). None had written a JSON yet; the 0 renamed `.broken` files confirm this. Their xargs moved on with the fixed file, and the missing jobs get rerun at batch end with `rerun_missing.py`.
- **Results written before 04:41 are unaffected.** That includes all verdicts so far.
- **Guard added:** `launch.py` now fails a smoke whose episodes executed no action (acts = 0). It would have stopped g122's launch at 04:41.
- g122 is relaunching with the fixed harness.
[tick 2026-11-22 06:08 UTC: analysis, ~15 min] **C23 verdict: transfer not shown.** TurboVLA + one SI round (399 own successes) vs. TurboVLA + demo-only fine-tune of equal budget, d7, 8 belt seeds, 40 clusters:

| Cell | Per-arm exclusion | No exclusion |
|---|---|---|
| 5 cm/s | +4.0 [−1.6, +10.1] | +2.5 |
| 10 cm/s | +5.1 [−2.9, +13.0] | +4.3 |

- The rule needs CI > 0 and a point ≥ +5. Both CIs include 0, so the rule **fails**.
- vs. the released model: +5.4 [+0.6, +10.7] / +5.6 [−4.0, +15.0].
- Ours (3 SI rounds) vs. TurboVLA + SI: +2.3 / +6.1, n.s.
- **Reading:** the recipe probably helps TurboVLA a little; the direction matches ours. One round is not enough to show it, and our own gain took three rounds.
- **Contribution (b) of the decision table** ("moving-belt self-imitation lifts any policy") is not established. The README lead now leads with (c): the system plus the negative and scope results.
- A second TurboVLA round would cost ~4 h of collection plus a 40-min fine-tune plus evaluation. It is a proposal only.
[tick 2026-11-22 07:43 UTC: analysis, ~15 min]

**g119 verdict, pre-registered v²L test (40 / 40 clusters): NOT CONFIRMED, and stronger than that.** Ours at 2.5 cm/s, random belt, stop-and-think: success d4 81.4, d12 81.8, d24 79.3. Ratio d24 / d4 = **0.974 [0.911, 1.041]**.

| Law | Predicted ratio | Result |
|---|---|---|
| v²L | 0.91 | **just outside** the CI (rule fails) |
| displacement | 0.77 | excluded |
| latency | 0.56 | excluded |

- **Reading:** at 2.5 cm/s a 1.2 s pause costs ~nothing (−2 points). The cost of latency grows faster with speed than any of the three smooth laws. It behaves like a threshold: negligible until speed × delay passes some value, then steep (10 cm/s: 52 → 12 from d2 to d24).
- The README lead item 4 changes: no closed-form law is supported. The supported statement is "pausing is nearly free at 2.5 cm/s, mild at 5 cm/s, and costly at 10 cm/s".

**g121, complete at 5 cm/s** (back-and-forth, release belt, fresh seeds, 40 clusters, no exclusion). The 10 cm/s cells are still rerunning (g121r, 34 jobs lost in the incident).

| Ours vs. | Margin | Per-arm exclusion |
|---|---|---|
| TurboVLA CPU-only (1.18 s pauses) | **+3.5 [−4.5, +12.0], n.s.** | +1.7 |
| MINERVA | **+12.0 [+6.0, +18.5]** | +13.7 |

- **By the rule** (CI > 0 at *both* speeds), the "beats TurboVLA CPU-only" leg of lead item 2 is **withdrawn** already. At 5 cm/s, even a 1.2 s-per-decision TurboVLA matches ours once the belt artefact is gone.
- The MINERVA leg survives at 5 cm/s; 10 cm/s is pending.
[tick 2026-11-22 08:25 UTC: analysis, ~25 min] **g122 mechanism probe: confounded, stopped.** "Fresh" plans (observation taken at plan arrival) are *worse*, not better:
- d8, 10 cm/s: 8.9 vs. 26.5 stale (40 / 40 clusters).
- **Analysis before deciding:** even at d1, fresh vs. stale diverge (1 / 2 vs. 2 / 2, episodes ~2× longer), where staleness is one step.
- **Likely cause:** the policy's two-frame input (now, now − 1) encodes its own arm motion. After any pause both fresh frames show a static arm, a state the demonstrations never contain. So `--fresh` changes the input distribution, not just staleness, and cannot isolate staleness as designed.
- **Stopped** (xargs killed; running jobs finish). The remaining cells cannot answer the question.
- **What it does show:** our policy depends on seeing itself move. That is a plausible reason it pauses worse than TurboVLA at a short chunk (C31).
- **A cleaner design** if pursued (proposal): keep the pre-pause frame pair but shift the *object* to its current position. That is only possible as a privileged re-render, so it is not cheap; parked.
[tick 2026-11-22 08:57 UTC: analysis, ~15 min] **g121 complete (40 / 40, release belt, fresh seeds 5000-8000, no exclusion): the speed advantage over pausing VLAs vanishes.**

| Ours vs. | 10 cm/s | 5 cm/s |
|---|---|---|
| TurboVLA CPU-only (1.18 s, stop-and-think d24) | **−2.0 [−10.0, +6.0]** (ours 58.0, TurboVLA 60.0) | +3.5 [−4.5, +12.0] |
| MINERVA (d2) | **+3.0 [−1.5, +7.5]** | **+12.0 [+6.0, +18.5]** |

- **By the rule** (CI > 0 at both speeds), both legs of lead item 2 are **withdrawn**: TurboVLA CPU-only and MINERVA.
- **Mechanism, consistent with g117p:**
  - On the standard belt the bowl keeps being pushed after the gripper closes. A stop-and-think policy holds still with the bowl in hand for up to 1.2 s while the belt pulls it away.
  - TurboVLA CPU-only scored 15% at 10 cm/s on the standard belt vs. 60% here.
  - The standard belt turned "pausing" into "losing the bowl". Most latency effects in this project (the TurboVLA comparisons, our own stop-and-think sweep, the v²L fit) are contaminated by it.
- **Still standing:** MINERVA at 5 cm/s (+12). SmolVLA is untested on the release belt; g123 is running (13 / 80).
- **README:** an "UNDER REVISION" banner was placed on the lead. The full rewrite goes to an independent reviewer before it replaces the lead (§4e).
[tick 2026-11-22 09:29 UTC: analysis, ~10 min]

**g124 first cell (40 / 40), release belt, 10 cm/s.** Ours with async d8 (400 ms, keeps moving) vs. async d2: −5.0 [−10.0, −0.5] with no exclusion, −3.5 per arm. A 4× longer delay while moving costs ~4 points here; on the standard belt it was much more. The d16 and stop-and-think cells are running.

**g123 partial (36 / 40 clusters, 10 cm/s):** ours vs. SmolVLA at zero latency on the release belt is +21.1 [+13.3, +28.9]. Likely to survive. The verdict waits for 40 / 40 at both speeds.
[tick 2026-11-22 10:37 UTC: analysis + infra, ~25 min]

**g123 verdict (40 / 40 at both speeds; release belt, fresh seeds, no exclusion).** Ours vs. SmolVLA at zero latency:
- 10 cm/s: **+20.5 [+13.0, +28.5]**;
- 5 cm/s: **+16.5 [+9.5, +23.5]**.

The rule (CI > 0 at both speeds) is met, so the SmolVLA win **survives** the release belt. It is a checkpoint comparison, not a speed one.

**g124 slip:** the async d16 cells had delay 16 ≥ plan horizon 16. In async mode that executes nothing (acts 0, episodes run to the 6,000-step wall cap). This is the g90 lesson, which was a checklist line.
- 14 such jobs were killed. The stop-and-think cells are relaunched as g124c (120 jobs).
- `launch.py` now refuses async jobs with delay ≥ 16 for our policy.
- A kill with `pgrep -f` also matched my own shell (memory warns about this). It caused no harm; I re-checked by process name.
[tick 2026-11-22 10:42 UTC: report, ~20 min] **README lead replaced** after the pre-publication independent review (10 fixes applied, reviewer: "publishable after these fixes: yes").
- **The fixes:**
  - TurboVLA at 0.35 s is "ours trails", not "ties", and the Holm family was flagged as post hoc;
  - "ties" became "no significant difference";
  - seed 0 / belt / cell are stated per comparison;
  - the self-imitation +11 at 10 cm/s is restored;
  - the release-belt history was corrected (built 2026-11-18);
  - "mostly reflects" became "contaminated; size pending g124c";
  - the MINERVA win was moved out of the speed item and withdrawn;
  - SmolVLA's ~21 s with its ViT on the NPU was added.
- **Claims table:** new rows "beats TurboVLA CPU-only: withdrawn" and "beats MINERVA: withdrawn"; "beats SmolVLA: supported, both belts".
- `README_lead_draft.md` is kept as the reviewed source.
[tick 2026-11-22 11:15 UTC: experiment, ~10 min] **g125 launched (80 jobs):** the release-belt check of self-imitation, the only positive method result in the lead (item 6). It runs the no-SI base on g121's cells and compares against si3v seed 0. The rule is fixed in the launch note. g124c is at 56 / 120 (sync d2 complete; d8 16 / 40).
[tick 2026-11-22 12:05 UTC: experiment setup, ~50 min] **C27 strong-VLA upper bound set up: π0.5** (`lerobot/pi05_libero_finetuned`, 3.6B params, 7.5 GB, 7.5 GB GPU each).
- **Environment:** LeRobot's pi05 needs a patched transformers (`fix/lerobot_openpi`, 4.53.3) and tokenizers 0.21. Both went into `/SSD/dl_imp_vla/baselines/pi05_site`, which is put first on PYTHONPATH for the server process only, so the main environment is unchanged.
- **Tokenizer:** the checkpoint's `google/paligemma-3b-pt-224` is gated, so the same Gemma tokenizer comes from a public mirror (vocab 257,153, bos 2; standard Gemma ids checked).
- **Loading:** one missing key (`embed_tokens`) is reported on load. The reproduction gate decides whether it matters.
- **Server:** `baselines/serve_pi05.py` on ports 10300-10303 (one per GPU).
- **Gate (g126, 40 jobs, smoke running):** still Spatial, zero latency, 10-step chunks. It must reach ≥ ~94% before any moving comparison.
- **Then:** the release belt, fresh seeds, both speeds, zero latency, vs. ours.
[tick 2026-11-22 12:31 UTC: analysis, ~15 min]
- **g125 verdict: self-imitation survives the release belt.** si3v vs. no-SI, fresh seeds, no exclusion: **10 cm/s +7.0 [+2.0, +12.0]**, 5 cm/s +8.5 [+2.5, +15.0] (40 / 40 each; per arm +7.5 / +6.9). The rule (CI > 0 at 10 cm/s) is met. It is the project's one robust method result. README lead item 6 updated.
- **g126, π0.5 gate (partial, 12 / 40 jobs):** 60 / 60 on still bowls, including tasks 5 and 8 that TurboVLA fails here. The gate is likely to pass.
- **g127 queued** (80 jobs, after g126): π0.5 at zero latency on the release belt vs. ours; rule in the launch note.
[tick 2026-11-22 13:02 UTC: analysis, ~15 min]

**g124c verdict (release belt, 10 cm/s, fresh seeds, no exclusion, 40 / 40 each).** Ours, stop-and-think vs. async d2 (58.0):

| Pause | Success | vs. async d2 |
|---|---|---|
| d2 (0.1 s) | 54.5 | −3.5 [−9.0, +2.0] |
| d8 (0.4 s) | 49.5 | −8.5 [−14.0, −3.0] |
| **d24 (1.2 s)** | **56.0** | **−2.0 [−9.0, +5.0]** |

- On the standard belt, d24 stop-and-think was **11.9%**.
- Without the belt artefact, a 1.2 s pause costs ~nothing at 10 cm/s. The d8 dip is not monotone with delay, so it is not a latency trend.
- The README lead placeholder is filled.

**g126 gate PASSED: π0.5 99.0% (198 / 200)** on still Spatial bowls, including tasks 5 and 8 that TurboVLA fails here. g127 (π0.5 on the moving release-belt cells) has started.
[tick 2026-11-22 14:07 UTC: analysis, ~10 min] **g127, 10 cm/s complete (40 / 40): π0.5 beats ours.** Release belt, fresh seeds, no exclusion: π0.5 at zero latency (E5) 73.5% vs. ours 58.0%, **ours − π0.5 = −15.5 [−22.0, −9.5]** (per arm −15.5 [−23.3, −8.3]).
- **By the rule:** a large VLA has a skill advantage on moving objects. It is not a speed effect, and it is the first measured gain from size in this project.
- 5 cm/s pending. README lead item 5 updated.
- **g128 partial** (15 cm/s, 23 / 40): async d2 vs. stop-and-think d24 is −2.6 [−13.9, +7.8]. So far there is no latency effect even at 15 cm/s.
[tick 2026-11-22 14:38 UTC: analysis + design, ~15 min]

**g128, 15 cm/s complete (40 / 40):** ours, async d2 (0.1 s) vs. stop-and-think d24 (1.2 s), release belt, fresh seeds, no exclusion: **+1.5 [−6.5, +9.5]**. By the rule, latency does **not** matter even at 15 cm/s. 20 cm/s is running.

**g127, 5 cm/s partial (28 / 40):** π0.5 leads again, −10.0 [−18.6, −1.4].

**Proposed main topic (to the user 2026-11-22 ~14:20, awaiting a go): D1, distill π0.5 into the on-board policy by DAgger.**
- **Design (not launched):**
  - New flag `rt_eval_exp.py --label_rport P`: while our policy runs (release belt, speeds 0-15, init states 20-49, belt seeds ≥ 11000), the π0.5 server labels each visited plan state with its own action chunk. It is recorded with our features (the `--rec` path).
  - Fine-tune our head on (our state → π0.5 chunk), mixed 50 / 50 with the demos (`selfimit.py` style), 2 rounds.
- **Rule (to fix at launch):** round-2 head vs. si3v at 10 cm/s, release belt, fresh seeds 5000-8000, no exclusion.
  - **GO:** CI > 0 and ≥ +7 (half the π0.5 gap).
  - **KILL:** < +3 after 2 rounds.
- **Trivial-setting check before the batch** (LOOP checklist): with labels ignored, `--label_rport` must reproduce the g69 reference episode.
[tick 2026-11-22 15:09 UTC: analysis, ~5 min]
- **g127 complete.** π0.5 (zero latency) beats ours at both speeds on the release belt (fresh seeds, no exclusion): 10 cm/s −15.5 [−22.0, −9.5], **5 cm/s −11.5 [−19.0, −4.5]**. README updated.
- **g128, 20 cm/s partial (16 / 40):** −1.2 [−7.5, +5.0]. Still no latency effect.
- g129 (π0.5 at 1.2 s pauses) starts after g127.done.
[tick 2026-11-22 16:12 UTC: analysis, ~5 min] **g128 verdict (40 / 40 both speeds).** Release belt, fresh seeds, no exclusion; ours, async d2 (0.1 s) − stop-and-think d24 (1.2 s):
- 15 cm/s: **+1.5 [−6.5, +9.5]**;
- 20 cm/s: **+2.0 [−2.5, +6.5]**.

By the rule, latency up to 1.2 s does **not** matter at any tested speed (10 / 15 / 20 cm/s). README updated. g129 (π0.5 at 1.2 s pauses) is at 9 / 40.
[tick 2026-11-22 17:57 UTC: research + design + launch, ~60 min] **Novel-topic plan (user: "suggest and test novel topics within 24 h, check related research, no heuristics").**

**Related work, checked today:**
- **VLALagBench** (arXiv 2611.03103, Nov 2026). LIBERO / MuJoCo, π0.5, GR00T N1.7 and MolmoAct2, moving targets up to 0.2 m/s, latency 0-250 ms, sync / lazy / continuous execution.
  - Headline: "100 ms can nearly halve success on moving targets". At 0.1 m/s with 100 ms sync, set-down 71.5 → 40.5 and grasping 86.5 → 74.0.
  - Their grasping target is a bowl carried by a moving cabinet through friction, and the path is "written at every physics substep". The text does not say whether the support keeps moving after the grasp, i.e. the artefact we found.
- **"When Delay Meets Distribution Shift"** (NeurIPS 2026). π0.5 on LIBERO / LIBERO-Plus, +200 ms. Action coverage (chunk length vs. delay) matters more than distribution shift. This matches our C31 chunk finding.
- **DynamicVLA** (2601.22153), the DOM benchmark: latency is framed as the core problem.
- **VLASH** (2512.01031), **RAVEL** (2609.34170), **A2C2**, **RTC**: methods that assume latency matters.

**Our position:** our release-belt result (pausing ≤ 1.2 s costs nothing at 10-20 cm/s for *grasping*) directly contradicts VLALagBench's grasping drop, and the likely reason is testable.

**T1 (science): is VLA latency sensitivity on moving-object *grasping* inflated by post-grasp support motion?**
- g130 (200 jobs, launched): π0.5 (the policy VLALagBench uses), sync latency 0 / 100 / 200 ms, 10 cm/s, fresh seeds, standard belt vs. release belt (g127 = release d0). Plus g129 (release, 1.2 s).
- **Hypothesis:** on the standard belt π0.5 loses at 100-200 ms as VLALagBench reports; on the release belt it does not.
- **Rule:** confound if the difference-in-differences (drop 0 → 200 ms, standard minus release) is > 10 points with cluster-bootstrap CI > 0.
- **Falsified if:** the drop is the same on both belts, i.e. latency genuinely costs π0.5 in grasping.

**T1b (science): where latency *should* matter: a moving destination.**
- g131 (120 jobs, launched): the plate moves on the random belt at 10 cm/s for the whole episode; the bowl is still (VLALagBench's set-down). Ours async d2 vs. stop-and-think d8 / d24.
- **Hypothesis:** placing needs a prediction of where the target will be at release, so latency costs here even though it does not for grasping.
- **Rule:** async d2 − sync d24 (no exclusion) CI > 0 ⇒ latency matters for moving destinations.
- **Falsified if:** no drop.
- **Trivial check passed:** at v = 0, `--move_obj plate` reproduces the baseline's t / acts exactly.

**T2 (method, the principled core):** decompose the 15-point π0.5 – ours gap into perception vs. control (2 × 2: {our features, π0.5 features} × {demo labels, π0.5 DAgger labels}).
- The DAgger labelling flag `--label_rport` is built and passed its trivial check (identical rollout, labels 282 × 16 × 7).
- π0.5 feature extraction is next.
- **Hypothesis to fix at launch:** the gap is mostly control (labels), because our encoder already matches its teacher on still bowls. Then DAgger labels recover ≥ half the gap.

**Combined contribution if T1 / T1b come out as hypothesised:** "latency matters for moving *destinations*, not for grasping moving objects, once a common benchmark artefact is removed", with a design rule for edge boards (T2).
[tick 2026-11-22 19:04 UTC: analysis + T2 setup, ~25 min]
- **g131 (T1b, moving plate), first complete pair (40 / 40):** ours async d2 82.5 vs. stop-and-think d8 80.5, +2.0 [−2.0, +6.5]. No latency cost so far for a moving *destination* either; d24 is partial (5 / 40).
  - **Reading before the verdict:** our plate is large (~10 cm radius) relative to its ±5 cm path, so placing tolerance may absorb the motion. VLALagBench's set-down drop may depend on destination size / speed.
  - If d24 also shows no cost, the next principled test varies the *tolerance*, i.e. a faster plate (20 cm/s), where the plate moves further than its radius during a pause.
- **g129 (π0.5 at 1.2 s pauses), 37 / 40:** −9.2 [−17.8, −0.5] vs. ours (no exclusion). π0.5's lead shrinks from 15.5 (zero latency) but may stay significant.
- **T2 step 1 running:** `baselines/extract_pi05_feat.py` (GPU 2, ~10 min) extracts π0.5's image features for all 52,970 Spatial demo frames: pooled 7 × 7, PCA 64, the same shape as our features. Next: a Spatial-only head trainer for the 2 × 2 cells, and a feature endpoint on the π0.5 server for online evaluation.
[tick 2026-11-22 19:34 UTC: analysis + T2 build, ~40 min]
- **g129 verdict (40 / 40): π0.5 with 1.2 s stop-and-think pauses still beats ours (45 ms):** −9.5 [−17.0, −1.5] (no exclusion; per arm −8.6 [−16.7, +0.2]). Release belt, 10 cm/s, fresh seeds.
  - **By the rule,** a big VLA wins even at ~1 s latency: a board that could run π0.5 in ~1 s per decision would beat our policy.
  - Its lead shrinks from 15.5 (zero latency) to 9.5.
- **T1b partial (31 / 40):** moving plate, d24 vs. async d2 = −3.2 (d24 slightly *better*). So far no latency cost for the moving destination.
- **T2 built:**
  - π0.5 features for 52,970 Spatial frames: 7 × 7 × 64; the 64 PCs keep 88.9% of variance.
  - `baselines/train_t2.py`: our head on Spatial demos, with either feature source; `--dagger` adds π0.5-labelled rollouts.
  - Feature endpoint in `serve_pi05.py`, on port 10310.
  - `rt_eval_exp.py`: checkpoints with `feat='pi05'` fetch features from it.
  - **Demo-only cells training:** val L1 at 20k iterations is ours 0.129 vs. π0.5 features 0.123.
  - **Reference replay** (g69 episode) is running to confirm the harness edit changes nothing for our own checkpoints.
- **T2 rule (fixed now, before any evaluation):** evaluate both demo-only heads at async d2, release belt, 10 cm/s, fresh seeds.
  - **Perception carries part of the gap** if the π0.5-feature head beats the our-feature head with CI > 0.
  - The DAgger cells follow; their labelling server must be dedicated.
[tick 2026-11-22 20:01 UTC: experiment, ~25 min] **T2 cell 1 launched (g132, 160 jobs).**
- **Heads:** our head on Spatial demos with our features (`t2_ours_demo.pt`, val L1 0.124) vs. π0.5 features (`t2_pi05_demo.pt`, 0.124).
- **Cells:** async d2, release belt 10 cm/s and still, fresh seeds. The rule is in the launch note.
- **Reference replay** after the harness edit reproduces g69 exactly (t 282, acts 280).
- **Feature servers:** 4 on ports 10310-10313. `serve_pi05.py` now calls `set_device` before loading; the first 3 extra servers OOM'd because `from_pretrained` staged the model on GPU 0. The "could not remap state dict keys" warning is also printed by the gate-passing server, so it is benign.
[tick 2026-11-22 20:33 UTC: analysis, ~10 min]
- **T1b verdict (g131, 40 / 40 each): hypothesis FALSIFIED at 10 cm/s.** Moving plate (bowl still), ours async d2 − stop-and-think d24 = **−2.0 [−6.0, +2.0]**; d8 +2.0 [−2.0, +6.5]. Latency up to 1.2 s does not cost placing onto a 10 cm/s destination either.
  - The plate (~10 cm radius) moves ±5 cm, so the destination tolerance absorbs it.
  - The pre-stated follow-up is launched: g133, plate at 20 cm/s (80 jobs).
- **g132:** 5 OOM failures (GPUs are crowded by 12 π0.5 servers). Rerun via `rerun_missing` at batch end.
[tick 2026-11-22 21:35 UTC: analysis + launch, ~15 min]
- **T2 cell 1 partial (33 / 40 clusters, 10 cm/s, no exclusion):** π0.5-feature head 54.5 vs. our-feature head 53.9, **+0.6 [−6.1, +7.3]**. So far π0.5's perception adds nothing to our head, so the 15-point gap looks like control, not features. The verdict waits for 40 / 40.
- **T2 cell 2 queued (g134, after g130):** DAgger round 1. The demo-only head drives, π0.5 labels every step (400 episodes, init states 20-49, belt seeds 11000-14000).
- **Rule (fixed now):** train `train_t2 --feat ours --dagger`, then evaluate like g132.
  - **Control carries the gap** if DAgger − demo-only (no exclusion, 10 cm/s) has CI > 0.
  - **≥ +7** recovers half the gap.
- **g133 partial (12 / 40):** plate at 20 cm/s, +3.3 [0.0, +8.3].
[tick 2026-11-22 22:38 UTC: analysis, ~10 min]
- **T1 verdict at 100 ms (40 / 40): no confound by the rule.** π0.5, sync, 10 cm/s, fresh seeds, no exclusion:
  - standard belt 64.5 → 57.5 (drop 7.0);
  - release belt 73.5 → 70.0 (drop 3.5);
  - **difference-in-differences +3.5 [−6.5, +12.5]**, below the 10-point bar (`analysis/t1_did.py`).
  - **Reading:** π0.5 loses a few points to 100 ms latency in grasping on both belts. The artefact may roughly double it, but that is not significant. VLALagBench's grasping drop (12.5 at 0.1 m/s) is not shown to be an artefact.
  - The 200 ms verdict waits for 40 / 40 (37 now).
- **T1b follow-up (g133, 38 / 40):** plate at 20 cm/s, async d2 vs. stop-and-think d24 = −0.5 [−3.7, +2.6]. No latency cost for a moving destination even at 20 cm/s.
- **T2 cell 1 (34 / 40):** +0.0 [−6.5, +6.5]. The π0.5-feature head stalls at 34 clusters because of OOM failures; rerun at batch end.
[tick 2026-11-22 23:09 UTC: analysis, ~10 min] **T1 verdict (40 / 40 at both latencies): no confound by the rule.**

| Latency | Standard belt | Release belt | Difference-in-differences |
|---|---|---|---|
| 100 ms | 64.5 → 57.5 | 73.5 → 70.0 | +3.5 [−6.5, +12.5] |
| 200 ms | 64.5 → 56.0 | 73.5 → 69.0 | **+4.0 [−4.5, +12.5]** |

- π0.5 genuinely loses ~4-5 points to 100-200 ms of latency in moving-object grasping, even without the artefact. The artefact adds ~4 points (n.s.).
- **T1's hypothesis is not supported:** VLALagBench's grasping drop is *not* shown to be an artefact. Reported as a negative result.
- g132r launched (9 lost T2 jobs, GPU 2).
[tick 2026-11-22 23:41 UTC: analysis, ~5 min]
- **T2 cell 1, near-final** (38-39 / 40; 3 OOM losses remain), π0.5-feature head − our-feature head:
  - 10 cm/s: **−1.1 [−6.8, +4.7]**;
  - still: **−8.7 [−13.8, −4.1]**.
  - π0.5's perception does not help our head, and on still bowls it is worse (88.9% of variance kept by PCA-64; pooling to 7 × 7 may lose detail its own head uses).
  - **By the rule** (CI > 0 at 10 cm/s), perception does not carry the gap.
- **T1b at 20 cm/s:** −0.5 [−3.7, +2.6], no latency cost (38 / 40).
- **GPU memory is the binding constraint** (12 π0.5 servers × 7.5 GB). 8 more OOM losses (3 in DAgger collection), to be rerun.
[tick 2026-11-23 00:25 UTC: experiment, ~15 min]
- **T2 cell 2 trained:** `t2_ours_dagger1.pt` = Spatial demos + 37 collection jobs (370 episodes, 55,491 π0.5-labelled frames; 3 jobs lost to OOM), val L1 0.127 on demos.
  - The training script now maps the Spatial-local task id in `--rec` files to the 40-task text index, through `baselines/data/spatial_instructions.json`.
  - Evaluation g136 (80 jobs, same cells as g132) is launching.
- **g135 launched:** π0.5 in our execution mode (async d2, E5), release belt 10 cm/s, fresh seeds. It checks whether π0.5's latency sensitivity is the stop-and-think execution rather than the model.
- **Freed GPU memory:** retired 6 of 8 π0.5 policy servers (10302-10307); GPUs at 16-26 GB.
[tick 2026-11-23 01:02 UTC: analysis + experiment design, ~25 min]
- **T2 cell 2 verdict (g136 vs. g132, fresh seeds, async d2, release belt).** 39 / 40 clusters at 10 cm/s; the 40th g132 cluster (sc8000 t8) was lost to GPU OOM and is rerunning on cuda:2. Still bowls: 40 / 40.
  - 10 cm/s, no exclusion (pre-registered): DAgger − demo-only **+6.7 [+0.5, +12.8]** (61.0 vs. 54.4). per_arm +11.4 [+4.2, +18.7].
  - Still bowls: **+7.0 [+2.0, +13.0]** (99.0 vs. 92.0). This equals π0.5's own 99.0 on still bowls (g127).
  - The gap to π0.5 at 10 cm/s, same seeds: demo-only −19.0 [−25.1, −13.3] (39 clusters); DAgger −14.0 [−21.0, −7.5] (40).
  - **By the rule** (CI > 0): something in the DAgger data carries part of the gap.
  - **Half recovery is not reached.** +6.7 is below the +7 mark. The +7 mark was half of the then-estimated ~14-point gap. Against the measured 19-point gap, DAgger closes ~35%.
  - Final numbers follow once the OOM cluster lands.
- **Constructive criticism of my own design: g136 does not isolate "control".** The DAgger arm adds two things at once: (a) 55k frames of on-policy, moving-belt states, and (b) π0.5's action labels on them. Until (a) is controlled, "control carries the gap" is unproven. A gain from (a) alone would be a data-coverage effect, which our SI result already suggests is real (+7 on the release belt).
- **g137 = label-source control (the missing cell of a 2 × 2: states {demo, on-policy} × labels {self, π0.5}).** Same 370 rollouts, same frames and recipe. Only the action labels change.
  - `train_t2.py --dagger_lbl self`: our own executed actions (next 16 steps, clamped at episode end), all 370 episodes.
  - `--dagger_lbl self_ok`: the 276 successful episodes only (74.6%). This is self-imitation restricted to the same states.
  - Evaluation identical to g136: 160 jobs, 10 cm/s + still.
  - **Rule (fixed now, before any g137 result exists):**
    - "π0.5's labels carry the DAgger gain" if t2dagger − t2self_ok (no exclusion, 10 cm/s) has CI > 0.
    - "On-policy states carry it" if that CI includes 0 and t2self_ok − t2ours has CI > 0. Then the T2 "control" reading is withdrawn and the result is a data-coverage effect.
    - Inconclusive otherwise. The all-episode `self` arm is descriptive: it shows whether failure labels hurt.
  - **Hypothesis at launch:** labels matter, i.e. t2dagger > t2self_ok by ≥ 4. Reason: π0.5's chunks correct the late closes behind 26% of never-lifted episodes, and self-labels cannot.
  - Training is running on cuda:2 (`t2_ours_self1.pt`, then `t2_ours_selfok1.pt`, ~10 min each). Launch next tick through launch.py after the smoke check.
[tick 2026-11-23 01:31 UTC: analysis + launch, ~10 min]
- **CORRECTION: the T2 cell 2 verdict at 10 cm/s reverses at 40 / 40 clusters.** The OOM-lost cluster (sc8000 t8) landed.
  - DAgger − demo-only, no exclusion (pre-registered): **+5.5 [−1.0, +12.0]**. The CI includes 0, so **by the rule the rollout data does NOT carry part of the gap at 10 cm/s**. per_arm is +10.3 [+3.0, +18.1], but that is not the pre-registered arm.
  - The 01:02 entry ("+6.7 [+0.5, +12.8], CI > 0") came from 39 complete clusters. §4d.3 allowed it, but one cluster moved the bound from +0.5 to −1.0, so a verdict on a CI bound that close to 0 was premature.
  - Still bowls (40 / 40, unchanged): **+7.0 [+2.0, +13.0]**, reaching π0.5's 99.0. This cell is supported.
  - Same-seed gap to π0.5 at 10 cm/s: −19.5 [−25.5, −13.5].
  - T2 cell 1 at 40 / 40: π0.5 features − ours **−2.5 [−8.5, +3.5]** at 10 cm/s, **−8.5 [−14.0, −4.0]** still. The conclusion is unchanged: perception does not carry the gap.
- **g137 launched** (160 jobs; smoke OK). Both checkpoints trained:
  - `t2_ours_self1.pt`: 55,491 frames, val L1 0.126;
  - `t2_ours_selfok1.pt`: 28,983 successful-episode frames, val L1 0.126.
  - **Rule amendment, made before any g137 data exists:** the same test also applies to the still-bowl cell, because still bowls are now the only cell where DAgger has a supported gain. Still bowls: labels carry it if t2dagger − t2self_ok CI > 0.
[tick 2026-11-23 02:02 UTC: infra, ~8 min]
- **g135 lost 7 jobs (sc8000 t3-t9).** π0.5 servers 10300 / 10301 reached their `timeout 14h` at ~01:47 UTC mid-batch.
  - This is the "baseline server lifetimes" checklist line that I did not apply when launching g135 at 00:14: the servers had ~1.5 h left for a ~2 h batch.
  - Rerun: `g135r.sh` on the idle servers 10310-10313 (20 h timeouts, expire ≥ 16:30 UTC), one sequential chain per server.
- **g137: 3 jobs hit GPU OOM** (t2self_rand_v10 sc7000 t7, t2self_tri_v0 sc6000 t1, sc5000 t8). Rerun when the batch ends. 129 / 160 done.
[tick 2026-11-23 02:36 UTC: analysis + launch, ~12 min]
- **g135 verdict (40 / 40; π0.5 in OUR execution, async d2 E5, release belt 10 cm/s, fresh seeds).** No exclusion:
  - vs. its sync d0 (g127): **−6.0 [−12.0, −0.5]** (67.5 vs. 73.5);
  - vs. its sync d2 (g130): −2.5 [−8.5, +3.5].
  - **By the rule** ("execution" if async d2 ≈ sync d0 while sync d2 drops), π0.5's latency loss is **not** an artefact of stop-and-think. It loses ~6 points at 100 ms even when acting during inference with time-aligned chunks.
  - Combined with T1 (no belt-artefact confound): **π0.5's latency sensitivity is a property of the model**, at 100 ms, in both execution modes.
- **Our policy:** ~0 cost up to 1.2 s (g124c / g128). This makes a real asymmetry, and the obvious candidate cause is ours.
  - si3v is self-imitated on its own rollouts, which were collected under deployment delay. It may have learned delay compensation that demo-only policies (π0.5, our base) never see.
  - Literature: VLASH and "When Delay Meets Distribution Shift" train *with* simulated delay. Self-imitation that acquires robustness for free from deployment rollouts would be a different mechanism.
- **g138 (launching): does SI confer latency robustness?** si3v vs. the no-SI base, release belt 10 cm/s, fresh seeds, sync d0 / sync d24 (+ async d2 from g121 / g125). 120 jobs.
  - **Rule (fixed before data):** SI confers latency robustness if DiD = (nosi d0 − nosi d24) − (si d0 − si d24), no exclusion, cluster bootstrap, has CI > 0.
  - **Hypothesis:** yes, DiD ≥ +5.
  - **Pre-mortem:** if the base is also flat, latency robustness comes from our architecture / E8 chunking rather than SI. The next cell would then be π0.5 at E8, or our head with π0.5's E5.
- g137 reruns (20 OOM jobs) are running on cuda:0 / cuda:2.
[tick 2026-11-23 03:08 UTC: analysis + launch, ~10 min]
- **g137 verdict (T2 label-source control, 40 / 40 after the OOM reruns).** Same 370 rollouts and frames; only the labels differ. No exclusion:

| cell | π0.5 labels (g136) | self labels, successes only | self labels, all | demos only (g132) |
|---|---|---|---|---|
| still bowls | **99.0** | 91.0 | 89.5 | 92.0 |
| 10 cm/s | 59.5 | 55.5 | 53.0 | 54.0 |

  - **Still bowls:** π0.5 labels − self_ok = **+8.0 [+3.0, +14.0]**; self_ok − demo = −1.0 [−5.0, +3.0]. **By the rule, π0.5's labels carry the still-bowl gain.** On-policy states alone add nothing.
  - **10 cm/s:** π0.5 labels − self_ok = +4.0 [−3.5, +11.0]; self_ok − demo = +1.5 [−5.5, +8.0]. **Inconclusive by the rule.** π0.5 labels − self(all) = +6.5 [−0.5, +13.5].
  - **Reading:** the useful ingredient is π0.5's actions, not the extra states. That is what the T2 "control" hypothesis predicted. It is shown where the student fails on the teacher's own easy distribution (still bowls 92 → 99), and not yet shown on the moving belt.
  - Self-labels from failed episodes hurt slightly (−2.5 still, −1.0 at 10 cm/s), as expected.
- **g139 launched: DAgger round 2.** Theory (Ross et al. 2011): the DAgger guarantee needs iteration under the *learner's* distribution, and round 1 labelled the demo-only policy's states.
  - Setup: `t2_ours_dagger1.pt` drives, π0.5 servers 10310-10313 label. Same recipe as g134, belt seeds 15000-18000, 40 jobs.
  - Then retrain on rounds 1 + 2 and evaluate as g136.
  - **Rule (fixed before data):** GO if dagger2 − dagger1 (no exclusion, 10 cm/s) ≥ +3 with CI > 0. Kill if < +3.
[tick 2026-11-23 03:58 UTC: analysis, ~10 min]
- **g138 verdict (SI → latency robustness), 40 / 40.** Release belt 10 cm/s, fresh seeds, no exclusion. New script `analysis/did4.py` (generic 2 × 2 DiD, cluster bootstrap, refuses partial arms).

| arm | sync d0 | sync d24 (1.2 s) | drop |
|---|---|---|---|
| no-SI base | 51.5 | 48.5 | +3.0 |
| si3v (d24 from g124) | 53.5 | 56.0 | −2.5 |

  - **DiD +5.5 [−1.0, +11.5]. By the rule (CI > 0), NOT supported.** The point estimate matches the ≥ +5 hypothesis, but the base model is itself nearly latency-insensitive (−3 at 1.2 s), so SI is not needed for robustness.
  - Base async d2 (g125) = 51.0, also flat.
- **So the asymmetry is between models, not between training methods:**
  - π0.5 loses 6.0 at 100 ms (g135);
  - our heads lose ≤ 3 at 1.2 s, with or without SI.
- **Criticism of the obvious reading ("small policies are latency-robust"):** our heads also score ~20 points lower at zero latency. A competing explanation, grounded in control theory:
  - The delay margin of a feedback loop falls as its gain rises.
  - A policy that barely uses the current observation (low closed-loop gain, near open-loop replay of the demo trajectory) is both insensitive to delay *and* bad at tracking a moving object.
  - A high-gain policy (π0.5) tracks well and pays for delay.
  - This predicts a measurable quantity: **observation gain** = how much a policy's action changes when only the object's position changes. It should be higher for π0.5 than for ours, and should predict the latency drop across policies (π0.5, ours, base, TurboVLA, MINERVA).
- **Proposed probe (cheap, no training): counterfactual observation gain.**
  - At recorded states, render the same scene with the bowl displaced by ±2 cm along the belt axis (set the object pose, re-render), keeping robot state and history fixed.
  - Query each policy and measure ‖Δ action chunk‖ / 2 cm.
  - **Rule to fix before running:** "gain explains latency sensitivity" if the policy ranking by gain matches the ranking by latency drop (from g135, g138, g130 and earlier TurboVLA cells), with π0.5 highest.
  - Decision value: it would turn "fast beats big" (dead) into a mechanistic latency–tracking trade-off with a design consequence: delay-aware gain scheduling.
[tick 2026-11-23 04:25 UTC: design, ~20 min]
- **Correction to 03:58:** the "observation-gain probe" already exists. `rt_gate/track_gain.py` (Nov 12; PART2_LEARNING.md "Mechanism probe 1"):
  - our heads' tracking gain is 0.04-0.07 at step 5 and 0.13-0.18 at step 30;
  - none aim ahead.
  - It was never run on π0.5, which is the cell that matters now.
- **g140 = tracking gain of π0.5 vs. our heads.** `track_gain_rep.py`: same probe, with plans averaged over 4 noise draws for the remote policy (π0.5's server noise cannot be seeded; sp is seeded and unchanged).
  - Policies: si3v, no-SI base, t2_ours_demo, t2_ours_dagger1, π0.5.
  - Tasks 0-9 × 5 episodes, scene seed 5000 / init0 0 (fresh, still scene; the probe exits before the belt loop). 50 jobs.
  - **Rule (fixed before data):** "low tracking gain explains our heads' latency insensitivity" if π0.5's gain16 at T = 30 exceeds the largest of our four heads by ≥ 2×, and the difference has a task-cluster bootstrap CI > 0. Otherwise the asymmetry is not a gain effect, and I drop the gain-scheduling / response-matching direction.
  - Secondary, descriptive: does DAgger raise the gain (dagger1 vs. demo)?
  - **Hypothesis:** yes, π0.5 gain ≥ 0.4 vs. ours ≤ 0.18.
  - **Caveat, stated now:** RemoteP sends only the current frame, so π0.5's lead16 (aim-ahead) is 0 by construction.
- If the rule passes, the next step is a candidate method: **response-matching distillation**. Train the small head so its plan's displacement response, d plan / d object position (finite differences on rendered displaced scenes), matches π0.5's, on top of action matching.
  - Its Sobolev-training ancestor (Czarnecki et al. 2017) matched input gradients for distillation in general. Applying it to an observation→action Jacobian w.r.t. object pose for VLA distillation is, as far as I know, new; a literature check is needed before claiming it.
[tick 2026-11-23 05:23 UTC: experiment, ~10 min]
- **g139 (DAgger round 2 collection) complete:** 40 / 40, 400 episodes, π0.5-labelled.
  - `t2_ours_dagger1.pt` driving succeeded on **84.2%** of collection episodes (speeds 0 / 5 / 10 mixed, init states 20-29). The demo-only driver of round 1 succeeded on 74.6%. Descriptive only: different belt seeds, training init states.
  - Training `t2_ours_dagger2.pt` on rounds 1 + 2 (same recipe, 50 / 50 demo / DAgger), cuda:0. Evaluation g141 (80 jobs, same cells as g136) launches next tick.
  - Rule unchanged from 03:08: GO if dagger2 − dagger1 ≥ +3 at 10 cm/s with CI > 0.
- **g140 running.** π0.5 smoke (1 episode, task 0): gain16 0.19 / 0.16 / −0.10 at T = 5 / 30 / 50.
  - π0.5's lead16 should be 0 by construction (one frame), but it reads −0.19 / +0.07 / −0.10. That is the noise floor of a 4-draw average.
  - **Pre-stated now, before g140 data:** the gain comparison uses the lead16 spread as the noise yardstick. A per-policy mean gain below 2 × SD(π0.5 lead16) / √n is not distinguishable from 0.
[tick 2026-11-23 06:01 UTC: analysis + launch, ~15 min]
- **g140 verdict (tracking gain, 10 / 10 tasks × 5 episodes, still scenes, fresh seed 5000).** gain16 = planned-path shift per unit object shift (1 = follows fully). Noise yardstick at T = 30: 0.022.

| policy | T = 5 | **T = 30 (approach)** | T = 50 |
|---|---|---|---|
| π0.5 | 0.169 | **0.343** | 0.017 |
| si3v (shipped) | 0.049 | 0.092 | 0.024 |
| no-SI base | 0.050 | 0.100 | 0.059 |
| t2_ours_demo (Spatial-only head) | 0.096 | 0.155 | 0.130 |
| **t2_ours_dagger1** (+ π0.5 labels) | 0.126 | **0.316** | 0.038 |

  - **By the rule** (π0.5 ≥ 2 × the best of our four heads, CI > 0): **NOT SUPPORTED.** The best of our heads is the DAgger head, at 0.316 vs. π0.5's 0.343: +0.027 [−0.051, +0.112].
  - **What the data does say:**
    - π0.5's approach-phase gain is 3.4-3.7× our deployed heads' (0.343 vs. 0.092-0.100).
    - **DAgger with π0.5's labels doubled our head's gain** (0.155 → 0.316), to π0.5's level. Distillation transferred the teacher's *closed-loop gain*, which fits g137: labels, not states, carry the still-bowl gain.
    - The Nov 12 numbers for our deployed heads (0.13-0.18 at T = 30) reproduce roughly (0.09-0.10).
  - SI does not raise the gain (si3v 0.092 vs. base 0.100).
- **This turns the cross-model asymmetry into a within-architecture causal test, g142.** Same head, same encoder, same demos; the DAgger labels changed the gain.
  - Control theory (delay margin falls as loop gain rises) predicts that the high-gain DAgger head pays for delay the way π0.5 does, while the demo head does not.
  - Cells: t2_ours_demo vs. t2_ours_dagger1, sync d0 / sync d24 (1.2 s), release belt 10 cm/s, fresh seeds. 160 jobs, chained after g141.
  - **Rule (fixed before data):** gain causes latency sensitivity if DiD = (dag1 d0 − dag1 d24) − (demo d0 − demo d24), no exclusion, has CI > 0.
  - **Hypothesis:** DiD ≥ +5.
  - **If supported:** a design consequence. Distilling from a big model buys tracking at the price of delay robustness, and the fix is gain scheduling by latency: a delay-conditioned head, or blending the action chunk toward lower gain as the measured delay grows.
  - **If not:** gain and delay sensitivity are separate, and π0.5's sensitivity needs another explanation.
[tick 2026-11-23 06:22 UTC: analysis + launch, ~10 min]
- **g141 verdict (DAgger round 2, 40 / 40, no exclusion):** dagger2 − dagger1 at 10 cm/s = **+4.0 [−2.0, +10.0]** (63.5 vs. 59.5). Still bowls: 99.0 vs. 99.0.
  - **By the 03:08 rule** (GO: ≥ +3 *and* CI > 0; kill: < +3), this is **neither GO nor kill**. The point estimate clears +3, but the CI includes 0. The rule left this zone undefined, which is a design flaw: with SE ≈ 3, a +3 increment can never have CI > 0.
- **Post-hoc (labelled as such):** cumulative two rounds vs. demo-only = **+9.5 [+3.5, +15.5]** (54.0 → 59.5 → 63.5, monotone).
  - The gap to π0.5 at 10 cm/s went from −19.5 to −10.0 [−16.5, −4.0]: about half closed.
  - Post-hoc because no rule named this comparison. Round 3 makes it confirmatory.
- **g143 launched: DAgger round 3 collection.** `t2_ours_dagger2.pt` drives, π0.5 servers 10310-10313 label (9 h of server life left vs. a ~3 h batch). Belt seeds 19000-22000, 40 jobs, P 12 (CPU budget with g142 running).
  - **Rules (fixed before data), with the power problem fixed:**
    - **(a) Confirmatory:** dagger3 − demo-only (no exclusion, 10 cm/s, fresh eval seeds as g132) has CI > 0. This confirms the cumulative DAgger effect.
    - **(b) Continue to round 4** only if dagger3 − dagger2 ≥ +3 (point estimate; increments are underpowered by design, stated now).
    - **(c) Stop iterating** if (b) fails. The method's ceiling is then whatever round 3 reaches.
  - **Prediction:** dagger3 ≈ 66-68 (gap ≈ −6).
[tick 2026-11-23 07:53 UTC: analysis, ~10 min]
- **g142 verdict (gain → latency, within one architecture; 40 / 40, release belt 10 cm/s, fresh seeds, no exclusion):**

| head (tracking gain, g140) | sync d0 | sync d24 (1.2 s) | drop |
|---|---|---|---|
| t2_ours_dagger1 (0.316) | 60.0 | 58.0 | +2.0 |
| t2_ours_demo (0.155) | 51.5 | 48.5 | +3.0 |

  - **DiD −1.0 [−9.0, +7.0]. By the rule, NOT SUPPORTED:** doubling the tracking gain did not make our head latency-sensitive. The control-theory account (delay margin falls as gain rises) does not explain π0.5's −6 at 100 ms.
  - Hypothesis (DiD ≥ +5) falsified.
  - **Practical consequence (positive):** DAgger from π0.5 buys tracking and success without the delay cost. At the Pi's real latency (1.2 s per decision), the DAgger head is still behind π0.5 run with the same pause (g129): **−9.5 [−15.0, −4.5]** (58.0 vs. 67.5).
  - Reproducibility check (same cells as earlier runs; the code paths differ, sync d0 vs. async d2): dag1 60.0 vs. g136's async d2 59.5; demo 51.5 vs. g132's 54.0. Consistent.
- **π0.5's latency sensitivity is now unexplained.** Ruled out: the belt artefact (T1), stop-and-think execution (g135), tracking gain (g142). Remaining candidates, none tested:
  - (i) π0.5 sees only the current frame, while our heads see two frames. But a stale pair is no fresher than a stale single frame, so this is unlikely.
  - (ii) Its 50-step chunk executed 5 at a time, versus our 16 / 8.
  - (iii) Out-of-distribution observation timing: π0.5 was fine-tuned on demos at exactly 0 latency, while our DAgger / SI heads saw rollouts with d = 2. But t2_ours_demo saw only demos too and is insensitive, so this is weakened.
  - I will not chase this further: it is a property of a baseline, not of our method, and the decision it fed (is the gain → latency trade-off a design rule?) is settled: no.
- **g144 plan (round-3 evaluation; written now, before g143 finishes):** add a sync d24 arm for dagger3, so the deployment-latency comparison against π0.5 (g129, 67.5) is pre-registered.
  - **Rule:** report dagger3 sync d24 − π0.5 sync d24 with its CI.
  - **"DAgger closes the deployment gap"** if that CI includes 0 *and* the point estimate is ≥ −3.
[tick 2026-11-23 08:25 UTC: experiment, ~10 min]
- **Training-seed replication of the DAgger claim** (criticism 1 of the 08:00 topic answer: every T2 head is seed 0). Training `t2_ours_demo_s{1,2}` and `t2_ours_dagger2_s{1,2}` (rounds 1 + 2 data, same recipe) on cuda:0, ~40 min.
  - **Scope:** this replicates head *training* only. The DAgger data was collected by the seed-0 heads, so collection is not replicated, and I say so.
  - Evaluation (g145): 4 checkpoints × 40 jobs at 10 cm/s, same cells as g132 / g141. Launched after g143's collection frees CPU.
  - **Rule (fixed before data):** the DAgger effect replicates across training seeds if mean over seeds 0-2 of (dagger2_s − demo_s), at 10 cm/s with no exclusion, has a (cluster × seed) bootstrap CI > 0, *and* each seed's point estimate is > 0.
- g143: 32 / 40.
[tick 2026-11-23 08:27 UTC: design]
- **P3 design: response-matching distillation (RMD), at equal teacher budget.**
  - **Constraint found:** we have no LIBERO sim states for the demos (only lerobot parquet, no hdf5), so displaced scenes cannot be rendered offline from demos. They must be rendered during a rollout, as the g140 probe does.
  - **Collection** (new `rt_eval_exp` flag, planned `--rmd K`): the demo-only head drives (same as DAgger round 1). Every 4th step, the bowl is displaced by δ ∈ {−2, −1, +1, +2} cm in a frozen copy of the scene, rendered, and π0.5 labels each displaced frame. Then the scene is restored and the rollout continues.
    - Teacher queries per kept step: 5 (1 + 4). Over the episode that is 1.25 × DAgger round 1's per-step labelling, so collection is sized to match DAgger round 1's total π0.5 queries (≈ 55k).
  - **Loss:** flow matching on (displaced obs → π0.5 chunk), i.e. data augmentation with teacher labels.
    - Plus the explicit term: ‖(a_s(δ) − a_s(0)) − (a_T(δ) − a_T(0))‖² on the first 8 actions, using the student's denoised chunk with shared noise. That is a Sobolev / finite-difference Jacobian match.
    - Augmentation-only is the ablation.
  - **Comparison at equal teacher queries (the principled question):** is a teacher query worth more spent on *new states* (DAgger) or on *counterfactual displacements of the same state* (RMD)?
  - **Rule to fix at launch:** RMD − DAgger round 1 (no exclusion, 10 cm/s, same eval cells) has CI > 0 → RMD wins. CI < 0 → state coverage wins. Inside ±3 → equivalent: report the tie together with each method's cost.
  - Secondary: tracking gain via the g140 probe.
  - **Prior art to check before claiming novelty:** Sobolev training (Czarnecki 2017); counterfactual data augmentation for imitation (e.g. MimicGen-style object displacement); Jacobian / feature-gradient distillation in vision. Only the combination (teacher Jacobian w.r.t. object pose, for VLA → small policy) may be new.
[tick 2026-11-23 09:00 UTC: launch, ~8 min]
- **g143 complete:** 400 episodes, π0.5-labelled; dagger2 driving succeeded 78.0% (r2: 84.2%, r1: 74.6%; different belt seeds, descriptive only). `t2_ours_dagger3.pt` (rounds 1-3) training on cuda:0.
- **Seed checkpoints trained** (demo_s1 / s2, dagger2_s1 / s2). **g145 launched** (160 jobs).
- **g144 jobs written** (120): dagger3 at async d2 10 cm/s + still (g141 cells), plus sync d24 10 cm/s (g142 cells). Launch when the checkpoint exists. Rules: (a) / (b) / (c) from 06:22, and the deployment-latency rule from 07:53.
[tick 2026-11-23 09:05 UTC: implementation, ~20 min]
- **RMD collection implemented** as `rt_eval_exp.py --rmd=D1,D2,..` (cm; use the = form, because a leading minus is read as a flag) and `--rmd_every N` (default 4).
  - With `--rec` and `--label_rport`: before the lift, every N steps, the target is displaced by each delta in a frozen copy of the scene. One gripper-holding no-op step renders it.
  - Saved for each displaced frame: our features and π0.5's chunk. Then the exact sim state is restored.
  - New npz keys: rF, rlbl, rix (index of the undisplaced record of the same step), rd.
  - **Off by default.** The g69 reference replay (expect t 282 / acts 280) and a 1-episode RMD smoke are running.
- **Training plan (v1 = augmentation form):** flow matching on (displaced features, used for both history slots → π0.5 chunk). This is mixed with the DAgger-style undisplaced records and the demos.
  - The explicit Jacobian-difference term is deferred to v2. With flow matching it needs shared-noise denoising through the ODE, so v1 tests whether teacher-labelled counterfactuals carry the gain at all.
  - **Caveat:** a displaced frame used as both history slots is a still object. That is off-distribution for moving-belt states.
[tick 2026-11-23 09:07 UTC: launch]
- **Checks passed:**
  - g69 reference replay with the edited harness: **t 282 / acts 280**, exact.
  - RMD smoke (1 episode): 74 records, 40 displaced frames (10 kept steps × 4 deltas), keys as designed. The teacher's chunk shifts +0.165 action units per cm of bowl displacement, i.e. it responds.
- **g146 launched: RMD collection.** The g134 (DAgger round 1) job lines exactly, with `--rmd=-2,-1,1,2` added. Same driver (t2_ours_demo), same seeds and init states, so the visited states should reproduce round 1's (to be checked: `st` arrays equal to r1's). π0.5 servers 10310-10313, ~6.5 h of life left.
- **Rule (fixed before data): equal teacher budget, same visited states.**
  - **DAgger arm** = t2_ours_dagger1 (existing): 55,491 queries, all on visited states.
  - **RMD arm:** whole episodes taken in a fixed order (sorted file names) until base + displaced queries reach 55,491. Fewer states, each with displaced counterfactuals. Same training recipe; displaced samples are mixed into the DAgger half of each batch.
  - **Eval:** g136 cells (10 cm/s async d2 + still, fresh seeds).
  - **Verdicts:**
    - RMD − DAgger1, no exclusion, 10 cm/s: CI > 0 → **counterfactual queries are worth more**;
    - CI < 0 → **state coverage is worth more**;
    - else equivalent.
  - **Secondary:** tracking gain of the RMD head (g140 probe); hypothesis > 0.316.
  - **Hypothesis:** RMD ≥ DAgger1 + 4 at 10 cm/s, because the displacement queries target exactly the response that g140 showed transfers.
[tick 2026-11-23 09:36 UTC: check]
- **RMD state-matching check (4 / 40 files): the rollouts do NOT reproduce round 1 exactly.**
  - Lengths: 986 vs. 989, 1422 vs. 1428, 1465 vs. 1687, 1690 vs. 1695.
  - Success matches in 3 of 4 files.
  - **Cause, most likely:** restoring the flattened sim state does not restore everything the one rendered no-op step touched (controller / gripper internal state, MuJoCo warm-start). The divergence is small per step but compounds.
  - **Consequence:** the claim "same visited states" is withdrawn. RMD's states come from the same driver, seeds and init states (same distribution), but they are not identical. The equal-budget comparison stands as designed. The pairing is distributional, not exact, and the verdict will say so.
  - The harness without --rmd is unaffected (g69 replay exact).
- [2026-11-23 09:36 UTC] `train_t2.py --rmd_budget Q` implemented: whole files are taken in sorted order until base + displaced queries reach Q; displaced records use themselves as the history frame. Smoke OK (1 file: 986 base + 492 displaced). Without the flag, the history indexing and RNG use are unchanged.
[tick 2026-11-23 10:07 UTC: analysis]
- **g145 verdict (training-seed replication; 40 / 40 clusters per arm, 10 cm/s, no exclusion; `analysis/seeds_g145.py`):**

| training seed | demo-only | DAgger (2 rounds) | diff |
|---|---|---|---|
| 0 (g132 / g141) | 54.0 | 63.5 | +9.5 |
| 1 | 54.0 | 61.0 | +7.0 |
| 2 | 55.0 | 64.0 | +9.0 |

  - **Mean +8.5 [+5.2, +11.8]** (cluster × seed bootstrap), every seed > 0. **By the rule: REPLICATES.**
  - The post-hoc two-round DAgger effect (+9.5) is not training-seed luck.
  - **Limits:** collection was not replicated (rounds collected by seed-0 heads), and the bootstrap over only 3 seeds is coarse. The per-seed spread is small (7.0-9.5), and the demo-only heads are very stable (54-55).
[tick 2026-11-23 10:38 UTC: analysis]
- **g144 verdicts, rules (a)-(c)** (the 10 cm/s and still arms are complete, 40 / 40; the sync d24 arm is 16 / 40 and its rule waits):
  - **(a) Confirmatory:** dagger3 − demo-only = **+7.0 [+1.5, +12.0]** (61.0 vs. 54.0). **CONFIRMED.** DAgger from π0.5 beats demo-only at 10 cm/s, now on a pre-registered comparison.
  - **(b)** dagger3 − dagger2 = **−2.5 [−8.5, +3.0]**, below +3. **(c) Stop iterating:** no round 4.
  - Still bowls: 99.0 (unchanged).
  - Gap to π0.5 at 10 cm/s: −12.5 [−18.5, −7.0].
- **Trajectory over rounds** (seed 0): 54.0 → 59.5 → 63.5 → 61.0. DAgger saturates after ~2 rounds at ~61-64, about 8 points over demo-only, leaving a ~10-12 point gap. My prediction of 66-68 is falsified.
- **Criticism of my recipe, not only of the method:** the batch is a fixed 50 / 50 demo / DAgger mix. As rounds add data, each round's states get a smaller share, and the demos' weight never falls. A plateau is therefore *also* what a recipe ceiling would produce.
  - **Candidate test:** DAgger-only, or a mix weighted by recency.
  - **Not queued:** it is incremental tuning, and the novel-method slot goes to RMD.
[tick 2026-11-23 11:03 UTC: user goal + related research]
- **User goal (/goal, 2026-11-23 ~10:40 UTC, 24 h):** "suggest, test novel topics, methods and ideas with PoC for our project for 24 hours, check related research, be constructive criticism, do not use heuristics". Window runs to ~2026-11-24 10:40 UTC.
- **Related-research check for the current method line** (searched today; sources listed in REVIEW):
  - **DAgger-distilling a VLA is not new.**
    - DreamVLA (arXiv 2611.10872): GR00T teacher, DAgger, gains rising over rounds, k = 3 best.
    - Humanoid Horizon (2610.08320): RL teacher → VLA student.
    - Refined Policy Distillation (2503.05833): VLA → RL student.
    - VLA-AD (2605.16241): VLA → small student, offline.
    - So "DAgger from a VLA into a small student works" is **not our contribution**.
    - **Ours that is new, as far as found:** the decomposition (perception vs. labels vs. states), the tracking-gain mechanism, the latency-neutrality result, and the plateau at ~2 rounds. DreamVLA found k = 3 best; we found saturation at 2. Worth stating as a contrast.
  - **Caveat paper:** "Do As I Do, Not As I Say" (2610.20989). On-policy distillation inherits the teacher's failure modes, and filtering teacher labels for completeness recovers much of it.
    - This gives a **principled, non-heuristic next test for the plateau:** label filtering by the teacher's own success. Only keep π0.5 chunks from states where π0.5, rolled out from that state, would succeed. That costs rollouts, so it is not a PoC candidate yet.
  - **Counterfactual displacement for moving objects already exists:** SIDO (2607.27890, "Static In, Dynamic Out").
    - Static demos are augmented with random object displacements, and the *actions are morphed analytically* (H-SIDO: a linear ramp so the hand-object pose is kept; DynaSIDO: MPPI with a learned dynamics model).
    - It needs an object-pose input and a pose predictor (FoundationPose and a CAD model in the real world). It edits only the pose channel, not the images.
    - Results: Stack x-axis 0.15 → 0.90 in sim; real gantry 0.35 → 0.55 at 1.5 cm/s.
    - **Differences from RMD:** RMD renders *images* of the displaced scene and gets labels from a *teacher* (π0.5), with no pose estimator or analytic morphing. So the precise claim must be "teacher-labelled image counterfactuals, vs. analytic morphing".
  - **Theory:**
    - Sobolev training (Czarnecki 2017) and Jacobian matching (Srinivas & Fleuret 2018): matching input Jacobians ≡ distillation with input noise. So RMD's augmentation form is the noise-equivalent of Jacobian matching, not a heuristic.
    - **TaSIL** (Pfrommer et al. 2022): matching the expert's derivatives gives closed-loop imitation guarantees under incremental stability. This is the control-theoretic reason derivative (response) matching should beat value-only imitation at equal data.
    - RMD is TaSIL's idea applied w.r.t. object pose, with images and a VLA teacher.
- **Added PoC arm, motivated by SIDO: RMD-analytic (teacher-free).** Same g146 frames. Displaced labels = our own executed next-16 actions plus an H-SIDO ramp that moves the hand by δ over the chunk (δ / (16 × 0.0127 m per unit) on action axis 1). No new collection.
  - **Rule (fixed now, before any RMD result):**
    - "teacher counterfactuals beat analytic morphing" if RMD(teacher) − RMD(analytic), no exclusion, 10 cm/s, has CI > 0;
    - "the teacher is unnecessary" if the CI includes 0 and RMD(analytic) − demo-only has CI > 0;
    - else inconclusive.
- [2026-11-23 11:04 UTC] **RMD-analytic implemented** (`train_t2.py --rmd_lbl analytic`, smoke OK). Clarifications fixed before data:
  - **Both RMD arms** keep π0.5 labels on the undisplaced records. Only the displaced records' labels differ (teacher vs. analytic).
  - **Scale note:** the analytic ramp is full following, i.e. the hand moves by δ at chunk end, which is gain 1 at 16 steps. In the smoke file, π0.5's 8-step response was ~0.02 units / step / cm vs. the ramp's ~0.05, i.e. π0.5 follows about 0.4 as much. If analytic loses, over-following is a candidate cause. That is stated now, not after.
[tick 2026-11-23 11:06 UTC: analysis + launch]
- **g144 deployment-latency verdict (40 / 40):** dagger3 with 1.2 s stop-and-think vs. π0.5 with the same pause (g129): **−7.0 [−11.5, −3.0]** (60.5 vs. 67.5).
  - **By the rule** ("closed" if the CI includes 0 and the point is ≥ −3): **NOT closed.**
  - DiD (descriptive; same 4 arms): dagger3 drops 0.5 with the pause, π0.5 6.0 → −5.5 [−12.5, +1.0]. Our head keeps its latency-insensitivity after 3 DAgger rounds.
  - At the Pi's real latency the gap shrinks from −12.5 at zero latency to **−7.0**.
- **Where the remaining gap sits** (descriptive, existing jsons, 10 cm/s, n = 200 each):

| policy | success | never closed near bowl | closed / lifted but failed | early close < 30 steps |
|---|---|---|---|---|
| demo-only | 54.0 | 6.0 | 40.0 | 29.0 |
| dagger2 | 63.5 | 2.0 | 34.5 | 28.5 |
| dagger3 | 61.0 | 3.0 | 36.0 | 30.0 |
| π0.5 | 73.5 | 2.0 | **24.5** | 28.5 |

  - The approach is solved by DAgger: never-closed 6 → 2-3%, equal to π0.5.
  - **The whole remaining gap is after the close** (36 vs. 24.5).
  - **g147 launched:** `--trace 1` replays of dagger3 and demo at 10 cm/s, same seeds (80 jobs). These split post-close failures into:
    - (i) grasp offset at the close (hand-bowl xy distance),
    - (ii) drop during transport (z falls after rising),
    - (iii) place miss.
  - **Decision it feeds:** the next method's target. (i) → grasp-timing / pose counterfactuals (RMD v2 around the close); (ii)-(iii) → a different mechanism, where RMD's pre-lift displacements cannot help.
  - **Criticism of RMD's design, stated now:** RMD only displaces *before the lift*. If the gap is post-close, RMD is aimed at the part DAgger already fixed, and I would predict RMD ≈ DAgger.
[tick 2026-11-23 11:07 UTC: analysis, ~15 min]
- **Phase-wise imitation error** (`baselines/phase_err.py`). L1 between each head's chunk and π0.5's label, first 8 actions, normalised units, on the 33,847 g146 base records so far; phase = π0.5's gripper command.

| head | approach | closed (grasp / carry / place) |
|---|---|---|
| demo-only | 0.162 | 0.129 |
| dagger1 | 0.066 | 0.065 |
| dagger2 | 0.073 | 0.073 |
| dagger3 | 0.077 | 0.076 |

  - **Caveat (serious; found while writing the script, so the numbers are not held-out):** g146 uses round 1's driver and seeds, so its states are near-duplicates of round-1 training data for every DAgger head. This is not a held-out test, and it favours dagger1.
  - **What survives the caveat:**
    - (i) There is **no phase-specific fitting failure.** Closed-phase error equals approach error for every DAgger head, so the post-close success gap is not a "can't fit the teacher after the close" capacity problem, at least on near-training states.
    - (ii) Later rounds fit round-1 states slightly worse (0.066 → 0.077), consistent with the 50 / 50 mix diluting each round. This weakly supports the recipe-ceiling explanation of the plateau.
  - **Implication:** the post-close gap is likely precision-sensitive (small action errors that matter only at the grasp), not average-error-sensitive. L1 averaged over chunks is the wrong yardstick. g147's offsets at the first rise will say whether grasps are off-centre.
[tick 2026-11-23 11:32 UTC: analysis + launch]
- **Gap decomposition by exclusion class** (existing jsons, 10 cm/s, no exclusion overall):

| policy | normal episodes: n, success | early-lift class (belt collision): n, success |
|---|---|---|
| demo | 142, 69.0 | 58, 17.2 |
| dagger3 | 140, 79.3 | 60, 18.3 |
| π0.5 | 143, 90.2 | 57, 31.6 |

  - Of the 12.5-point gap: ~7.6 points come from normal episodes (79 vs. 90) and ~3.9 from the collision class (18 vs. 32). π0.5 recovers from belt collisions better too.
- **g147 phases (dagger3 complete, 200; demo 125 / 200).** dagger3 in normal episodes: 111 ok; failures no_close 16, drop 7, no_lift 4, place 2.
  - Median offset at the first rise: ok 4.3 cm vs. failures 6.8 cm. Failing grasps are off-centre by ~2.5 cm more.
  - g147 reproduces g144's 61.0 exactly (replay determinism holds with --trace).
  - **"no_close" is the largest failure class.** In normal episodes it means the gripper never closed within 6 cm (xy) of the bowl: the hand never got over a moving bowl, a tracking / timing failure.
- **g148 queued** (after g146): π0.5 traces on the same cells, 40 jobs, servers 10310-10313. Needed for a like-for-like phase comparison; phase definitions fixed before data.
[2026-11-23 11:38 UTC] (user: "stop loop and just use goal". The ScheduleWakeup loop is stopped; work continues under the /goal hook)
- **g147 complete.** Both arms replay their originals exactly (dagger3 61.0, demo 54.0).

| failure phase (% of all episodes) | demo | dagger3 |
|---|---|---|
| never closed within 6 cm of the bowl | 30.0 | 26.5 |
| closed, never lifted | 6.0 | 2.0 |
| lifted, then dropped | 9.5 | 9.5 |
| place miss | 0.5 | 1.0 |

  - DAgger helps the close and the lift, not drops.
  - The offset at the first rise is larger in failures (7.7 / 6.8 cm vs. 4.6 / 4.3 cm in successes).
  - π0.5's split comes from g148 (queued after g146).
- **P3 (second suite) started: LIBERO-Object replication of the DAgger result.**
  - `train_t2.py --suite object` added (Object demos selected by the task text; instructions from vla_gate results, saved as `baselines/data/object_instructions.json`). Training `t2_obj_demo.pt` now.
  - Jobs written:
    - g149: Object DAgger round-1 collection, demo_obj driving, π0.5 labels, g134 recipe;
    - g150a: demo_obj eval, 10 cm/s + still;
    - g150b: π0.5 Object eval, 10 cm/s + still. Its still cell doubles as the **reproduction gate**: π0.5 Object still ≥ 90%.
  - **Rule (fixed before data):** the Spatial result replicates on Object if, after **two** DAgger rounds (the confirmed Spatial setting), dagger2_obj − demo_obj (no exclusion, 10 cm/s, fresh seeds) has CI > 0.
  - Server plan: g146 → g148 → g149 → round 2. The π0.5 servers expire ~16:30 UTC and will be restarted, since they are my own processes.
[hourly check 2026-11-23 12:44 UTC]
- **g146 complete** (40 / 40).
  - RMD trainings at the budget: whole files give 53,974 queries (26 files; 39,610 base + 14,364 displaced), 2.7% under DAgger r1's 55,491, because the cut is by whole files. Stated now.
  - `t2_rmd_teacher.pt` saved; `t2_rmd_analytic.pt` training. g151 launches from the chain.
- **g150a complete** (Object, demo-only head, fresh seeds, no exclusion):
  - 10 cm/s **61.5**;
  - still **92.0**;
  - early-lift (belt collision) class only 0.5%. The Object suite has almost no belt-collision artefact.
  - No rule applies to this arm alone. It is the baseline for the Object DAgger rule.
- **Server lifetimes:** 10310 expires ~15:34 and 10311-10313 ~15:58, sooner than the 16:30 I wrote earlier (my estimate was wrong).
  - Started 4 new π0.5 servers, 10320-10323 (cuda:0 / 1 / 2 / 0, 20 h, ready).
  - Repointed g149 and g150b to them.
  - g149 no longer waits for g148: I stopped its waiting script (`kill` on my own bash PID, logged) and restarted it.
  - **g150b launched** (π0.5 Object, 80 jobs, smoke OK).
  - g148 stays on 10310-10313 (7 / 40). Jobs lost at expiry will be rerun on 1032x.
[2026-11-23 12:54 UTC: related research + offline PoC, ~25 min]
- **Related research for the DAgger plateau:** CritiQ, "Distilling Realizable Students from Unrealizable Teachers" (arXiv 2505.09546).
  - Claim: DAgger with a teacher that sees more than the student accumulates *conflicting labels at aliased student observations*. Its realizability error δ grows monotonically with rounds, which caps or diverges DAgger. Their fix is querying only at critical states.
  - Our teacher is privileged in the same sense: π0.5 sees full 224 px SigLIP images, the student 7 × 7 × 64 features. So this is a principled, non-heuristic explanation of our plateau, and it is testable offline.
- **Aliasing probe (`baselines/aliasing.py`, existing data, no new runs).** For 20k records per set, take the nearest neighbour in *student input space* (both history frames' features + state, cosine), excluding the same episode, and measure label disagreement (first 8 actions, normalised) by neighbour distance:

| NN distance | [0, .02) | [.02, .04) | [.04, .06) | [.06, .09) | [.09, .15) |
|---|---|---|---|---|---|
| demos (human) | - | - | 0.145 | 0.145 | 0.169 |
| DAgger r1 (π0.5) | 0.058 | 0.085 | 0.130 | 0.183 | 0.242 |
| DAgger r2 | 0.056 | 0.080 | 0.125 | 0.166 | 0.217 |
| DAgger r3 | 0.057 | 0.085 | 0.134 | 0.178 | 0.241 |

  - **Reading:**
    - π0.5's labels are a smooth function of the student's inputs: disagreement falls steadily to a floor of ~0.057 at the closest neighbours.
    - At matched distance they are no more inconsistent than human demos (0.130 vs. 0.145 at [.04, .06)).
    - The floor does **not** grow with rounds (0.058 / 0.056 / 0.057), which is the specific signature CritiQ predicts.
  - **Verdict (descriptive; no rule was pre-registered for this probe):** aliasing / unrealizability does **not** explain our plateau. Together with phase_err (fit error equal across phases), the plateau is not a realizability ceiling. The remaining explanations are the 50 / 50 recipe dilution (weak support) and genuine distribution saturation.
  - **Caveat:** the 0.057 floor mixes π0.5's sampling noise with residual aliasing. Separating them needs repeat teacher queries at identical observations, which the RMD data partly allows later.
  - **Related research, moving-object VLA benchmarks** (for positioning; none uses a release-at-grasp control): DynamicVLA (2601.22153), VLALagBench (2611.03103), MoveBench / Pace-and-Path (2605.11459), DSDyn-VLA (2609.39198), AHEAD (2606.02486, conveyor up to 25 cm/s).
- [2026-11-23 12:55 UTC] **Plateau test, recipe arm (follows the aliasing verdict).** `train_t2.py --mix uniform`: every frame of demos + DAgger rounds 1-3 is equally likely. That puts DAgger at 77% of the batch instead of a fixed 50%. Training `t2_ours_dagger3u.pt` (cuda:3); eval g152 = g144's 10 cm/s cells (40 jobs).
  - **Rule (fixed before data):** "demo dilution caps DAgger" if dagger3u − dagger3 (no exclusion, 10 cm/s, same seeds) has CI > 0. Otherwise the plateau is genuine saturation for this student on this task, and it is reported as such.
  - **Hypothesis:** no (≤ +3), because phase_err showed later rounds fit round-1 states only slightly worse.
- [2026-11-23 13:12 UTC] **Are drops decided at the grasp?** (g147 traces, dagger3 + demo, 271 lifted episodes, 38 drops; descriptive)
  - The hand-bowl offset when the bowl first rises predicts drops with AUC 0.68.
  - Drop rate is **7%** at offsets < 5 cm vs. **23%** at ≥ 5 cm.
  - So about two-thirds of the drop risk is set at the moment of grasping. Off-centre grasps on a moving bowl are the mechanism, not the transport.
  - **Consequence for the next method:** the lever is *centering at contact*. RMD's displacements stop at the first close command (the release belt marks the bowl held at a close within 6 cm), i.e. just before contact. An RMD v2 that keeps displacing until contact is the principled follow-up *if* g151 shows RMD > DAgger.
  - π0.5's offsets come from g148.
- README_lead_draft2.md updated with g144 / g145 / g147 / aliasing (not published; it needs the independent review per LOOP §4e).
[hourly check 2026-11-23 13:42 UTC]
- **g151 verdicts (RMD; 10 cm/s arms complete, 40 / 40; no exclusion; fresh seeds):**

| head (teacher queries) | 10 cm/s | still |
|---|---|---|
| demo-only (0) | 54.0 | 92.0 |
| DAgger r1 (55,491, all on visited states) | 59.5 | 99.0 |
| RMD-teacher (53,974: 39,610 states + 14,364 displaced) | 58.0 | 93.0 |
| RMD-analytic (same states; displaced labels from the SIDO-style formula) | 58.0 | [35 / 40] |

  - **Primary, RMD-teacher − DAgger r1: −1.5 [−7.5, +4.5].** Neither CI > 0 nor CI < 0, and the point is inside ±3. **By the rule: equivalent.**
    - My hypothesis (RMD ≥ DAgger + 4) is **falsified**.
    - My later prediction (a tie, written 11:05 after the phase data showed RMD targets the pre-lift phase DAgger already fixes) holds.
    - The CI is wide (±6). "Equivalent" means no difference detectable at this n, not proven equal.
  - **Teacher vs. analytic: +0.0 [−6.5, +6.5].** Analytic − demo-only = +4.0 [−2.0, +10.0], CI includes 0. **By the rule: inconclusive.** At this budget, π0.5's counterfactual labels did nothing that the analytic formula did not.
  - **Still bowls (secondary, not pre-registered): RMD-teacher − DAgger r1 = −6.0 [−10.0, −2.5].** Spending ~27% of the budget on displaced still-object frames instead of more visited states *costs* still-bowl skill (93 vs. 99).
  - **Overall reading:** at equal teacher budget, a query spent on a new visited state is worth at least as much as one spent on a counterfactual displacement of a visited state.
  - **Constructive criticism of RMD's design:**
    - (i) Displacements stop at the first close command, before contact, while g147 shows the residual failures are decided *at* contact (offset → drop, AUC 0.68).
    - (ii) Displaced frames were used as both history frames, i.e. still objects, so the RMD records carry no motion and may teach "the object is still".
    - (iii) The ramp in the analytic arm over-follows by ~2.4× vs. π0.5. Both arms tie anyway.
  - **Decision:** RMD v1 is **NO-GO** as a method claim. RMD v2 (displace through contact, keep real motion history by displacing both frames consistently) is a design, *not* queued: v1 gave no signal that counterfactual queries beat states, so v2 is a speculative fix of an idea without evidence.
- **g153 launched:** tracking-gain probe of both RMD heads (g140 recipe, 20 jobs). Tests the secondary hypothesis that RMD raises the gain above dagger1's 0.316.
- g148 39 / 40; g149 12 / 40; g150b 8 / 80 (slow: it shares servers with g149); g152 waits for g151's last 5 jobs.
[2026-11-23 13:44 UTC]
- **g151 complete (160 / 160).** RMD-analytic still: 95.5 vs. RMD-teacher 93.0, +2.5 [−2.0, +7.0]. The verdicts above stand.
- **g148 (π0.5 phase traces, 40 / 40; not exact replays, server noise unseeded: 69.0 vs. g127's 73.5, within noise):**

| % of episodes | π0.5 | dagger3 | demo |
|---|---|---|---|
| success | 69.0 | 61.0 | 54.0 |
| never closed within 6 cm | 21.0 | 26.5 | 30.0 |
| closed, never lifted | 3.0 | 2.0 | 6.0 |
| lifted, then dropped | 7.0 | 9.5 | 9.5 |

| lifted episodes | π0.5 (152) | dagger3 (143) |
|---|---|---|
| median offset at first rise | 4.7 cm | 4.4 cm |
| share of grasps ≥ 5 cm off | 45% | 41% |
| drop rate, offset < 5 cm | **1%** | **8%** |
| drop rate, offset ≥ 5 cm | 19% | 20% |

  - **Falsified (descriptive; written at 13:12 as the lever):** "π0.5 wins by centering at contact". π0.5 grasps no more centrally than our head.
  - **What differs:**
    - (a) π0.5 reaches and closes on the moving bowl more often: never-closed 21 vs. 26.5%. That is ~5.5 points of an ~8-point traced gap.
    - (b) From *well-centred* grasps, π0.5 almost never drops (1 vs. 8%). That is grip execution after contact (closing timing, lift speed), not where it grasps.
  - **Next principled target, if any:** the close-and-lift action sequence around contact. A narrow sub-skill: our labels from π0.5 already include it, yet DAgger did not move drops (9.5 → 9.5). The remaining explanation is the student's action resolution around contact (a 16-step chunk executed 8 at a time vs. π0.5's 5). That is testable cheaply: our dagger3 head with E = 5 instead of 8 (execution only, no training). **Queued as g154** (10 cm/s, 40 jobs).
  - **Rule (fixed now):** "action resolution at contact limits us" if dagger3 E5 − dagger3 E8 (no exclusion) CI > 0. The drop rate is reported as secondary.
  - Prior-art check inside the project (LOOP 4e grep rule): replanning every step (E1) hurt our head earlier (28.5%, line 806). E5 is intermediate. If E5 also hurts, that is consistent with the E1 result (mode switching between flow samples), not evidence against the contact-resolution idea. g154 is chained after g152.
[2026-11-23 14:04 UTC]
- **g153 (tracking gain of the RMD heads, 10 tasks × 5 episodes; g140 recipe):**

| head | gain16 at T5 | T30 | T50 | success at 10 cm/s |
|---|---|---|---|---|
| demo-only | 0.096 | 0.155 | 0.130 | 54.0 |
| DAgger r1 | 0.126 | 0.316 | 0.038 | 59.5 |
| RMD-teacher | 0.157 | **0.318** | 0.018 | 58.0 |
| RMD-analytic | 0.297 | **0.334** | **0.267** | 58.0 |
| π0.5 (g140) | 0.169 | 0.343 | 0.017 | 73.5 |

  - **Secondary hypothesis (RMD gain > 0.316): not supported.** RMD-teacher = 0.318, identical to DAgger r1.
    - Explicit counterfactual labels did not raise the gain beyond what visited-state labels already give. Both sit at π0.5's level (0.34).
  - **The analytic arm** has a high gain at *every* phase, including T50, where π0.5 and the DAgger heads are ~0.02 (after the grasp, following the bowl is wrong). Yet its success equals RMD-teacher's.
  - **Constructive conclusion:**
    - Tracking gain at the approach saturates at ~0.32-0.34 for every head with π0.5 labels.
    - Raising it further, or keeping it high late, buys nothing.
    - So "gain transfer" is the mechanism of DAgger's approach improvement (g140), but **not** the limiting factor of the remaining gap. That matches g148: the residual is closing on the bowl (reaching it in time) and post-contact execution, not how strongly the plan follows the bowl.
[2026-11-23 14:06 UTC]
- **g152 verdict (plateau, recipe arm; 40 / 40, 10 cm/s, no exclusion):** dagger3-uniform (77% DAgger per batch) − dagger3 (50 / 50) = **+1.0 [−4.0, +6.0]**. CI includes 0, so **by the rule: demo dilution does NOT cap DAgger.** Prediction (≤ +3) holds.
  - dagger3u − demo-only = +8.0 [+3.0, +13.5], consistent with the DAgger effect.
  - **The plateau is now characterised:**
    - not unrealizability / aliasing (aliasing probe);
    - not a phase-specific fitting failure (phase_err);
    - not recipe dilution (g152);
    - not insufficient tracking gain (g153 saturates at π0.5's level).
  - What is left is genuine saturation of *what π0.5's labels on the student's states can teach this student*. The residual gap sits in reaching the moving bowl in time and in post-contact execution (g148).
  - The one open cheap test is execution resolution (g154, running).
- g149 20 / 40; g150b 8 / 80. g150b is slow: π0.5 Object episodes at 10 cm/s run long, and it shares servers with g149's collection. No errors.
[2026-11-23 14:08 UTC: new mechanism probe]
- **Why π0.5 is latency-sensitive and our heads are not:** tracking gain was falsified (g142). Next principled candidate: **plan consistency.**
  - A stale plan costs nothing if the plan the policy *would* make now agrees with the stale plan's remaining actions.
  - Probe (`rt_gate/plan_consistency.py`): drive to step T (10 / 30 / 50) and plan A from obs(T). Execute k = 2 or 4 of A's actions, then plan B. inconsistency = mean |A[k:k+8] − B[0:8]| (6 motion dims, env units). Noise floor = the same quantity between two samples from obs(T).
  - **Ratio = inconsistency / noise** is scale-free. ≈ 1 means the policy's re-plans differ from its old plan only by sampling noise.
  - Smoke (dagger3, task 0): ratios ≈ 0.7-1.2.
  - **g155 launched:** dagger3, demo, si3v and π0.5 (remote, unseeded, REP 1), 10 tasks × 5 episodes on still scenes, 40 jobs.
  - **Rule (fixed before data):** "plan inconsistency explains π0.5's latency sensitivity" if π0.5's ratio at k = 4 (pooled over T) exceeds the largest of our three heads, with a task-cluster bootstrap CI > 0 on the difference. Otherwise this mechanism is also ruled out.
  - **Hypothesis:** yes. π0.5 replans every 5 steps in its native setting and was never trained to be consistent across overlapping chunks; our flow head with nfe 4 and E8 may be smoother.
[2026-11-23 14:39 UTC: recent related research (user re-set the goal: "check (recent) related research")]
- **π0.5 → small-student distillation, 2026:**
  - **TILDE** (arXiv 2610.25376, ~Oct 2026). Frozen π0.5 teacher; π0.5-architecture or SmolVLA students. Automated DAgger-like takeover (a reward model flags stalls, the teacher recovers, recoveries are kept only if the teacher succeeds).
    - One collection round. Static objects, workstation GPU.
    - No perception / action decomposition, no moving objects, no edge latency.
    - LIBERO with SmolVLA: 81.2 → 89.6.
  - **FastOPD** (2610.02832). π0.5 (3.3B) → 451M flow-map student, 2 steps: 81.8% = 84% of π0.5 on LIBERO. Latency 66 vs. 301 ms on an RTX 3090. Single run, static tasks.
  - **Shallow-π** (2601.20262). π0 / π0.5 → 6-layer student, includes moving-hole insertion on ALOHA.
  - **Multi-teacher OPD** (2610.21522).
  - **Positioning:**
    - Our student is **~300× smaller** (12M head + 9.5M NPU encoder on a ~$130 Pi + Hailo) than TILDE's / FastOPD's students (≥ 450M, GPU).
    - Our task is **moving objects with real deployment latency**.
    - Our contribution is the **analysis these papers do not do**: what transfers (labels, not perception), the mechanism (tracking gain), latency neutrality of the distilled head, iteration (two rounds, then saturation), and four ruled-out explanations of the plateau.
    - TILDE's "keep recoveries only if the teacher succeeds" is the label-quality filter from "Do As I Do", and is still untested here.
- **Latency and chunk consistency, 2025-2026:**
  - **RTC** (Black et al., NeurIPS 2025, 2506.07339): inpainting the next chunk while the current one executes, robust beyond 300 ms. Our harness has `--inpaint` / `--bid` from earlier probes.
  - **FASTER** (2603.19199): reaction time depends on latency *and* the inference-cycle interval.
  - **FutureRTC** (2607.24008): "prediction-execution misalignment" between when a chunk is conditioned and when it executes. This is the stale-plan concept that g155 measures as plan consistency.
  - **DREAM-Chunk** (2606.18589).
  - None of these explains *why one policy is latency-sensitive and another is not*. That is g155's question, and an open gap we can fill.
[2026-11-23 14:41 UTC: Raspberry Pi PoC (user re-set the goal to "our raspberry pi project")]
- **Q-Pi1: does the distilled head work on the real board?** Everything since g132 ran in simulation, with the head on a GPU and the x4dn3 encoder emulated in float. The deliverable is a Pi 5 + Hailo-8L policy.
  - Pi head files built: `t2_ours_demo_pi_full.pt` and `t2_ours_dagger2_pi_full.pt` (same format as `x4dn3si3v_pi_full.pt`; text table verified identical, max diff 0.0).
  - **Pi actions (no installs, no deletions; Q25 precedent):** copy the two files into `~/llm_cost/vla_rt/`; run the existing `npu_server.py x4dn3` and `pi_policy_server.py <file>` with self-stop timers; SSH tunnel with a timeout. I stop all of it myself afterwards (Q25 lesson: the servers do not stop while a client is connected).
  - **Batch g156 (serial; one Pi client at a time):** release belt, random 10 cm/s, fresh seeds 5000-8000 / init0 0-15, tasks 0-9, 5 episodes each, `--policy pi --dauto 1` (real board timing), async E8 d2, nfe 4. 20 jobs per head (scene seeds 5000 and 6000 × 10 tasks; demo, then dagger2) = 100 episodes per head, 20 clusters (corrected before data: 40 jobs serial would take ~10 h).
  - **Rule (fixed before data):**
    - **(a) Timing:** decision-time median within ±5 ms of the si3v head on the board (Q25: 35 ms at nfe 2; reported at nfe 4).
    - **(b) Transfer to hardware:** "DAgger's gain survives the real board" if Pi-dagger2 − Pi-demo (no exclusion) has a point estimate ≥ +5. With 100 episodes per arm the CI will be wide, so this is a hardware check of the simulated +8.5, not a new confirmatory test.
    - **(c) Sim-to-board gap**, per head: Pi − sim (g132 / g141, same cells), reported.
[hourly check 2026-11-23 14:45 UTC]
- **g154 verdict (action resolution at contact; 40 / 40, 10 cm/s, no exclusion, same seeds as g144):** dagger3 executed E5 − E8 = **+7.5 [+3.0, +12.5]** (68.5 vs. 61.0).
  - **By the rule: SUPPORTED.** Replanning every 5 steps instead of 8 lifts the distilled head to 68.5; π0.5 is at 73.5 (g127).
  - The gap to π0.5 at 10 cm/s goes from 12.5 to about 5. No training was needed.
  - Prediction held. The within-project prior (E1 hurt our head, 28.5) shows the effect is non-monotone in E.
  - **Recent prior art:** FASTER (arXiv 2603.19199) argues that reaction time depends on the inference-cycle interval as well as latency, which is the mechanism this supports. Our contribution is the measurement on a latency-insensitive 12M head, where a shorter interval is affordable on the Pi (45 ms per decision vs. a 250 ms E5 interval at 20 Hz).
  - **Criticism:**
    - (i) E5 was chosen to match π0.5's interval, not tuned. A sweep over E would be tuning, so it is not queued.
    - (ii) Not yet known whether this is DAgger-specific or a general execution effect, nor whether it costs still-bowl skill.
- **g157 launched** (80 jobs): demo head E5 at 10 cm/s, and dagger3 E5 on still bowls.
  - **Rules (fixed before data):**
    - **(a) Interaction:** "the E5 gain is specific to the distilled head" if DiD = (dagger3 E5 − E8) − (demo E5 − E8) has CI > 0. Otherwise it is a general execution effect.
    - **(b) No harm:** dagger3 E5 still ≥ 96 (g144 still 99.0, −3).
- **Next for the Pi PoC:** if (b) passes, add a Pi-on-board E5 arm for the DAgger head after g156. The Pi computes 45-60 ms per decision, so E5 is feasible on the board.
- g155 28 / 41; g156 (Pi) running serially; g149 31 / 40; g150b 16 / 80.
[2026-11-23 15:23 UTC]
- **g155 verdict (plan consistency; 10 tasks × 5 episodes × T ∈ {10, 30, 50}; still scenes):**

| policy | ratio k = 2 | **ratio k = 4** | inconsistency k = 4 | noise floor |
|---|---|---|---|---|
| π0.5 | 1.52 | **2.34** | 0.020 | 0.009 |
| demo head | 1.48 | 2.18 | 0.036 | 0.016 |
| dagger3 | 0.79 | 0.95 | 0.027 | 0.029 |
| si3v | 0.88 | 0.96 | 0.014 | 0.014 |

  - **By the rule** (π0.5 ratio > the largest of ours, CI > 0): π0.5 − demo = +0.16 [−0.40, +0.76]. **NOT SUPPORTED.**
  - The demo head re-plans as inconsistently as π0.5 (relative to its own noise), yet it loses only 3 points at 1.2 s (g142). So plan inconsistency does **not** explain π0.5's latency sensitivity.
  - Hypothesis falsified. **Two mechanisms are now ruled out:** tracking gain (g142) and plan consistency (g155).
  - **Side observation:** DAgger made the head's re-plans *consistent* (ratio 2.18 → 0.95, at the noise floor), like si3v (SI). Both on-policy training methods produce self-consistent re-planning. That fits with the E5 gain: re-planning more often is cheap when re-plans agree.
  - **Decision:** I stop chasing π0.5's latency sensitivity. Two principled mechanisms are now falsified, and the question concerns a baseline that cannot run on the Pi. Recorded as an open question in the write-up.
[hourly check 2026-11-23 15:42 UTC]
- **g157 verdicts (40 / 40 each, no exclusion):**
  - **(a) Interaction:** DiD = (dagger3 E5 − E8) − (demo E5 − E8) = **+7.0 [+0.5, +13.0]**. The demo head gains nothing from E5 (54.5 vs. 54.0, +0.5 [−5.0, +6.0]). **By the rule: the E5 gain is specific to the distilled head.**
  - **(b) No harm:** dagger3 E5 still = **98.5** (vs. 99.0) ≥ 96. **PASS.**
  - **Mechanism (post-hoc, labelled):** g155 found DAgger made the head's re-plans self-consistent (inconsistency ratio 2.18 → 0.95), while the demo head re-plans inconsistently. More frequent re-planning helps only a policy whose re-plans agree with each other; otherwise it adds mode switching (cf. E1 hurting earlier).
  - That is a testable design rule: **re-plan as often as the policy's plan consistency allows.** It could be tested on further heads (si3v: ratio 0.96, so it should gain from E5) as a prediction. Queued as g159.
- **g159 (pre-registered now):** si3v E5 vs. si3v E8 at 10 cm/s, release belt, fresh seeds (vs. g121 cells).
  - **Prediction from the consistency rule:** gain ≥ +4 with CI > 0.
  - If si3v does *not* gain, the rule is falsified and the E5 gain is a DAgger-specific effect of unknown cause.
- **Q-Pi1 extended:** a third arm (dagger2 head with E5 on the board, 20 jobs) is chained after the dagger2 E8 half, as pre-registered at 14:43. The Pi decides in ~45-60 ms, well inside E5's 250 ms.
- **g149 done** (Object DAgger r1: 400 episodes, driver success 79%). Training `t2_obj_dagger1.pt`, then g158 (Object round 2 collection, servers 10320-10323) launches from the chain.
- g150b 47 / 80; g156 9 / 40.
[2026-11-23 16:26 UTC]
- **g159 verdict (consistency rule, prediction test; 40 / 40):** si3v E5 − E8 = **−2.0 [−6.5, +2.0]**, predicted ≥ +4. **FALSIFIED.** si3v re-plans self-consistently (ratio 0.96) but gains nothing from E5. "Re-plan as often as consistency allows" is dead; consistency is not the cause of the distilled head's E5 gain.
- **New hypothesis (principled, from the label source): the student inherits the teacher's execution horizon.**
  - π0.5's LIBERO policy replans every **5** steps, so in its 50-step chunks only actions 1-5 are ever executed. Actions 6+ are never corrected by consequences.
  - The DAgger head is trained on π0.5's first 16 actions. Its actions 1-5 imitate π0.5's *trusted* horizon; 6-16 imitate an untested tail.
  - si3v and the demo head learned from executed (own or human) actions over the full chunk, so they have no such horizon, which fits their null E5 effect.
  - This links to "Do As I Do, Not As I Say" (2610.20989): on-policy distillation inherits the teacher.
  - **Prediction (g160, launched; fixed before data):**
    - (a) E3 − E8 has CI > 0: the gain is kept inside the teacher's horizon.
    - (b) E6 − E8 point < +3: the gain is lost once execution leaves the horizon.
    - Both → supported.
- **Design consequence if supported:** the student's execution interval should be set by the *teacher's* execution interval, a rule derived from the label source rather than tuned. Next test: relabel DAgger data with π0.5 run at a different horizon. That is expensive, so later.
[2026-11-23 16:29 UTC: novelty check of claim C (the belt artefact), user question "can C be a novelty?"]
- **Not as a field-level novelty.** VLALagBench (2611.03103, §3.2 + appendix) already moves the bowl's *support* and lets friction carry the bowl ("kinematically locking the bowl would prevent the robot from lifting it… MuJoCo resolves every contact with its unmodified contact model").
  - Our position-written belt was an artefact of *our* harness. The closest published benchmark already avoids it, with a more physical fix than our release-at-grasp.
  - **C stays a validity / methods note**: we found and removed the artefact; our release belt approximates their friction-driven design.
  - It can only become a contribution if other benchmarks (MoveBench, DOM, DSDyn-VLA, AHEAD) write object motion directly and a published conclusion changes. That is out of scope.
- **Optional validity check (not queued unless asked):** a friction-driven support belt in `rt_eval_exp`, rerun at 1.2 s pause. Expected ≈ release belt.
[hourly check 2026-11-23 16:42 UTC]
- **g150b, π0.5 on LIBERO-Object at 10 cm/s (complete, 40 / 40):** 80.0%. The Object demo head (g150a) is at 61.5. The still arm (reproduction gate) is at 36 / 40; no gate verdict until it is complete.
- g156 (Pi) 19 / 60, serial at ~8 min / job. The demo half finishes ~16:50; dagger2 E8, then E5, follow. Tunnel renewal is armed for the switch.
- g160 32 / 80; g158 (Object r2 collection) 14 / 40.
[2026-11-23 16:47 UTC: novelty check of A and B against recent work (user question)]
- **A (the student inherits the teacher's execution horizon):**
  - SnapFlow (2604.05656) sweeps executed actions 1-20 for a distilled student vs. its teacher: non-monotone, unexplained.
  - Multi-teacher OPD (2610.21522) and VLA-MOPD (2611.12286) pin the student's chunk / executed steps to the teacher's by design (assumed, not tested).
  - Ours would be the controlled claim plus mechanism, if g160 passes. The causal test is relabelling with π0.5 at E8 and checking whether the student's best E moves (≈ 3 h of π0.5).
- **B (what transfers):**
  - All-For-One (2611.04485) finds teacher *perception* transfers when distilled into a 2.7M CNN. That conflicts with our "perception does not transfer".
  - Our T2 cell 1 swapped in compressed π0.5 features as frozen inputs; that is not feature distillation. **The claim is narrowed:** "for a 12M head with a fixed 7 × 7 × 64 interface, swapping in a VLA's compressed visual features does not help; its actions do."
  - Proposed test to settle it: distil π0.5's features into our encoder (feature matching), then train the head. Not queued yet.
  - Also related: FOCAL-VLA (2609.21228), RT-VLA (2606.14010), TAD (2610.33650).
[2026-11-23 16:53 UTC: recent research on Pi / edge VLA topics (user: "topics and novelty of our pi project, check the recent research")]
- **VLA-ULAP** (2609.18663, Sep 2026; Tokyo).
  - A ~7.4M local action predictor (frozen encoder included) interleaved with remote VLA calls (GR00T / π0.5 / VLA-JEPA).
  - Jetson Orin Nano: 20.7 ms per inference. Removes 45-77% of VLA calls at 95-98.5% of baseline success.
  - Beats π0.5 by 11-15.5 pp on latency-aware LIBERO-Safety dynamic-obstacle tasks.
  - ULAP is trained independently: no VLA hidden states, no distillation analysis, no moving-object grasping, a Jetson (not a Pi / NPU), and it still needs a cloud VLA.
  - **This is the closest work to ours in student size (7.4M vs. our 12M head + 9.5M encoder).**
- **AsyncVLA** (2602.13476): a 76M onboard navigation policy plus delayed remote-VLA guidance, robust to 5 s latency. Navigation, not manipulation.
- **LiteVLA-Edge** (2603.03380): a quantized VLA on a Jetson Orin NX at 150 ms.
- **Lite VLA** (2511.05642): a Raspberry Pi 4 CPU, ~11 s per query.
- **VLA-HWBench** (2610.34717): profiles where time goes on edge hardware.
- **NPU offloading** (2608.15002, SKKU): a frozen encoder on a Mobilint NPU for *training* energy (−17 to −28%). Not deployment, not Hailo.
- No Pi 5 + Hailo-8L closed-loop VLA-class policy was found. Ours runs the whole policy on the board at ~45 ms.
[hourly check 2026-11-23 17:45 UTC]
- **g160 verdict (teacher-horizon inheritance; 40 / 40 per arm, 10 cm/s, no exclusion, same seeds):**

| dagger3 executed E | 3 | 5 | 6 | 8 |
|---|---|---|---|---|
| success | 68.5 | 68.5 | **62.0** | 61.0 |

  - **(a)** E3 − E8 = **+7.5 [+2.0, +13.5]**, CI > 0. ✓
  - **(b)** E6 − E8 = **+1.0 [−5.0, +7.0]** < +3. ✓
  - **SUPPORTED by the rule.**
  - **A cliff exactly at π0.5's 5-step horizon:** E6 − E5 = −6.5 [−11.5, −2.0]; E3 − E5 = 0.0 [−4.0, +4.0].
  - The distilled head's useful horizon is the teacher's executed horizon, not anything about the student itself. The demo head (E5 +0.5) and si3v (−2.0) show no such boundary.
- **Causal test, g161 (prepared; no π0.5 needed):** stitched labels.
  - Rebuild every DAgger target from π0.5's *first 5* actions at t, t+5, t+10, t+15 of the same rollout (clamped at episode end). No target action then comes from a never-executed chunk tail.
  - Train `t2_ours_dagger3st.pt` (rounds 1-3, same recipe, `--stitch 5`; training on cuda:2). Evaluate at E8 and E5 (80 jobs).
  - **Rule (fixed before data):** "the teacher's tail causes the horizon" if stitched-E8 − dagger3-E8 has CI > 0 *and* stitched-E8 ≥ dagger3-E5 − 3, i.e. the E5 gain is recovered at E8 by fixing labels alone.
  - **Caveat, stated now:** states t+5 … come from the student's own rollout, not from where π0.5's first 5 actions would have led. The stitched targets are approximate.
- **g150b gate:** π0.5 Object still = **94.5% ≥ 90%. PASS.** π0.5 Object 10 cm/s = 80.0; demo_obj 61.5.
- **Q-Pi1 incident:**
  - The ssh that swapped the Pi server to dagger2 hung for 53 min (the remote background process kept the session open). I killed my local ssh; the dagger2 half then started.
  - I then restarted both Pi servers with 10 h timers, because the 3 h / 8 h timers would have ended mid-run, now with `setsid` + `< /dev/null` so ssh returns.
  - That restart broke the connection of the job in flight. **The harness's PiP client spins forever on a closed socket** (`recv` returns b'' in a while loop): a harness bug, logged. I killed that job (my process); it is re-queued at the end of the E5 list.
  - PiP fix (raise on an empty recv) deferred until no Pi jobs run (harness-edit rule: g69 replay).
- g158 (Object r2) 39 / 40.
[hourly check 2026-11-23 18:42 UTC]
- **g162 verdict: LIBERO-Object replication (40 / 40 per arm, no exclusion, fresh seeds):**
  - dagger2_obj − demo_obj at 10 cm/s = **+23.5 [+17.0, +30.0]** (85.0 vs. 61.5). **REPLICATES by the rule.**
  - Still: 99.0 vs. 92.0, +7.0 [+3.5, +10.5].
  - vs. π0.5 on Object at 10 cm/s (80.0): **+5.0 [−0.5, +10.5]**, i.e. the 12M student **matches π0.5** (n.s. ahead) after two DAgger rounds.
  - Constructive caveats:
    - (i) Object has almost no belt-collision class (0.5%), which is where π0.5 recovered better on Spatial.
    - (ii) π0.5 runs E5 sync at zero latency and our head async d2 E8, so not identical execution.
    - (iii) Collection is single-seed; the training-seed replication was done on Spatial only.
- **g161 verdict: stitched-label causal test of A (40 / 40 per arm):**
  - stitched E8 − dagger3 E8 = **+2.5 [−2.0, +7.0]**, CI includes 0; and stitched E8 (63.5) < dagger3 E5 − 3 (65.5). **NOT SUPPORTED by the rule.**
  - Removing the never-executed tail from the labels did not recover the E5 gain at E8.
  - **But stitching removed the cliff:** the stitched head gains nothing from E5 (64.0 vs. 63.5, +0.5 [−3.5, +5.0]). So the labels' tail *does* shape the student's horizon structure; replacing it with approximate stitched labels (states from the student's own rollout) loses the benefit instead of moving it.
  - **Status of A:** predictive (the cliff sits at the teacher's horizon) and label-dependent (stitching removes it), but the simple causal version ("the tail labels are bad; fix them and E8 is as good as E5") is **not supported**.
  - **Honest framing:** "a distilled student's best execution interval is set by how its teacher executes; run it on the teacher's clock." That is a deployment rule with evidence, not a mechanism proof. An exact causal test would need π0.5 queried at the states its own first 5 actions reach (branch rollouts), which the harness cannot restore exactly (the RMD finding).
[2026-11-23 18:42 UTC]
- **Feature-distillation test (All-For-One narrowing): NOT run, by argument.**
  - T2 cell 1 already gave our head π0.5's *own* features (exact, through the same 7 × 7 × 64 interface).
  - Distilling those features into our encoder can at best approximate them, so cell 1 is an upper bound on feature distillation at this interface. It gave −2.5 [−8.5, +3.5] at 10 cm/s.
  - The only confound left is the interface itself (7 × 7 pooling, PCA-64 keeping 88.9% of variance). The narrowed claim states it: "through a 7 × 7 × 64 interface".
  - Running the distillation would spend ~3 h to bound a quantity already bounded.
- **Instead: training-seed replication on Object (g163).** demo_obj and dagger2_obj, seeds 1-2, training on cuda:2 (~40 min); eval 10 cm/s, 160 jobs.
  - **Rule (fixed before data):** the Object DAgger effect replicates over training seeds if the mean over seeds 0-2 of (dagger2_obj_s − demo_obj_s), no exclusion, has a (cluster × seed) bootstrap CI > 0, and every seed is > 0. Same as the g145 rule.
[hourly check 2026-11-23 19:42 UTC]
- **Q-Pi1, demo arm complete** (20 jobs, 100 episodes on the real Pi 5 + Hailo-8L, release belt 10 cm/s, seeds 5000 / 6000):
  - success **52.0** vs. **53.0** in simulation on the same clusters (g132). Sim-to-board gap ≈ 1 point.
  - Board decision time (encode now + head, nfe 4): median **47.5 ms**, p99 61.2 ms. The dagger2 head has identical timing (same architecture).
  - **(a) Timing:** the two heads differ by < 1 ms. vs. Q25's si3v at nfe 2 (35 ms), the extra 12 ms is the two extra flow steps. Pass in spirit; the rule's comparison is against nfe 2, so this is stated plainly.
  - The dagger2 E8 arm is at 17 / 20 (partial, no verdict); E5 next.
- g163 124 / 160.
[2026-11-23 19:50 UTC]
- **g163 verdict (Object training-seed replication; 40 / 40 per arm, 10 cm/s, no exclusion):**

| seed | demo_obj | dagger2_obj | diff |
|---|---|---|---|
| 0 | 61.5 | 85.0 | +23.5 |
| 1 | 62.5 | 81.5 | +19.0 |
| 2 | 68.5 | 83.0 | +14.5 |

  - **Mean +19.0 [+13.7, +24.5]**, every seed > 0. **REPLICATES by the rule.**
  - **The DAgger effect now stands on 2 suites × 3 training seeds:** Spatial +8.5 [+5.2, +11.8], Object +19.0 [+13.7, +24.5]. Collection is single-seed in both.
- [2026-11-23 19:50 UTC] **g164 launched: Object collection-seed replication** (chain: round 1 with new belt seeds 31000-34000 → train daggerB1 → round 2 with 35000-38000 → train daggerB2 → eval at 10 cm/s, same cells as g162). π0.5 servers 10320-10323 live until ~08:42 UTC; the chain needs ~6 h.
  - **Rule (fixed before data):** DAgger on Object replicates over collection seeds if daggerB2 − demo_obj (no exclusion, 10 cm/s) has CI > 0. Also reported: daggerB2 − dagger2_obj (the original collection).
[hourly check 2026-11-23 21:42 UTC]
- **Q-Pi1, E5 arm complete** (20 / 20 clusters, 100 episodes on the real Pi 5 + Hailo-8L, release belt 10 cm/s): **DAgger head + teacher-clock execution (E5) = 65.0 vs. demo head 52.0, +13.0 [+5.0, +21.0]** (`analysis/pi_cmp.py`).
  - No pre-registered rule beyond "add the arm" (14:43), so this is reported as a measured board result with its CI. It is significant even at n = 100 per arm.
  - In simulation the same combination (dagger3 E5) scored 68.5 vs. 54.0. The board reproduces it within ~3 points.
  - **The end-to-end PoC claim on hardware:** distilled + teacher-clock on a ~$130 board lifts 10 cm/s moving-bowl success from 52% to 65% at 47.5 ms per decision.
- The dagger2 E8 arm awaits its last cluster (the rerun of sc5000 t0, running now as the last job on the board).
- g164: round 1 done (40 / 40), daggerB1 trained; round 2 collection starting.
[2026-11-23 21:44 UTC]
- **Q-Pi1 complete (real Pi 5 + Hailo-8L, release belt 10 cm/s, 20 clusters × 5 episodes per arm, seeds 5000 / 6000):**

| head on the board | success | vs. demo |
|---|---|---|
| demo (E8) | 52.0 | |
| dagger2 (E8) | 58.0 | +6.0 [−4.0, +16.0] |
| dagger2 + teacher clock (E5) | **65.0** | **+13.0 [+5.0, +21.0]** |

  - **Rule (b)** (point ≥ +5): dagger2 E8 − demo = +6.0. **PASS**, with the pre-stated caveat that n = 100 per arm cannot resolve a +5-to-+9 effect (the CI includes 0).
  - Simulation on 40 clusters gave +9.5 for the same heads.
  - **Rule (a)** timing: 47.5 ms median, identical for both heads.
  - E5 − E8 on the board: +7.0 [−1.0, +16.0], the same size as in simulation (+7.5).
  - **The combined distilled + teacher-clock policy is significantly better on the real board: +13.0 [+5.0, +21.0].**
- **Shutdown:** the Pi `npu_server` and `pi_policy_server` were stopped (my processes; Pi load 0.07) and the SSH tunnel was closed. **Files left on the Pi:** `t2_ours_demo_pi_full.pt` and `t2_ours_dagger2_pi_full.pt` in `~/llm_cost/vla_rt/` (48 MB each), plus the q-pi1 server logs. Not deleted (no Pi deletions without asking).
- **PiP closed-socket fix:** `rt_eval_exp.py` now raises on an empty recv instead of spinning. The g69 reference replay after the edit gives **t 282 / acts 280**, exact.
[2026-11-23 21:48 UTC]
- **g165 (reviewer issue 10: the teacher-interval result was shown on Spatial / dagger3 only):** dagger2_obj executed E5 vs. E8 (g162), Object, 10 cm/s + still, 80 jobs.
  - **Rule (fixed before data):** "the teacher-interval effect generalises to Object" if E5 − E8 (no exclusion, 10 cm/s) has CI > 0. No-harm: still ≥ 96.
  - **Prediction, with an honest prior:** weaker than on Spatial, because Object E8 is already at 85 (less headroom). I predict +3, so the CI will likely include 0; a null here is informative about scope, not a refutation.
[2026-11-23 22:08 UTC]
- **g165 verdict (teacher interval on Object; 40 / 40, no exclusion):** dagger2_obj E5 − E8 = **−5.5 [−10.0, −0.5]** (79.5 vs. 85.0) at 10 cm/s. Still: 100.0 vs. 99.0.
  - **By the rule: does NOT generalise. On Object, executing on the teacher's interval significantly *hurts*.**
  - My prediction (+3, likely n.s.) was wrong in sign.
  - **Consequence for claim A:**
    - the Spatial E5 gain (+7.5, g154), with its cliff at 6 (g160), is real but **suite-specific**, with an unknown mechanism (the stitched-label causal test failed too, g161);
    - "run the student on its teacher's clock" is **withdrawn as a general deployment rule**;
    - it stays a Spatial-only empirical result, with the Object reversal reported next to it.
  - **For the Pi deliverable:** E5 is recommended for the Spatial task only. The board's +13.0 for dagger2 + E5 holds on Spatial; on Object, use E8.
  - **Criticism of my process:** E5 was found on one suite, and three mechanism stories were built on it (consistency, teacher horizon, tail labels) before testing its scope. Scope should have been the *first* test after g154, not the last.
[2026-11-23 22:10 UTC]
- **g166: scope test of B across belt speed** (applying the g165 lesson: test scope before building on an effect). demo vs. dagger2 (Spatial) at **5 and 15 cm/s**, release belt, fresh seeds, async d2 E8; 160 jobs. 10 cm/s is g141 / g132; still is g136 / g132.
  - **Rule (fixed before data):** "the DAgger gain holds across speeds" if dagger2 − demo (no exclusion) has CI > 0 at both 5 and 15 cm/s. If at only one, the result is reported as speed-dependent.
  - **Prediction:** gain at 15 cm/s ≥ the 10 cm/s gain (+9.5), because DAgger's measured gain is in tracking the moving bowl. At 5 cm/s, smaller but positive.
[2026-11-23 23:08 UTC]
- **g166 verdict (B across belt speed; Spatial, dagger2 vs. demo, 40 / 40 per arm, no exclusion):**

| belt | demo | dagger2 | diff |
|---|---|---|---|
| 5 cm/s | 68.0 | 83.5 | **+15.5 [+9.5, +21.0]** |
| 10 cm/s (g132 / g141) | 54.0 | 63.5 | +9.5 [+3.5, +15.5] |
| 15 cm/s | 47.0 | 61.5 | **+14.5 [+7.0, +22.0]** |
| still (g132 / g136, round 1) | 92.0 | 99.0 | +7.0 |

  - **By the rule: the gain HOLDS across speeds** (CI > 0 at 5 and 15).
  - Prediction partly wrong: the 5 cm/s gain is not smaller; it is larger than at 10.
  - 10 cm/s is the *smallest* moving-belt gain of the three. That speed was where the method was developed, so the headline number is, if anything, conservative.
  - DAgger was collected at speeds {0, 5, 10}, so 15 cm/s is an **unseen speed**: the gain extrapolates.
[2026-11-23 23:09 UTC]
- **Q-Pi2 (g167): the Object heads on the real Pi 5 + Hailo-8L** (hardware-in-the-loop). This answers the reviewer's point that the board test covered Spatial only.
  - Pi files: `t2_obj_demo_pi_full.pt` and `t2_obj_dagger2_pi_full.pt` (copied to `~/llm_cost/vla_rt/`).
  - Setup: demo then dagger2, serial, 20 jobs each (scene seeds 5000 / 6000 × 10 tasks × 5 episodes), Object, release belt 10 cm/s, E8, nfe 4, `--dauto 1`. The chain script starts, swaps and **stops** the Pi servers and the tunnel itself.
  - **Rule (fixed before data):** "the Object DAgger gain survives the board" if Pi dagger2 − Pi demo has a point estimate ≥ +10 (sim +23.5) and a CI > 0. Board vs. sim gap per head reported.
[2026-11-23 23:37 UTC]
- **g164 verdict (Object collection-seed replication; 40 / 40, 10 cm/s, no exclusion):**
  - daggerB2 (new collection seeds, both rounds) − demo_obj = **+24.5 [+19.0, +30.5]** (86.0 vs. 61.5). **REPLICATES by the rule.**
  - vs. the original collection (dagger2_obj, 85.0): +1.0 [−2.5, +4.5].
  - **B on Object now replicates over training seeds (3) and collection seeds (2).**
[2026-11-24 01:44 UTC]
- **Q-Pi2 verdict (g167; Object heads on the real Pi 5 + Hailo-8L, 20 clusters × 5 episodes, 10 cm/s, E8):**
  - **dagger2_obj 83.0 vs. demo_obj 63.0, +20.0 [+9.0, +32.0]**. Rule (point ≥ +10, CI > 0) **PASS**.
  - Simulation, same heads: +23.5 [+17.0, +30.0]. Board vs. sim per head: demo 63.0 vs. 60.0, dagger2 83.0 vs. 85.0.
  - Decision time 46.1 ms median.
  - Pi servers and tunnel stopped by the chain (checked: none running, Pi load 0.30). **Files left on the Pi:** t2_obj_*_pi_full.pt (2 × 48 MB) and the q-pi2 logs.
[2026-11-24 01:49 UTC: two remaining principled questions, in the last ~9 h of the window]
- **g168: is the E5 reversal about the suite or about the round count?** (delta-review issue 2). dagger2 on *Spatial* at E5 vs. E8 (g141), 40 jobs.
  - **Rule (fixed before data):**
    - dagger2-Spatial E5 − E8 CI > 0 → the reversal is **suite-dependent** (Spatial helps, Object hurts, same round count);
    - CI includes 0 or is below it → the Spatial E5 gain needs round 3, and suite is not shown to matter.
- **Q-cap: is the plateau student capacity?** The last unexamined principled explanation (realizability, phase fit, dilution and gain are ruled out).
  - Wide head: w 2048, 6 blocks (~6× the head FLOPs of w 1024, 4 blocks), trained on DAgger rounds 1-3, same recipe → `t2_ours_dagger3wide.pt` (training on cuda:2). Then eval at 10 cm/s E8 vs. dagger3 (g144), 40 jobs (g169).
  - Harness: SpP reads w / blocks from the checkpoint. The g69 replay after the edit gives **t 282 / acts 280**, exact.
  - **Rule (fixed before data):** "capacity limits the distilled head" if wide − dagger3 (no exclusion, 10 cm/s) has CI > 0.
  - **Pi consequence if yes:** measure the wide head's board time. At ~6× head FLOPs it may still fit a 250 ms interval, which would make it a real compute-vs-success trade on the Pi.
[2026-11-24 02:09 UTC]
- **g168 verdict (confound test; 40 / 40, no exclusion):** dagger2 on Spatial at E5 − E8 = **+0.0 [−5.5, +5.5]** (63.5 vs. 63.5).
  - **By the rule:** the Spatial E5 gain needs round 3; suite is **not** shown to matter.
  - **The E5 effect is now a single-head result:**
    - dagger3 on Spatial +7.5 (g154);
    - dagger2 on Spatial 0.0 (g168);
    - dagger2 on Object −5.5 (g165);
    - on the board dagger2 on Spatial +7.0 [−1.0, +16.0], n.s.
  - It does not replicate across heads, so it is reported as a **non-robust** observation, not a result.
  - **Board consequence:** the +13.0 for dagger2 + E5 over demo (Q-Pi1) cannot be attributed to E5. The board's E5 − E8 is n.s., and simulation for the same head shows 0.0. The robust board result is the DAgger gain on Object (+20.0).
- g169 (capacity test) launched 02:09; wide head val L1 0.117 (vs. 0.120 for dagger3).
[2026-11-24 02:28 UTC]
- **g169 verdict (capacity; 40 / 40, 10 cm/s, no exclusion):** wide head (w 2048, 6 blocks, ~6× head FLOPs) − dagger3 = **−0.5 [−4.0, +3.0]** (60.5 vs. 61.0). **By the rule: capacity does NOT limit the distilled head.**
  - **Five explanations of the plateau are now ruled out:** aliasing, phase fit, recipe dilution, tracking gain, student capacity.
  - **Pi consequence (positive):** the small head is sufficient; spending more board compute on the head buys nothing.
  - Remaining candidates, untested and costly: the 7 × 7 × 64 perception interface (needs recollection with a different encoder), and the teacher's own limit on the student's states.
- **g170 (one head for both suites, a Pi deliverable question):** `t2_both_dagger2.pt` = demos of Spatial + Object plus DAgger rounds 1-2 of both (243,574 DAgger frames). `train_t2.py --suite both`; comma-separated `--dagger` globs; task ids mapped per suite.
  - Eval at 10 cm/s on Spatial (vs. dagger2, g141) and Object (vs. dagger2_obj, g162). 80 jobs.
  - **Rule (fixed before data):** "one 12M head absorbs both teachers' labels without interference" if both − per-suite head has a point estimate ≥ −3 on each suite (CIs reported). Prior work: VLA-MOPD (2611.12286) consolidates multi-task OPD on large students.
[2026-11-24 02:57 UTC]
- **g170 verdict (one head for both suites; 40 / 40 per arm, 10 cm/s, no exclusion):**
  - Spatial: both − dagger2 = **−3.0 [−7.5, +1.0]** (60.5 vs. 63.5);
  - Object: both − dagger2_obj = **−0.5 [−5.0, +4.5]** (84.5 vs. 85.0).
  - **By the rule** (point ≥ −3 on each suite): **PASS, at the boundary on Spatial.**
  - A single 12M head absorbs both suites' π0.5 labels with at most a small, non-significant cost. Pi deliverable: one policy file, `t2_both_dagger2.pt`.
[2026-11-24 02:59 UTC: composition test]
- **Do self-imitation and DAgger compose?** SI gives +7.0 on the release belt (g125, si3v vs. base); two-round DAgger gives +8.5 (g145). They use different signals (own successes vs. teacher labels).
  - **g171 (launched):** the dagger2 head drives *without a teacher*. g134 recipe (belt 0 / 5 / 10, init 20-29), belt seeds 41000-44000, `--rec` into `dagger_self1/`. 40 jobs, CPU only.
  - Then train `t2_ours_dagger2si.pt` on demos + DAgger r1-2 (π0.5 labels) + the successful self rollouts (own executed actions). `train_t2.py` treats `dagger_self*` files as self_ok automatically.
  - Eval at 10 cm/s (g141 cells): g172.
  - **Rule (fixed before data):** "the gains compose" if dagger2si − dagger2 (no exclusion, 10 cm/s) has CI > 0.
  - **Hypothesis:** small or no gain. g137 showed self-labels on DAgger states add nothing (self_ok − demo +1.5 n.s.), and those were the *demo* head's rollouts; these are the better dagger2 head's.
  - **Prior art:** expert iteration / SI after distillation is standard in LLMs (e.g. STaR-style); for VLA students, TILDE combines teacher recovery with student rollouts, but only one round and no SI.
[2026-11-24 03:54 UTC]
- **g172 verdict (composition; 40 / 40, 10 cm/s, no exclusion):** dagger2 + self-imitation (400 own rollouts, 76% successful, own actions on successes) − dagger2 = **−1.0 [−5.0, +2.5]**.
  - **By the rule: the gains do NOT compose.** Prediction (little or none) holds.
  - Combined with g137 (self-labels on DAgger states add nothing), this says the teacher's labels make the student's own successful actions redundant. **Once distilled, self-imitation has nothing left to teach at this budget.**
  - Pi consequence: no on-board self-improvement loop is needed after distillation, at least at one round.
[2026-11-24 03:56 UTC: two Pi-deployment checks, CPU only]
- **g173 (a) camera realism:** demo vs. dagger2 with 1.5 px blur + 2% pixel noise (the camera-effects setting used for the Pi recommendation earlier, Q-noise / blur), Spatial 10 cm/s, 40 + 40 jobs.
  - **Rule (fixed before data):** "the DAgger gain survives a realistic camera" if dagger2 − demo (no exclusion) has CI > 0 under camfx. Also reported: each head's drop vs. clean.
- **g173 (b) half the flow steps:** dagger2 at nfe 2 vs. nfe 4 (g141), 40 jobs.
  - **Rule (fixed before data):** "nfe 2 is sufficient" if nfe2 − nfe4 has a point estimate ≥ −3.
  - **Pi consequence:** ~35 ms instead of 47.5 ms per decision (Q25: 35 ms at nfe 2).
[hourly check 2026-11-24 04:44 UTC]
- **g173 verdicts (40 / 40 per arm, Spatial 10 cm/s, no exclusion):**
  - **(a) Camera realism (1.5 px blur + 2% noise):** dagger2 − demo = **+14.0 [+4.0, +24.0]**. **Rule PASS:** the DAgger gain survives.
  - **But both T2 heads collapse:** demo 54.0 → **12.0** (−42.0), dagger2 63.5 → **26.0** (−37.5).
  - **Serious deployment finding:** the T2 heads (trained on clean rn50x4-teacher features, Spatial demos only) are not usable with a realistic camera. Every board number so far used clean simulated frames.
  - **(b) nfe 2:** dagger2 nfe2 − nfe4 = **−3.5 [−9.0, +2.0]**. Point < −3, so by the rule **nfe 2 is not shown sufficient** (narrow miss). Keep nfe 4 (47.5 ms).
- **g174 launched (reference):** shipped si3v (whose recipe used camera-noise training for the encoder, Q-noise) under the same camfx and cells, 40 jobs.
  - **Rule (fixed before data):** "the T2 recipe lacks robustness that the shipped recipe has" if si3v_camfx − dagger2_camfx has CI > 0.
  - Then the fix is principled, not tuning: train the T2 head on features of camfx-augmented frames, i.e. the same augmentation the shipped recipe used.
[2026-11-24 05:03 UTC]
- **g174 verdict (reference):** shipped si3v under the same camfx: **29.0** (clean 58.0, −29.0 [−37.0, −21.0]). si3v − dagger2 under camfx: +3.0 [−6.0, +12.0], CI includes 0.
  - **By the rule: NOT supported.** The T2 recipe is not less robust than the shipped one. The whole policy family collapses under 1.5 px blur + 2% noise at 10 cm/s.
  - Earlier robustness checks (Q-noise / blur) were at still / 5 cm/s, where the drop was smaller. **The real-camera robustness of every policy here is an open, deployment-critical problem.**
- **Principled fix tested now: privileged-observation distillation (g175).** The teacher sees clean frames, the student degraded ones.
  - The harness applies camfx only inside our encoder (`SpP.feat`), while π0.5's labels are computed on the clean observation. So a `--rec` collection with `--pblur 1.5 --pnoise 0.02` gives degraded-frame student features paired with clean-frame teacher labels.
  - This is the asymmetric teacher-student setup of privileged-information distillation (Lopez-Paz et al. 2016; "learning by cheating", Chen et al. 2019), applied here to camera degradation for an edge VLA student.
  - **Setup:** dagger2 (Spatial) drives with camfx, belt 0 / 5 / 10, seeds 51000-54000, 40 jobs. π0.5 servers were restarted at 05:0x UTC with 10 h timers (my processes, idle).
  - Then train `t2_ours_dagger2cam.pt` = demos + DAgger r1-2 (clean) + the camfx round.
  - Evaluate (g176) under camfx and clean, 10 cm/s.
  - **Rule (fixed before data):**
    - "privileged distillation restores camera robustness" if dagger2cam − dagger2 under camfx has CI > 0;
    - no-harm: clean ≥ 60.5 (63.5 − 3).
[2026-11-24 07:40 UTC: recent research, second pass (user: "topics and novelty of our pi project, check the recent research")]
- **Privileged noise distillation:**
  - "Seeing Through the Displaced Frame" (2610.07745): a teacher that sees injected noise trains a student for vision-force precision assembly. The student recovers much of the loss; relabeling clean demos gives nearly the same benefit. **It narrows g175's novelty:** privileged-noise distillation exists. What may remain ours is applying it to camera blur / noise with a VLA teacher, for a moving-object edge student.
  - ROAD-VLA (2606.25800): self-distillation with a privileged (same-model) teacher for VLA robustness under shift.
  - Caution, 2605.21999: robust teachers do not always yield robust students.
- **On-device VLA:**
  - Habilis-β (2602.18813): fast on-device VLA via rectified-flow distillation, compared against π0.5; no NPU / Pi.
  - Device-conditioned NAS with on-policy distillation of a quantized student (2604.10170): close to our int8-Hailo + distillation setting, but no Pi / Hailo, no moving objects.
  - VLA characterisation across XPUs (2604.24447).
  - LiteVLA-Edge (2603.03380): Jetson, 150 ms.
- Still no Pi 5 + Hailo-8L closed-loop policy distilled from a VLA, and no moving-object grasping on edge hardware, in what I found.
[2026-11-24 08:13 UTC]
- **g176 verdict (privileged camera distillation; 40 / 40 per arm, Spatial 10 cm/s, no exclusion):**
  - under camfx (1.5 px blur + 2% noise): dagger2cam **62.0** vs. dagger2 26.0, **+36.0 [+26.5, +45.5]**. **Rule PASS.**
  - clean: 61.0 vs. 63.5, −2.5 [−7.5, +2.5] ≥ 60.5. **No-harm PASS.**
  - One round in which π0.5 labels clean frames while the student sees degraded ones brings degraded-camera success back to the clean level.
- **Caveats, stated now:**
  - (i) The same degradation was used in training and test (uncalibrated 1.5 px / 2%); generalisation to other degradations is untested.
  - (ii) dagger2cam has one more round of data than dagger2.
- **g177 (control for ii, launched):** dagger3 (clean 3rd round) under the same camfx.
  - **Rule (fixed before data):** "the camera gain is specific to degraded-frame training" if dagger2cam − dagger3 under camfx has CI > 0.
[2026-11-24 08:31 UTC]
- **g177 verdict (control; 40 / 40):** dagger3 (clean third round) under camfx = **13.5**. dagger2cam − dagger3 = **+48.5 [+39.0, +58.0]**. **Rule PASS:** the camera gain is specific to degraded-frame (privileged) training, not to the extra round. A clean extra round does not help under camfx (26.0 → 13.5).
- **Status:** privileged camera distillation is supported on Spatial, one seed, with the same (uncalibrated) degradation in training and test. Not yet tested: Object, a calibrated / different degradation, the board.
[2026-11-24 08:34 UTC]
- **g178: does privileged camera distillation generalise to degradations not seen in training?** Training used blur 1.5 px + noise 2%. Held-out:
  - **A** = blur 0.75 px + noise 4% (less blur, more noise);
  - **B** = blur 1.0 px + brightness ×0.7 (darker, no noise).
  - dagger2 vs. dagger2cam on each, Spatial 10 cm/s, 160 jobs.
  - **Rule (fixed before data):** "it generalises" to a setting if dagger2cam − dagger2 has CI > 0 there. Both → generalises; one → partial; none → it fits the training degradation only.
[2026-11-24 09:19 UTC]
- **g178 verdict (unseen degradations; 40 / 40 per arm, Spatial 10 cm/s, no exclusion):**
  - **A** (blur 0.75 px + noise 4%): dagger2cam 62.0 vs. dagger2 61.0, **+1.0 [−4.5, +7.0]**. CI includes 0.
  - **B** (blur 1.0 px + brightness 0.7): dagger2cam 60.0 vs. dagger2 50.0, **+10.0 [+3.5, +17.0]**. CI > 0.
  - **By the rule: PARTIAL generalisation** (B yes, A no).
  - **Reading A:** the *plain* DAgger head is unhurt by A (61.0 vs. 63.5 clean), so there was nothing to restore. **Noise up to 4% does not hurt; the collapse is driven by blur ≥ ~1 px.**
  - Combined with the physics estimate (~0.6 px of motion blur at 10 cm/s for a 10 ms exposure, unchecked), the camera problem may be smaller than the 1.5 px stress test suggested. The fix helps where blur is ≥ 1 px.
[2026-11-24 11:14 UTC: second 24 h goal window starts (user re-set /goal; to ~2026-11-25 10:45 UTC); hourly cron 02d7ebef]
- **README camera text fixed** after an independent review: 11 issues, 7 major, no number errors.
  - The camera results now sit in their own bullet, marked simulation-only.
  - Rewordings: "restores under the training degradation" instead of "fixes it"; the 0.6 px estimate is marked unchecked, with its assumptions; "harm tracked blur; noise and blur not separated".
  - New caveat: degraded-input training is not separated from privileged labels (the plain-augmentation control is not run).
  - Added the ROAD-VLA and 2605.21999 citations; the novelty is stated as an application, not a method; item 5 is scoped to still / 5 cm/s.
- **Calibrated camera model (physical motion blur) implemented:** `rt_eval_exp.py --mblur_ms T [--mblur_k 5]`.
  - The camera integrates over an exposure of T ms ending at capture. K sub-frames are rendered at robot / object / belt states linearly interpolated between the previous and the current control step (50 ms), then averaged.
  - That gives arm, wrist-camera and object motion blur with **no hand-set blur width**. Exposure is the only parameter, and it is a physical camera setting.
  - g69 replay with the flag off: t 282 / acts 280, exact.
- **g179 launched:** dagger2 and dagger2cam at exposures 10 / 20 / 40 ms, Spatial 10 cm/s (g141 cells), 240 jobs.
  - **Rules (fixed before data):**
    - **(a)** "Physical motion blur hurts the plain head" at exposure T if dagger2(T) − dagger2 clean (g141, 63.5) has CI < 0. Reported as a dose-response.
    - **(b)** "Degraded-input training transfers to physical blur" if dagger2cam − dagger2 at 20 ms has CI > 0. The head was trained on Gaussian blur, so physical motion blur is a held-out degradation type.
  - **Hypothesis:** (a) little harm at 10 ms, harm at 40 ms; (b) yes, if 20 ms hurts at all.
[2026-11-24 11:17 UTC: recent research for the camera thread]
- **LIBERO-Plus** (CVPR 2026): 7 perturbation dimensions, including sensor noise (described as motion blur, Gaussian blur and fog, from a secondary source). VLAs drop from 95% to < 30% under modest perturbations; static objects, image-space corruption.
  - This confirms the camera collapse is a known, general VLA weakness. Our measurement adds the *moving-object* setting at 10 cm/s, for a 12M edge student.
- **LIBERO-RIG** (2610.18843): hardware-rig robustness (camera viewpoint and FOV), a different axis.
- **GaussGym** (2510.15352, locomotion): simulated motion blur from shutter speed and camera velocity by blending frames along the motion. **Closest to our `--mblur_ms`**, which interpolates the full sim state over the exposure and renders, so object and arm motion are both captured. As far as found, no manipulation benchmark renders exposure-time motion blur for moving objects.
- Sim-to-real visuomotor work (2509.25747, 2507.04452, 2307.15320) handles the visual gap by randomisation / real-data alignment, not motion blur.
[2026-11-24 12:20 UTC]
- **g180 (privileged vs. non-privileged teacher; resolves review issue 5):** g175 exactly (same driver, seeds 51000-54000, camfx on the student), but **π0.5 also sees the degraded frames** (`--lab_camfx 1`, new harness flag; replay check pending). → `dagger_camNP1/` → train `t2_ours_dagger2camNP.pt` (same recipe) → eval under camfx (g173 cells).
  - **Rule (fixed before data):** "privileged (clean-frame) labels matter" if dagger2cam − dagger2camNP under camfx has CI > 0. If the CI includes 0, the gain is degraded-input training on on-policy states with a teacher that copes, and "privileged" is dropped from the claim.
  - **Prediction:** a small difference. π0.5 itself may be robust enough to 1.5 px blur that its labels barely change.
[hourly check 2026-11-24 13:17 UTC]
- **g179 rule (a) at 10 ms exposure (arm complete, 40 / 40):** dagger2 with physically rendered motion blur 61.5 vs. clean 63.5, **−2.0 [−7.0, +3.0]**. CI includes 0, so **by the rule: 10 ms of physical motion blur does NOT hurt** the plain DAgger head at 10 cm/s.
  - This supports the suspicion that the 1.5 px Gaussian stress test overstated the camera problem.
  - 20 / 40 ms arms pending.
[2026-11-24 15:03 UTC: third goal (user): "set proper baselines and compare with them"; window to ~2026-11-25 15:00 UTC; hourly cron 02d7ebef continues]
- **Baseline comparison B1: the best policy that runs on the Pi** (pre-registered before any of these numbers are computed).
  - **Candidate:** dagger2 (12M head + 9.5M NPU encoder; 47.5 ms on the board → async d2 E8 in simulation; g141). Also reported: the one-file both-suites head (g170) and the shipped si3v (g121).
  - **Baselines, each at its own Pi-feasible latency, same cells** (release belt, random belt 10 cm/s, seeds 5000-8000, 40 clusters, no exclusion):
    - TurboVLA 216M CPU-only, 1.18 s → sync d24 E12, official stats (g121 turbocpu);
    - MINERVA 0.54M, its published execution (every-step replanning + ACT ensembling) at our delay d2 (g121 minerva);
    - SmolVLA 450M at **zero latency**, a generous upper bound since it needs ~30 s on the Pi (g123).
    - **Not Pi-feasible, reported as reference only:** π0.5 at zero latency (g127) and with a 1.2 s pause (g129).
  - **Rule:** "dagger2 is the best Pi-deployable policy at Spatial 10 cm/s" if dagger2 − each of TurboVLA-CPU, MINERVA and SmolVLA has CI > 0. Holm correction over these 3 comparisons is reported alongside.
  - **Gaps to fill next (queued after this analysis):**
    - TurboVLA with NPU vision (~0.35 s, d7) on these fresh seeds;
    - Object-suite baselines at 10 cm/s;
    - SmolVLA at a Pi-realistic latency is not needed: it can only be worse than zero latency.
[2026-11-24 15:05 UTC]
- **B1 verdict (Spatial 10 cm/s, existing same-cell data, 40 / 40 each, no exclusion):** dagger2 63.5 vs.
  - TurboVLA-CPU (1.18 s) 60.0: **+3.5 [−3.0, +10.0]**;
  - MINERVA 55.0: **+8.5 [+4.0, +13.0]**;
  - SmolVLA at zero latency 37.5: **+26.0 [+18.5, +34.0]**;
  - si3v 58.0: +5.5 [+0.5, +10.5];
  - reference π0.5 zero latency 73.5: −10.0 [−16.5, −4.0]; π0.5 with a 1.2 s pause 67.5: −4.0 [−10.5, +2.5].
  - **By the rule: NOT supported** ("best Pi-deployable" fails on TurboVLA-CPU, a tie). Beats MINERVA and SmolVLA.
- **Housekeeping:** found and stopped 3 of my own servers left running for 4 days (MINERVA 9920, TurboVLA 9940 / 9941) — a breach of "stop services after jobs"; logged in REVIEW. Restarted MINERVA 9920 fresh; no other day-old processes.
- **B2 (g182), fills the baseline gaps** (fresh seeds 5000-8000, release belt 10 cm/s, 200 jobs):
  - Spatial: TurboVLA with NPU vision (~0.35 s → sync d7 E12).
  - Object: TurboVLA-CPU (d24), TurboVLA-NPU (d7), MINERVA (d2 async, its execution), SmolVLA (zero latency).
  - Servers: TurboVLA 10000-10007 (8, GPU), MINERVA 9920-9935 (16, CPU), 12 h timers.
  - **Rules (fixed before data):**
    - **(a)** Object: "dagger2_obj (85.0, g162) is the best Pi-deployable policy on Object" if dagger2_obj − each of TurboVLA-CPU, TurboVLA-NPU, MINERVA, SmolVLA has CI > 0.
    - **(b)** Spatial: dagger2 vs. TurboVLA-NPU reported. TurboVLA-NPU is an estimate (its DINOv3 vision did not compile for the Hailo), so it is a hypothetical upper baseline.
    - Holm over each suite's family reported.
[hourly check 2026-11-24 15:31 UTC]
- **g179 rule (a) at 20 ms (arm complete):** dagger2 59.0 vs. clean 63.5, **−4.5 [−9.5, +0.0]**.
  - The upper bound is exactly 0, so the rule's "CI < 0" is **not strictly met**. **Borderline:** physical motion blur starts to cost a few points at 20 ms.
  - Dose so far: 10 ms −2.0, 20 ms −4.5; 40 ms pending.
  - Rule (b) at 20 ms awaits the last dagger2cam_mb20 job (39 / 40).
- No day-old processes. g180 25 / 40; g182 7 / 200.
[hourly check 2026-11-24 16:31 UTC]
- **g179 rule (b) at 20 ms (complete):** dagger2cam − dagger2 under physical motion blur = **+0.0 [−4.5, +4.5]** (59.0 vs. 59.0).
  - **By the rule: the degraded-input head does NOT transfer to physical motion blur at 20 ms.**
  - Reading: at 20 ms physical blur barely hurts the plain head (−4.5, borderline), so there is little to recover. The Gaussian-trained head neither helps nor hurts.
  - **Consequence for the camera story:** at physically plausible exposures (10-20 ms) the camera problem is small, and the stress-test fix is not needed there. It matters only for strong blur (≥ 1 px Gaussian). The 40 ms arm will show whether long exposures bring back the collapse.
- g182: Spatial TurboVLA-NPU 38 / 40; Object baselines starting.
[2026-11-24 17:27 UTC]
- **g179 complete (240 / 240): physically rendered motion blur (exposure integrated over interpolated sim states), Spatial 10 cm/s, dagger2:**

| exposure | dagger2 (clean 63.5) | dagger2cam − dagger2 |
|---|---|---|
| 10 ms | 61.5 (−2.0 [−7.0, +3.0]) | +0.0 [−6.0, +6.0] |
| 20 ms | 59.0 (−4.5 [−9.5, +0.0]) | +0.0 [−4.5, +4.5] |
| 40 ms | 61.5 (−2.0 [−7.5, +3.0]) | −2.5 [−8.5, +2.5] |

  - **Rule (a): no exposure up to 40 ms hurts by the rule.** There is no dose-response (20 ms is the lowest, 40 ms recovers), so the −4.5 at 20 ms reads as noise.
  - **Rule (b): the degraded-input head does not help** under physical blur.
  - **Conclusion:** with physically rendered motion blur at realistic exposures, plus sensor noise up to 4% (g178 A), **the camera does not break the policy at 10 cm/s.** The earlier collapse comes from the 1.5 px Gaussian stress test, which is far stronger than physical motion blur here. The camera-fix result stays valid as a stress-test result, but its practical relevance at plausible settings is small.
  - **Remaining real-camera gaps** (lighting, colour, lens, real sensor) are not modelled; they are out of scope.
[hourly check 2026-11-24 17:31 UTC]
- **B2 (b), Spatial (complete):** dagger2 63.5 vs. TurboVLA with NPU vision (~0.35 s, hypothetical: its DINOv3 did not compile for the Hailo) 64.5, **−1.0 [−7.0, +4.5]**: a tie.
  - On Spatial at 10 cm/s, our 21M on-board policy is statistically tied with TurboVLA (216M) at both its CPU-only and its hypothetical-NPU latency.
- g180 collection complete. The π0.5 servers were stopped by the chain (verified: none running). g181 (eval) launched 17:28. g182 Object baselines 45 / 160.
- [2026-11-24 17:31 UTC] **Considered and dropped (not run):** using spare Pi compute for medoid-of-K sample selection. It is a variant of bidirectional decoding (Liu et al. 2024, already a baseline here: g31, `--bid`), so it is incremental. Logged so it is not re-proposed.
[2026-11-24 17:50 UTC]
- **g181 verdict (privileged vs. non-privileged teacher; 40 / 40, Spatial 10 cm/s under the camfx stress test, no exclusion):**
  - dagger2cam (π0.5 labels clean frames) **62.0** vs. dagger2camNP (π0.5 labels the same degraded frames) **53.5**: **+8.5 [+2.5, +15.0]**. **By the rule: privileged (clean-frame) labels matter.**
  - Decomposition of the +36 stress-test gain:
    - ~+27.5 comes from degraded-input training on fresh on-policy states (camNP vs. dagger2: +27.5 [+16.0, +39.0]);
    - **+8.5 more** from the teacher seeing clean frames.
  - "Privileged" stays in the claim, with its size stated.
  - Practical relevance is still limited to strong blur (g179: physical motion blur at 10-40 ms does not hurt).
[hourly check 2026-11-24 18:31 UTC]
- **g182 Object arms (complete):**
  - dagger2_obj 85.0 vs. TurboVLA-NPU (~0.35 s, hypothetical) 70.5: **+14.5 [+7.5, +22.0]**.
  - vs. MINERVA 0.0: **invalid baseline, excluded from rule (a).** MINERVA's public checkpoint is LIBERO-Spatial-only (QUEUE line 324). On Object it never lifts the object (all episodes: t_lift None, 280 actions). This is out-of-distribution, not a fair comparison. Checked before use, per "analyze before deciding".
  - Rule (a) is therefore evaluated over TurboVLA-CPU, TurboVLA-NPU and SmolVLA (pending: turbocpu 39 / 40, smol 0 / 40).
- MINERVA servers stopped (their arm is done). TurboVLA servers are still needed for turbocpu_obj's last job.
[2026-11-24 18:55 UTC: user — "use the NPU on other VLA models like ours; that is the fair way"]
- **Fairness audit of the baselines** (from the earlier Q30 / C1 work, QUEUE lines 350-352, 509-591):
  - TurboVLA's DINOv3 failed 4 Hailo compile attempts, so g182's turbo7 already uses its *estimated* NPU latency (0.33-0.41 s bracket → d7, the favourable end).
  - SmolVLA's ViT compiles (111 ms per frame on the Hailo) but its CPU language / action part keeps it at ~21 s, so it was given zero latency.
  - MINERVA needs no NPU (8.5 ms).
  - π0.5 does not fit.
- **g183 (strictest fairness, upper bound):** TurboVLA at **zero latency** (sync d0, E12, official stats) on Spatial and Object, the same fresh-seed cells. 80 jobs.
  - **Rule (fixed before data):** "our head is at least as good as TurboVLA under any deployment" if ours − TurboVLA(d0) has a CI lower bound > −5 (non-inferiority margin 5) on a suite; "better under any deployment" if the CI is > 0.
[2026-11-24 19:01 UTC]
- **B2 (a) verdict (Object, 10 cm/s, fresh seeds, 40 / 40 each, no exclusion):** dagger2_obj 85.0 vs.
  - TurboVLA-CPU (1.18 s) 56.5: **+28.5 [+20.5, +37.0]**;
  - TurboVLA-NPU (~0.35 s, hypothetical) 70.5: **+14.5 [+7.5, +22.0]**;
  - SmolVLA at zero latency 58.5: **+26.5 [+18.5, +34.5]**;
  - MINERVA excluded (no Object checkpoint).
  - **By the rule: SUPPORTED. On LIBERO-Object our on-board policy is the best Pi-deployable policy**, every interval above 0. All three pass a Holm correction (all p < 0.001 by the bootstrap intervals' distance from 0).
  - Spatial (B1 / B2b): tie with TurboVLA (CPU +3.5, NPU −1.0), wins over MINERVA and SmolVLA.
  - g183 (TurboVLA at zero latency) running.
[hourly check 2026-11-24 19:31 UTC]
- **g183 Spatial (complete):** dagger2 63.5 vs. TurboVLA at **zero latency** 65.0: **−1.5 [−7.5, +4.0]**.
  - Rule: the CI lower bound −7.5 is not > −5, so **non-inferiority NOT shown** at margin 5. Also not inferior by a significant amount (CI includes 0).
  - **Honest reading:** on Spatial, TurboVLA is ≈ ours at every deployment (zero latency, NPU, CPU). Our advantage there is size and speed only (10× smaller, 47 ms vs. ≥ 0.35 s), not success.
  - Object d0 arm 11 / 40.
[2026-11-24 19:58 UTC]
- **g183 Object (complete):** dagger2_obj 85.0 vs. TurboVLA at **zero latency** 73.0: **+12.0 [+5.5, +18.5]**. **By the rule: better under any deployment on Object** (CI > 0).
  - **Latency vs. skill split on Object (TurboVLA):** zero latency 73.0 → NPU estimate 70.5 → CPU-only 56.5.
    - Our win over a free-inference TurboVLA (+12.0) is **skill** from distillation.
    - The extra +16.5 over the CPU-only TurboVLA actually runnable on the Pi is **latency**.
  - Spatial: tie at every deployment (−1.5 / −1.0 / +3.5).
- All TurboVLA servers stopped (g182 and g183 done); no baseline servers running.
[2026-11-24 19:59 UTC: why DAgger helps more on Object than on Spatial (descriptive decomposition of existing runs)]

| | normal episodes | early-lift / belt-collision class | all |
|---|---|---|---|
| Spatial demo | 69.0 (n 142) | 17.2 (n 58) | 54.0 |
| Spatial dagger2 | **82.5** | 15.8 | 63.5 |
| Spatial TurboVLA d0 | 82.5 | 21.1 | 65.0 |
| Spatial π0.5 | 90.2 | 31.6 | 73.5 |
| Object demo | 61.8 (n 199) | (n 1) | 61.5 |
| Object dagger2 | **85.0** | (n 0) | 85.0 |
| Object TurboVLA d0 | 73.4 | (n 1) | 73.0 |

- **Reading, three parts:**
  - **(i)** DAgger helps the collision class not at all (17.2 → 15.8). That class is 29% of Spatial episodes and ~0% of Object's, so it dilutes the Spatial gain.
  - **(ii)** On normal episodes DAgger reaches a similar level on both suites (82.5 Spatial, 85.0 Object). The Object gain is larger mostly because its demo head starts lower (61.8 vs. 69.0): headroom.
  - **(iii)** On Spatial normal episodes TurboVLA (d0) equals ours (82.5 = 82.5). The Spatial tie is not explained by the collision class; on normal episodes it is a genuine tie.
- **Status:** the Object > Spatial difference is explained descriptively by collision dilution plus headroom. No test was pre-registered; this is a decomposition, not a causal claim.
- **Note:** the collision class comes from our belt pushing the bowl into other objects. Whether that happens on real conveyors is doubtful (the earlier `--safe` flag limits the belt range for this reason). It is reported, not excluded.
[2026-11-24 20:02 UTC]
- **New method / recent-research baseline in our setting: TILDE-style teacher takeover (arXiv 2610.25376), g184 → g185.**
  - **Motivation (from the decomposition above):** DAgger adds nothing on the belt-collision class (17 → 16%), where π0.5 reaches 32%. Teacher *recoveries*, not just labels, may be what that class needs.
  - **Harness:** `--takeover L,O`. If the student has not lifted by step L, or has not succeeded by step O, π0.5 plans for the rest of the episode; every step is still labelled by π0.5.
    - L = 97 (99th percentile of t_lift) and O = 143 (90th percentile of t_ok) of dagger2's own successful episodes (g141). Data-derived, not tuned.
    - Fixed one bug before any data: an inline comment swallowed a line on the first edit; caught by the g69 replay crashing, now a separate comment line, replay re-running.
  - **Training** (`train_t2.py`): takeover episodes are kept only if the teacher's recovery succeeded (TILDE's rule); student-only episodes are kept as in DAgger.
  - **Collection:** dagger2 drives, belt 0 / 5 / 10, seeds 71000-74000, 40 jobs, π0.5 on 10320-10323.
  - **Model:** `t2_ours_dagger2tk.pt` = demos + DAgger r1-2 + the takeover round.
  - **Eval g185:** Spatial 10 cm/s, g141 cells.
  - **Rules (fixed before data):**
    - **(a)** "Teacher takeover beats an equal-size extra DAgger round" if dagger2tk − dagger3 (g144) has CI > 0.
    - **(b)** vs. the strongest baseline: dagger2tk − TurboVLA zero latency (g183, 65.0) has CI > 0 → **beats TurboVLA on Spatial**.
    - Collision-class success reported (descriptive).
[2026-11-24 22:19 UTC]
- **g185 verdicts (TILDE-style teacher takeover; 40 / 40, Spatial 10 cm/s, no exclusion):**
  - **(a)** dagger2tk − dagger3 (an equal-size extra DAgger round) = **+2.5 [−1.0, +6.5]**. **NOT supported.**
  - **(b)** dagger2tk − TurboVLA zero latency = **−1.5 [−8.0, +5.0]**. **NOT supported:** still a tie on Spatial.
  - vs. dagger2: +0.0 [−4.5, +4.5]. Collision class 16.9 vs. 15.8 (no help).
  - **Why (measured in the collection):** π0.5 took over in 17.8% of episodes and **recovered only 19.7% of them.** The teacher cannot rescue most of the student's stalled states, so takeover adds few successful recovery trajectories.
  - This is direct evidence for the one plateau explanation left untested: **the teacher's own limit on the student's failure states.** It was the 5th / 6th candidate, untested until now. The plateau is now plausibly a teacher-capability ceiling: π0.5 cannot recover the states DAgger's student gets stuck in. Descriptive, not pre-registered.
- π0.5 servers stopped by the chain (verified: none running).
[2026-11-24 22:23 UTC]
- **g186: ensemble of 3 training-seed DAgger heads** (uses the Pi's compute slack: ~47 ms per decision vs. a 400 ms E8 interval at 20 Hz; 3 heads ≈ +2 × the ~25 ms head cost).
  - `rt_eval_exp.py --head_ens a.pt,b.pt`: each plan is the mean of all heads' chunks, sampled from the same flow noise. g69 replay with the flag off: exact.
  - Spatial: dagger2 seeds 0-2 (g141 / g145 heads); Object: dagger2_obj seeds 0-2 (g162 / g163). 10 cm/s, fresh seeds, 80 jobs.
  - **Standard technique, not a novel method:** stated up front.
  - **Rules (fixed before data):**
    - **(a)** per suite, ensemble − single seed-0 head has CI > 0;
    - **(b)** Spatial: ensemble − TurboVLA zero latency (65.0) has CI > 0 → beats TurboVLA on Spatial.
  - **Prediction:** small (+2 to +4). Seeds vary only 7.0-9.5 on Spatial, so variance reduction has limited room.
[2026-11-24 22:45 UTC]
- **g186 verdicts (3-seed head ensemble; 40 / 40 per arm, 10 cm/s, no exclusion):**
  - Spatial: ensemble 60.5 vs. seed-0 head 63.5, **−3.0 [−8.0, +2.0]**;
  - Object: 81.5 vs. 85.0, **−3.5 [−7.5, +0.5]**;
  - vs. TurboVLA zero latency: Spatial −4.5 [−11.0, +2.0], Object +8.5 [+3.0, +14.5].
  - **By the rules: (a) NOT supported on either suite; (b) NOT supported.** Averaging chunks from different heads, even with shared noise, does not help and trends slightly worse.
  - That is consistent with flow heads being multi-modal: a mean of modes is not a mode. Prediction (+2 to +4) wrong in sign.
- **Spatial tie with TurboVLA: four principled attempts, none broke it** (extra round, takeover, 5-step interval (not robust), ensemble). Recorded as the honest Spatial result.
[2026-11-24 22:45 UTC]
- **g187: outcome-filtered DAgger** (after "Do As I Do, Not As I Say", arXiv 2610.20989: on-policy distillation inherits teacher failure modes; filtering supervision to completed trajectories recovers much of the benefit).
  - `train_t2.py --succ_only 1`: keep π0.5 labels only from successful student episodes of DAgger r1-2 (79.6% of 770). Same recipe and data otherwise.
  - Eval at Spatial 10 cm/s (g141 cells), 40 jobs; also Object (dagger_obj r1-2 → succ-only), 40 jobs.
  - **Rules (fixed before data):**
    - **(a)** per suite, succ-only − dagger2 has CI > 0;
    - **(b)** Spatial: succ-only − TurboVLA zero latency (65.0) has CI > 0.
  - **Prediction:** a small effect at most. g137 showed self-labels on DAgger states add nothing, and here the labels are kept and the data shrinks by 20%.
[2026-11-24 23:25 UTC]
- **g187 verdicts (outcome-filtered DAgger, succ-only; 40 / 40 per arm, 10 cm/s, no exclusion):**
  - Spatial: 58.5 vs. dagger2 63.5, **−5.0 [−9.5, −0.5]**;
  - Object: 77.5 vs. 85.0, **−7.5 [−12.5, −2.5]**;
  - vs. TurboVLA zero latency: Spatial −6.5 [−12.5, −1.0], Object +4.5 [−2.5, +12.0].
  - **By the rules: NOT supported; filtering significantly hurts on both suites.**
  - **Finding (opposite of "Do As I Do" 2610.20989, which concerned LLM on-policy distillation):** in this robot DAgger, **π0.5's labels on the student's *failed* episodes carry a large part of the benefit.** Dropping the 20% failed episodes removes 5-7.5 points. That is what DAgger theory predicts: the most valuable supervision is on the states where the student errs.
  - Prediction ("small effect at most") wrong: the effect is large and negative.
[2026-11-24 23:26 UTC]
- **g188: class-balanced DAgger** (follow-up of g187: labels on failed student episodes carry much of the value, and they are under-represented, 20% of episodes).
  - `train_t2.py --fail_balance 1`: sample DAgger frames so that frames from successful and from failed episodes have equal total weight. The weight n_success_frames / n_fail_frames is set by the data; no tuning.
  - Same data as dagger2 (r1-2) on both suites. Eval at 10 cm/s, g141 / g162 cells, 80 jobs.
  - **Rules (fixed before data):**
    - **(a)** per suite, balanced − dagger2 has CI > 0;
    - **(b)** Spatial: balanced − TurboVLA zero latency (65.0) has CI > 0.
  - **Prediction:** a small positive effect. Over-weighting failures may also hurt the common case, so a null is likely.
[2026-11-24 23:55 UTC]
- **g188 verdicts (class-balanced DAgger; failed-episode frame weight 1.49 Spatial / 2.98 Object; 40 / 40 per arm):**
  - Spatial: 63.5 vs. dagger2 63.5, **+0.0 [−3.5, +4.0]**;
  - Object: 86.0 vs. 85.0, **+1.0 [−3.0, +5.0]**;
  - vs. TurboVLA zero latency: Spatial −1.5 [−6.5, +3.5], Object +13.0 [+6.0, +20.5].
  - **By the rules: NOT supported (a, b).** Prediction (likely null) holds.
  - **Combined with g187:** removing the failed-episode labels hurts (−5 to −7.5), but up-weighting them does not help (±0). The plain DAgger mixture already uses them at the level that matters.
- **Spatial tie with TurboVLA: 6 principled attempts, none broke it** (extra round, takeover, 5-step interval, head ensemble, outcome filtering, class balancing). Each drew only on π0.5 and existing data; the teacher-recovery ceiling (g184: 19.7%) is the most likely reason.
[2026-11-24 23:56 UTC: a second, different teacher (OpenVLA-OFT) — the lever left after 6 π0.5-only attempts and the closed RL family (Q23 REINFORCE ×2, Q28 PPO + shaping ×2 + replication)]
- **Why:** π0.5 recovers only 19.7% of the student's stalled states (g184), so π0.5-only distillation looks teacher-capped. A teacher with different failure modes might label those states better. Multi-teacher on-policy distillation exists (2610.21522); here it is an edge student on moving objects.
- **Teacher:** moojink/openvla-7b-oft-finetuned-libero-spatial (public, not gated, ~15 GB; downloading to /SSD/huggingface/moojink/). Code: github moojink/openvla-oft (cloned to /SSD/dl_imp_vla/baselines/openvla-oft); own venv env_oft (torch 2.2, their transformers fork).
- **Go / no-go gates (fixed now):**
  - **G1** setup + server in our harness by **2026-11-25 05:00 UTC**;
  - **G2** reproduction on still Spatial bowls ≥ 90% (40 jobs), as for π0.5's gate.
  - If either fails, the second-teacher line is abandoned and reported.
- **If both pass:**
  - **B3:** OFT as a baseline at zero latency on Spatial 10 cm/s (fresh seeds). It cannot run on the Pi (7B).
  - **M1:** one DAgger round of dagger2 relabelled by OFT on the g134 recipe. Rule: dagger2 + OFT round − dagger2 + π0.5 round 3 (dagger3) has CI > 0 at Spatial 10 cm/s.
[2026-11-25 00:33 UTC]
- **OFT G1 PASS** (server in our harness: `baselines/serve_oft.py`; env_oft fixes: tensorflow-metadata 1.14.0 and wandb 0.16.6 for the protobuf 3.20 that TF 2.15 needs).
- **Orientation probe (g189), still bowls:** no rotation 93.3% (30 episodes) vs. rotated 180° 13.3% (15). **No rotation is correct** for our harness frames.
- **Process slip:** a `pgrep -f` pattern matched my own shell (exit 144), the failure mode recorded in memory. It was redone by PID via `ps | awk` on python processes.
- **g190 (G2 gate + B3 baseline):** OFT with no rotation, zero latency (sync d0, its 8-action open loop), fresh seeds 5000-8000: still Spatial (40 jobs) and release belt 10 cm/s (40 jobs). 4 servers 10400-10403.
  - **Rules (fixed before data):**
    - **G2:** still ≥ 90%, else the OFT line stops.
    - **B3 (reference, OFT cannot run on the Pi):** report dagger2 − OFT at 10 cm/s.
  - The M1 rule is unchanged from 00:0x.
[2026-11-25 02:30 UTC]
- **g190 verdicts (OpenVLA-OFT 7.5B, zero latency, its 8-action open loop, fresh seeds, 40 / 40 each):**
  - **G2 PASS:** still Spatial **97.0%**, matching its paper's static LIBERO-Spatial level.
  - **B3:** release belt 10 cm/s **57.0%**. Ours (dagger2, 12M head, at our real ~0.1 s delay) − OFT (zero latency) = **+6.5 [+1.0, +12.0]**.
  - Also: OFT − π0.5 −16.5 [−22.5, −10.0]; OFT − TurboVLA (d0) −8.0 [−13.5, −2.5].
  - **Finding:** the static-LIBERO state of the art (OFT, 97%) is the weakest of the strong VLAs on moving objects, and **our 21M on-board policy beats it** even when OFT gets free inference.
  - Static benchmark rank does not predict moving-object rank (OFT 97 static / 57 moving; TurboVLA ~?/65; π0.5 99 / 73.5).
- **M1 (pre-registered 00:0x), launched as g191:** one DAgger round of dagger2 labelled by OFT (dagger_oft1/, seeds 81000-84000, OFT servers 10400-10403; 8-action labels stitched to 16 in training).
  - **Rule unchanged:** dagger2 + OFT round − dagger3 (+ π0.5 round) has CI > 0 at Spatial 10 cm/s.
  - **Prediction (written before data, from B3):** NOT supported. OFT is weaker than π0.5 on moving objects (57 vs. 73.5), so its labels are unlikely to beat π0.5's. Run anyway as pre-registered; it tests "teacher moving-object skill predicts student gain".
[2026-11-25 04:54 UTC]
- **M1 verdict (g192; DAgger round labelled by OpenVLA-OFT; 40 / 40, Spatial 10 cm/s, no exclusion):**
  - dagger2 + OFT round 64.0 vs. dagger3 (+ π0.5 round) 61.0: **+3.0 [−2.0, +8.0]**. **By the rule: NOT supported.**
  - vs. dagger2: +0.5; vs. TurboVLA zero latency: −1.0 [−6.5, +4.5] (still a tie).
  - Prediction (not supported) holds.
  - **Reading:** a teacher that is *weaker* on moving objects (OFT 57.0 vs. π0.5 73.5) labels about as usefully as a third π0.5 round (64.0 vs. 61.0, n.s.). Neither adds beyond two rounds. Together with g184 (π0.5 recovers ~20% of stalled states), the plateau after two rounds is not specific to π0.5's labels: **both teachers saturate at the same student level (~62-64).**
  - That points away from a pure teacher ceiling and towards a **student-side limit at this interface** (12M head, 7 × 7 × 64 features, 2 frames), even though a 6× larger head did not help (g169): the remaining candidate is the perception interface. Descriptive, not tested.
- No servers running (OFT stopped by the chain; verified 0).
[2026-11-25 04:55 UTC]
- **g193-g195: perception-interface probe** (the last untested plateau candidate; two different teachers saturate the 7 × 7 × 64 student at ~62-64).
  - **Student B** uses the encoder-sweep variant rn50l3: RN50 to layer 3, a **14 × 14** grid, 196 tokens × 64 (4× the spatial tokens). Same head and recipe (`train_t2.py --feat rn50l3`).
  - **Steps:**
    - (1) demo head `t2_l3_demo.pt`;
    - (2) one DAgger round with it driving, π0.5 labels (g134 recipe, belt seeds 91000-94000) → `t2_l3_dagger1.pt`;
    - (3) eval at Spatial 10 cm/s (g132 cells) for both.
  - **Rules (fixed before data):**
    - **(a)** "the interface limits DAgger" if l3_dagger1 − x4_dagger1 (g136, 59.5) has CI > 0. Same rounds, same teacher, only the student's interface differs.
    - **(b)** Descriptive: l3_demo vs. x4_demo (54.0).
  - **Confound, stated now:** rn50l3 also differs in trunk depth / weights, not only resolution, and it is not the Hailo-deployed encoder. This is a mechanism probe, not a deployment candidate.
[hourly check 2026-11-25 05:31 UTC] g194 (b, descriptive): see the tick; g193 collection 3 / 40.
[2026-11-25 05:31 UTC]
- **g194 (descriptive b):** 14 × 14 rn50l3 demo head **29.5** vs. 7 × 7 x4 demo head 54.0, **−24.5 [−32.5, −16.5]**.
  - **Checked before interpreting (analyse before deciding):** this is consistent with the earlier encoder sweep (PART2_LEARNING.md: rn50l3 57% still / 21% at 10 cm/s vs. rn50x4 84 / 34; it fails at placing because layer-3 features see small patches). So it is not a harness bug.
  - **Self-criticism:** the probe is confounded by a *known-weaker* encoder, and I did not grep the write-ups before choosing it. That breaks my own rule (LOOP: search the write-ups before proposing a probe). Rule (a), "l3 DAgger1 > x4 DAgger1", is now almost certain to fail for a reason unrelated to resolution, so it cannot inform the interface question.
  - **What is still informative, labelled post-hoc (rule written now, after g194 but before any l3 DAgger data):** the DAgger *gain* by interface, DiD = (l3_dagger1 − l3_demo) − (x4_dagger1 − x4_demo). x4: 59.5 − 54.0 = +5.5. If the richer spatial interface lets labels be used better, the l3 gain should be larger. **Post-hoc rule:** DiD CI > 0 → the l3 interface converts teacher labels better.
  - The collection (g193) continues (cheap, already running); g195 gives both.
[2026-11-25 08:23 UTC]
- **g195 verdicts (14 × 14 rn50l3 student, one π0.5 DAgger round; 40 / 40, Spatial 10 cm/s, no exclusion):**
  - **(a) pre-registered:** l3_dagger1 63.0 − x4_dagger1 59.5 = **+3.5 [−3.0, +10.5]**. **NOT supported.**
  - **Post-hoc DiD (written after g194, before the g195 data):** DAgger gain l3 (29.5 → 63.0, +33.5) vs. x4 (54.0 → 59.5, +5.5): **DiD +28.0 [+18.0, +39.0]**. By the post-hoc rule, the l3 interface converts teacher labels into much more gain.
  - **But the more important reading:** a very different student (14 × 14, layer-3 trunk, starting at 29.5) ends at **the same ~63** after one round as every other DAgger head on Spatial:
    - x4 dagger2 63.5, dagger3 61.0, OFT-labelled 64.0, takeover 63.5, class-balanced 63.5, wide head 60.5, and now l3 63.0;
    - TurboVLA at zero latency is 65.0.
  - Students, teachers and recipes all converge on ~61-65. The Spatial ceiling is therefore not the student interface, the head size, or the teacher identity. It is plausibly set by the task itself under this belt, e.g. the 29% belt-collision class where every policy except π0.5 sits at ~16-21%.
  - Upper bound if the collision class stays near 18%: 0.71 × 88 + 0.29 × 18 ≈ 68. Descriptive.
- π0.5 servers stopped by the chain (verified 0).
[2026-11-25 08:24 UTC]
- **Decision: no further method runs in this window.**
  - The Spatial ceiling (~61-65) is shared by 8 heads and by TurboVLA, so further π0.5-only or recipe variants would be a search for a lucky arm, not a principled test.
  - Levers that remain, all multi-day:
    - a stronger moving-object teacher (only π0.5 reaches 73.5; OFT 57);
    - a resolution-only interface test (a 14 × 14 encoder distilled from rn50x4, then recollection);
    - a collision-class-specific method.
  - The hourly checks continue to the window end (~15:00 UTC); the final summary is given then.
[2026-11-25 11:04 UTC: user "keep the goal" → the clean interface test (lever 1 of 3)]
- **Resolution-only interface test** (fixes the g193-g195 confound). Both arms use the **same rn50x4 CLIP weights**:
  - **7 × 7:** 224 px, the features our heads are trained on;
  - **14 × 14:** 448 px, new `enc.py` variant rn50x4h.
  - Features for the 52,970 Spatial demo frames via `enc_sweep/embed_x4h_spatial.py`, same preprocessing as embed_enc.py, PCA-64 fitted on 1,200 frames (73.7% variance kept at 14 × 14).
  - **Arms:**
    - **7 × 7:** t2_ours_demo evaluated with the rn50x4 teacher encoder at test (`t2_x4_demo_teach.pt`; same weights, `feat` switched from the distilled x4dn3);
    - **14 × 14:** `t2_x4h_demo.pt` (same head, recipe and data; grid 14).
  - **Stage 1 (g196):** Spatial 10 cm/s + still, fresh seeds, 160 jobs.
  - **Rules (fixed before data):**
    - **S1:** "resolution helps the demo-only head" if 14 × 14 − 7 × 7 at 10 cm/s has CI > 0.
    - **Stage 2 only if S1 passes:** one π0.5 DAgger round per arm, then the same rule on the DAgger heads, plus the comparison with TurboVLA zero latency (65.0).
    - If S1 fails, the interface is not the lever at this resolution.
  - **Caveats, stated now:** the 7 × 7 arm uses the teacher encoder, not the Pi's distilled x4dn3, so neither arm is Pi-deployable as is; the PCA retains less variance at 14 × 14 (73.7%).
[2026-11-25 12:03 UTC]
- **S1 verdict (resolution-only interface test, g196; same rn50x4 weights, 40 / 40 per arm, fresh seeds, no exclusion):**
  - 10 cm/s: 14 × 14 **38.5** vs. 7 × 7 **36.0**, **+2.5 [−5.0, +10.0]**. **By the rule: NOT supported.**
  - Still: 62.0 vs. 68.0, −6.0 [−17.5, +5.5].
  - **Per the rule, stage 2 (DAgger per arm) is not run. Doubling the spatial resolution of the student's interface does not help.**
  - **The interface-resolution explanation of the Spatial plateau is ruled out**, at least at 14 × 14 with PCA-64.
- **Side finding (descriptive, checked before reporting):** the *same* demo head scores 36.0 / 68.0 (10 cm/s / still) with the rn50x4 teacher encoder at test, vs. 54.0 / 92.0 with the distilled, noise-trained x4dn3 Pi encoder (−18.0 [−26.0, −10.5]).
  - The harness pipeline matches embed_enc.py (same resize, normalisation, PCA, Is). The likely cause is a domain shift: training features come from the dataset's compressed videos, test frames are clean renders, and the noise-trained student encoder is robust to it while the raw teacher is not. Untested.
  - It means our distilled NPU encoder is *better* in closed loop than the encoder it was distilled from. Consistent with the earlier noise-training result (PART2_LEARNING.md item 5).
[2026-11-25 15:01 UTC: the collision-class lever, characterised from existing traces (g147 dagger3 / demo, g148 π0.5); no new runs]
- **Collision-class episodes (Spatial 10 cm/s, early lift < 30 steps; ~29% of episodes):**
  - the bowl first rises at step ~8 (median);
  - in failures it rises **~15 cm within 30 steps** (dagger3 14.9, demo 14.7, π0.5 15.2), and no policy ever closes near it;
  - successes in this class rose only ~4-5 cm.
- **Reading:** the belt writes the bowl's position directly and pushes it into another object; MuJoCo then ejects it. These are largely **physically invalid episodes, a simulator artefact**, which is why the earlier per-arm exclusion rule (t_lift < 30) existed.
- **Consequences:**
  - (i) the Spatial "ceiling" is ~29% artefact episodes plus a **real tie on valid episodes** (dagger2 82.5 = TurboVLA d0 82.5);
  - (ii) a method aimed at this class would target a simulator bug, so this lever is **ruled out**. The fix is benchmark-side (`--safe` belt range).
- All three listed levers are now resolved:
  - interface: ruled out (g196);
  - stronger teacher: unavailable (OFT weaker);
  - collision class: a simulator artefact.
[2026-11-25 15:02 UTC]
- **g197: camera-robust policy vs. the strongest Pi-deployable baseline under the same camera degradation** (a pre-registered robustness comparison).
  - The harness now passes camera effects to remote baselines too (`P.fx` when --pblur / --pnoise / --pbright are set); g69 replay pending.
  - TurboVLA at **zero latency** (its most favourable deployment), Spatial 10 cm/s, fresh seeds, 1.5 px blur + 2% noise (the g173 / g176 stress test), 40 jobs.
  - **Rule (fixed before data):** "privileged camera distillation beats the strongest baseline under camera degradation" if dagger2cam under camfx (62.0, g176) − TurboVLA d0 under camfx has CI > 0. Also reported: plain dagger2 under camfx (26.0) vs. TurboVLA.
  - **Caveat, stated now:** the degradation is the uncalibrated stress test; physical motion blur at 10-40 ms does not hurt (g179), so this is a robustness claim, not a deployment claim.
[2026-11-25 15:14 UTC: new 24 h goal window (user re-set /goal; to ~2026-11-26 15:15 UTC; hourly cron 6cbfa2fe)]
- **Plan:**
  - finish g197 (camera-robust policy vs. TurboVLA under the same degradation);
  - **third-suite replication on LIBERO-Goal** (generality of both the method and the baseline comparison);
  - a recent-research check for anything new since 11-24.
- **LIBERO-Goal replication (g198+):**
  - **Data:** `train_t2.py --suite goal` (instructions in `baselines/data/goal_instructions.json`, from earlier g114 runs). Demo head `t2_goal_demo.pt` training now.
  - **Moving objects:** most Goal tasks move a free object (bowl, wine bottle, cream cheese); tasks on fixtures (drawers, stove, push plate) keep the harness's free-object belt.
  - **Steps:**
    - (1) π0.5 reproduction gate on still Goal (≥ 90%) + π0.5 at 10 cm/s;
    - (2) demo-head eval;
    - (3) DAgger r1 → r2 with π0.5 labels (g134 recipe);
    - (4) eval dagger2_goal;
    - (5) baselines on Goal at 10 cm/s: TurboVLA CPU / NPU / zero latency, SmolVLA zero latency.
  - **Rules (fixed before data):**
    - **(a)** dagger2_goal − demo_goal (10 cm/s, no exclusion) has CI > 0 → the DAgger effect replicates on a third suite.
    - **(b)** "best Pi-deployable on Goal" if dagger2_goal − each of TurboVLA CPU / NPU and SmolVLA has CI > 0; TurboVLA d0 is reported as the strictest comparison.
    - **Gate:** if π0.5 Goal still < 90%, the teacher is not valid on Goal and (3)-(4) stop.
- [2026-11-25 15:15 UTC] **g198 queued** (π0.5 on Goal, still + 10 cm/s, 80 jobs; π0.5 servers 10320-10323 restarted with 10 h timers).
  - **Harness constraint, stated before data:** at v > 0 the belt needs a *free* target object. On Goal tasks whose target is a fixture (0 open drawer, 7 turn on stove), the moving cell cannot be built and those jobs error out.
  - **Rule addendum (fixed now):** Goal moving-cell comparisons use the tasks whose 10 cm/s jobs run for *all* arms (the intersection of clusters, as compare.py already does). The still gate uses all 10 tasks.
[2026-11-25 15:38 UTC]
- **g197 verdict (40 / 40; Spatial 10 cm/s; all policies see the same 1.5 px blur + 2% noise; TurboVLA at zero latency):**
  - dagger2cam (privileged camera distillation) **62.0** vs. TurboVLA **45.5**: **+16.5 [+10.0, +23.0]**. **By the rule: SUPPORTED.**
  - Under camera degradation, the privileged-distilled 21M on-board policy beats the strongest Pi-deployable baseline even at its most favourable deployment, on the suite where clean-frame performance is a tie.
  - Without the method, plain dagger2 under camfx loses to TurboVLA (26.0 vs. 45.5, −19.5 [−29.5, −10.0]). TurboVLA itself drops 65.0 → 45.5 (−19.5 [−26.0, −13.5]).
  - **Scope and caveats:**
    - the uncalibrated stress test (physical motion blur at 10-40 ms does not hurt, g179);
    - Spatial, one seed;
    - the method is an *application* of privileged distillation (Lopez-Paz 2016; Learning by Cheating; 2610.07745).
  - So the claim is "in the degraded-camera regime, the method makes our edge policy beat a 10× larger VLA". It is not a claim about real-camera deployment.
- TurboVLA servers stopped by the chain (verified 0).
[2026-11-25 15:38 UTC]
- **Two follow-ups of g197 (rules fixed before data):**
  - **g201, held-out degradation:** TurboVLA at zero latency under blur 1.0 px + brightness ×0.7 (g178's setting B, not used in training the camera head), Spatial 10 cm/s, 40 jobs.
    - **Rule:** dagger2cam under B (60.0, g178) − TurboVLA d0 under B has CI > 0 → the win holds on a held-out degradation.
  - **g202, training-seed replication:** `t2_ours_dagger2cam_s1.pt` (seed 1, same data) under the camfx stress test, 40 jobs.
    - **Rule:** dagger2cam_s1 − TurboVLA d0 under camfx (45.5, g197) has CI > 0 → the win replicates over training seeds.
- TurboVLA servers restarted (8, 4 h timers).
[2026-11-25 16:01 UTC: refined goal (user): use recent research to suggest ideas, check novelty, set proper baselines]
- **Recent research on visual robustness of VLAs / visuomotor policies:**
  - StableVLA (2605.18287): augmentation is "the mainstream" robustness method but memorises noise patterns.
  - RobustVLA (ICLR 2026, 2510.00037): input + action robustness; motion blur is a top degradation for OpenVLA.
  - Corruption Restoration Transformer front-end (2602.01158).
  - Agent-centric observation adaptation (2604.24661): π0.5 hurt by motion blur and low light; restoration recovers.
  - Initial-noise selection for diffusion VLAs (2606.14084).
  - LIBERO-Plus (CVPR 2026).
- **Proper baseline for our privileged camera method = corruption augmentation** (standard; no extra teacher queries, no deployment cost). Restoration front-ends would add a model on the Pi, so they are a different cost class (noted, not run).
- **g203: augmentation baseline.**
  - Pi-encoder (x4dn3) features of the Spatial demo frames after the *identical* camfx degradation (`enc_sweep/embed_x4dn3_aug.py`).
  - `train_t2.py --aug_feat`: each demo sample uses its degraded features with p = 0.5; plus DAgger r1-2 (clean), same recipe → `t2_ours_dagger2aug.pt`.
  - Eval under camfx and clean, Spatial 10 cm/s, 80 jobs.
  - **Rules (fixed before data):**
    - **(a)** "privileged on-policy degraded training beats plain augmentation" if dagger2cam (62.0) − dagger2aug under camfx has CI > 0;
    - **(b)** reported: dagger2aug − TurboVLA d0 under camfx (45.5), and dagger2aug clean vs. dagger2 (no-harm, ≥ 60.5).
  - **Cost asymmetry, stated now:** the privileged arm spent one extra collection round (400 episodes of π0.5 labels); augmentation spends none.
[2026-11-25 16:30 UTC] **g201 / g202 verdicts (complete arms, 200 episodes each, no exclusion):**
- **g201, held-out degradation B (blur 1.0 + brightness ×0.7):** dagger2cam 60.0 vs. TurboVLA d0 58.5: **+1.5 [−4.0, +7.0]. By the rule: NOT SUPPORTED** (tie).
  - Context: plain dagger2 under B is 50.0, so it loses to TurboVLA d0 (−8.5 [−15.5, −2.0]). The camera head recovers +10.0 [+3.5, +17.0] over plain dagger2 (g178), bringing it level with TurboVLA but not past it.
  - TurboVLA itself loses little under B (65.0 clean → 58.5), so B is a mild degradation for it; the large g197 margin came from camfx hurting TurboVLA (65.0 → 45.5).
- **g202, training-seed replication under camfx:** dagger2cam_s1 59.0 vs. TurboVLA d0 45.5: **+13.5 [+6.5, +20.5]. By the rule: SUPPORTED.** (Seed 0: +16.5.)
- **Reading:** the win over TurboVLA is robust to the training seed but specific to degradations near the training one (camfx); on a held-out degradation the method only closes the gap. README row to be scoped accordingly.
- TurboVLA servers stopped by the chain (verified: none running).
- **Goal status:** g199 (demo head) done: still 95.0%, 10 cm/s 50.6%. g198 (π0.5) still gate passing so far (98.1%, 160/200 episodes); 10 cm/s 70.0% (110 ep). Wine-bottle tasks 2 and 9 are ~0 at 10 cm/s for *both* arms (to be inspected, not excluded). g200 (DAgger r1 collection) starts on g198.done.
[2026-11-25 16:47 UTC] **g203 verdicts (complete arms, 200 episodes each, no exclusion):**
- **(a)** dagger2cam 62.0 vs. dagger2aug 60.0 under camfx: **+2.0 [−4.0, +8.0]. By the rule: NOT SUPPORTED.** Plain corruption augmentation (no extra teacher round) matches privileged camera distillation.
- **(b)** dagger2aug vs. TurboVLA d0 under camfx: **60.0 vs. 45.5, +14.5 [+8.5, +21.0]**. Clean: dagger2aug 62.0 vs. dagger2 63.5, −1.5 [−8.0, +5.0]; no-harm threshold (≥ 60.5) met.
- **Reading (constructive criticism of our own claim):** the camfx win over TurboVLA comes from *training the head on degraded features*, not from the privileged teacher labels. The cheaper standard method gets it for zero teacher queries. The README "privileged camera distillation" row must credit augmentation; the privileged method is not a contribution on this evidence.
- **g204 (rule fixed before data):** dagger2aug under held-out degradation B (blur 1.0 + brightness ×0.7; augmentation used blur 1.5 + noise only), 40 jobs, Spatial 10 cm/s.
  - Reported against dagger2cam B (60.0, g178) and TurboVLA d0 B (58.5, g201). Rule: "augmentation generalises to a held-out degradation better than privileged distillation" if dagger2aug − dagger2cam under B has CI > 0; "beats TurboVLA on held-out" if dagger2aug − TurboVLA d0 B has CI > 0.
[2026-11-25 17:08 UTC] **g204 verdicts (complete arms, 200 episodes each):** dagger2aug under held-out B 61.5.
- vs. dagger2cam B 60.0: **+1.5 [−4.5, +7.0] → NOT SUPPORTED** (augmentation does not generalise better; the two are tied on held-out too).
- vs. TurboVLA d0 B 58.5: **+3.0 [−3.0, +9.0] → NOT SUPPORTED** (tie).
- **Conclusion of the camera line:** degraded-input training (cheapest form: feature augmentation) beats TurboVLA only on the training degradation; on the held-out one every arm ties. Privileged labels add nothing measurable over augmentation on either setting. The camera line is closed as "standard augmentation reproduced on the Pi head", not a contribution.
- **g198 (π0.5 Goal gate) complete:** still 98.0% (200 ep) ≥ 90% → **gate PASSED**; 10 cm/s 66.2% (160 ep; tasks 0 and 7 error at v > 0 exactly as stated before data). g200 (DAgger r1 collection, 40 jobs) started 17:06 UTC.
[2026-11-25 17:20 UTC] **Goal steps (3)-(5) queued (rules as pre-registered at g198):**
- **g205 chain:** after g200 → train `t2_goal_dagger1.pt` → r2 collection (seeds 101500-104500, π0.5 10320-23 labels) → stop π0.5 servers → train `t2_goal_dagger2.pt` (rounds 1-2) → eval with the g199 protocol (still + 10 cm/s, 80 jobs). Rule (a): goaldag2 − goaldemo at 10 cm/s, CI > 0.
- **g206, Goal baselines at 10 cm/s (160 jobs, same seeds/cells as g199):** TurboVLA CPU (d24), NPU estimate (d7), zero latency (d0), all E12, multi-suite `turbovla_libero.pth`; SmolVLA zero latency. Rule (b): "best Pi-deployable on Goal" if goaldag2 − each of TurboVLA CPU / NPU and SmolVLA has CI > 0; TurboVLA d0 reported as the strictest comparison. Tasks 0 and 7 error at v > 0 for every arm (fixture targets), so comparisons use the 8 free-object tasks.
- TurboVLA servers 10000-10007 started with 4 h timers; the g206 chain stops them.
[2026-11-25 19:36 UTC] **g206 complete (Goal baselines, 10 cm/s, 8 free-object tasks, 160 episodes per arm, no exclusion):** TurboVLA CPU 57.5, NPU estimate 56.9, zero latency 55.6; SmolVLA 40.0. For reference: π0.5 66.2 (g198), our demo head 50.6 (g199); π0.5 − TurboVLA d0 +10.6 [+1.9, +19.4]. Rule (b) verdict waits for goaldag2 (g205). TurboVLA servers stopped by the chain (verified 0). g200 done 18:59; t2_goal_dagger1.pt trained; r2 collection 9/40.
[2026-11-25 19:38 UTC] **P-H0: offline mechanism probe for the proposed uncertainty-triggered Pi ↔ π0.5 hybrid (proposal to the user; this probe only decides whether it is worth a closed-loop test).**
- **Prior art:** VLA-ULAP (2609.18663; local predictor + remote VLA calls, Jetson), AsyncVLA (2602.13476, navigation), flow/diffusion sample-variance as uncertainty (standard). Ours would be the trigger under real delay on moving objects.
- **Data (held out from the head):** dagger_r3 records (40 files, driven by `t2_ours_dagger2.pt`, which trained on r1-2 only), each with π0.5's label chunk at that state.
- **Signal:** u = std over 16 flow samples (different noise) of the head's first 5 normalised actions, mean over the 7 dims. **Target:** e = ‖mean sample − π0.5 label‖ over the first 5 actions (normalised units), i.e. "where calling π0.5 would change the action".
- **Comparators for the trigger (same call budget):** random (AUROC 0.5); the decision's time index in the episode; gripper-open state.
- **Rule (fixed before data):** "the trigger is worth a closed-loop test" if AUROC(u → top-quartile e) ≥ 0.65 with the episode-cluster bootstrap 95% CI excluding 0.5 **and** above both comparators' AUROC. Otherwise the hybrid is not queued with this signal.
- Also reported (not a rule): per-episode mean u vs. episode failure (AUROC).
[2026-11-25 19:43 UTC] **P-H0 verdict (offline, `baselines/hybrid_probe.py`; 57,678 states, 400 held-out episodes; 1 record per control step):**
- AUROC(u → top-quartile e) **0.922 [0.913, 0.931]**; time index 0.801, gripper state 0.566; u − best comparator **+0.121 [+0.105, +0.137]**. Spearman(u, e) 0.766. **By the rule: SUPPORTED → worth a closed-loop test.**
- **Checks against the obvious confound** (failed episodes run to 300 steps and dominate high-e states: top-quartile share 48.5% in failed vs. 7.3% in successful episodes):
  - within successful episodes only: AUROC 0.933; within failed only 0.857;
  - early states only (first 20 / 40 / 60 steps): 0.930 / 0.938 / 0.947;
  - time-stratified (10-step bins): 0.886.
  - So u tracks teacher disagreement *within* phase, not just "late in a failed episode".
- **Caution:** e is disagreement with π0.5, not proven benefit. Early-episode mean u predicts episode failure only weakly (AUROC 0.614), and g185 showed late takeover rescues only 19.7%. Only the closed-loop test can say whether calling at high-u states raises success.
- **Proper baselines, from the closest work (VLA-ULAP 2609.18663, read in full):**
  - ULAP's default trigger is **a fixed accumulator schedule** (local fraction ρ, no uncertainty signal).
  - Their appendix tests image change, action change and kNN "embedding risk" with credit-based borrowing. They found +0.2-2.1% offline RMSE gains and no consistent closed-loop gain, so they kept the fixed schedule. Their remote delay is modelled as 3 control steps.
  - So our trigger must beat **ULAP's fixed schedule at the same call fraction**, plus random-at-equal-budget, never-call and always-call. That is the novelty test: ULAP reports adaptive triggers did not help; we test a flow-sample-spread trigger on moving objects under a real delay.
[2026-11-25 19:48 UTC] **P-H1 (g207/g208): closed-loop uncertainty-triggered Pi ↔ π0.5 hybrid vs. VLA-ULAP's fixed schedule (rules fixed before data).**
- **Harness:** `--hyb u|fixed|random` (rt_eval_exp.py; g69 replay 282 / 280 verified after the edit). At each student decision:
  - `u` calls π0.5 if the head's 16-sample flow spread ≥ τ;
  - `fixed` is ULAP's accumulator (local fraction ρ = 1 − q, first decision calls);
  - `random` calls with probability q.
  - π0.5 sees the frame at the decision; its plan arrives 3 steps (150 ms, ULAP's modelled delay) later, time-aligned to that frame, and runs 5 actions before the student plans again.
- **Setup:** dagger2 head, Spatial 10 cm/s, the g141 cells/seeds (40 jobs × 5 = 200 episodes per arm); 8 π0.5 servers 10330-37.
- **τ = 0.05083** = the 75th percentile of u on the held-out r3 states (target call fraction 0.25), set from P-H0 only.
- **Stage 1 (g207):** H-u and H-all (always call, `fixed` q = 1).
- **Stage 2 (g208):** H-fixed and H-random at q* = H-u's realised call fraction (calls / decisions, pooled, rounded to 0.01), so every trigger has the same budget.
- **Rules:**
  - **(a)** "the uncertainty trigger beats ULAP's fixed schedule" if H-u − H-fixed has CI > 0 (none-exclusion cluster bootstrap);
  - **(b)** "beats random at equal budget" if H-u − H-random has CI > 0;
  - **(c)** "the hybrid lifts the on-board policy" if H-u − dagger2 (g141, 63.5) has CI > 0.
- **Reported:**
  - the share of H-all's gain recovered at q*: (H-u − g141) / (H-all − g141);
  - H-u vs. TurboVLA at zero latency (65.0, g183), the strictest Pi-deployable baseline, where every on-board policy so far ties.
- **Not claimed:** Pi cost of 16 samples (to be measured on the board before any deployment claim); real network delay (150 ms is modelled; stage 3 at 400 ms only if (a) holds).
- [2026-11-25 19:52 UTC] User go-ahead ("you can test"): P-H1 chain started now instead of after g205r2 (8 new π0.5 servers 10330-37 alongside 10320-23). Rules unchanged.
[2026-11-25 21:18 UTC] **LIBERO-Goal verdicts (g205 vs. g199 / g206 / g198; 10 cm/s, 8 free-object tasks, 160 episodes per arm, no exclusion):**
- **(a) DAgger replicates on a third suite:** goaldag2 65.0 vs. goaldemo 50.6, **+14.4 [+5.0, +24.4] → SUPPORTED.** Still: 97.5 vs. 95.0 (+2.5 [−1.5, +7.5]). goaldag2 vs. π0.5 at 10 cm/s: −1.2 [−8.1, +6.9] (the student reaches its teacher).
- **(b) best Pi-deployable on Goal: NOT SUPPORTED** (the rule needs every CI > 0):
  - TurboVLA CPU: 57.5, +7.5 [−0.6, +15.0];
  - TurboVLA NPU estimate: 56.9, +8.1 [−0.6, +18.1];
  - SmolVLA: 40.0, +25.0 [+15.0, +36.2] ✓.
  - Reported (strictest): TurboVLA at zero latency 55.6, +9.4 [+1.3, +16.9]. That CI is > 0, but TurboVLA d0 scoring below its own CPU deployment (55.6 vs. 57.5) shows the TurboVLA arms differ by noise. So the honest reading is "ahead by ~8-9 points, not resolved at n = 160 for the CPU / NPU deployments".
- **Pattern across the three suites:** Object clear win, Goal ahead but unresolved, Spatial tie. The DAgger gain itself replicates on all three.
- π0.5 servers 10320-23 stopped by the chain.
[2026-11-25 21:23 UTC] **Pi cost of the hybrid trigger (measured on the board; deployed numpy flow head, same layer shapes, 4 flow steps, random weights, 30 runs):**
- 1 sample 13.6 ms; 4 samples 39.2 ms; 8 samples 49.9 ms; 16 samples 70.2 ms (median, 1 BLAS thread; 4 threads is slower: 23.0 / 69.8 / 76.6 / 83.9 ms).
- So the 16-sample trigger used in g207 would add ~57 ms to the ~45 ms decision: ~102 ms, more than the 2-step (100 ms) budget the simulation assumes. **g207 / g208 are therefore an idealised-cost test of the trigger**, not yet a deployment-faithful one.
- **Offline, fewer samples keep most of the signal** (same P-H0 data): AUROC 4 samples 0.899 [0.888, 0.909]; 8 samples 0.916 [0.906, 0.926]; 16 samples 0.922. Time index stays ~0.80.
- 4 samples: ~45 + 26 ≈ 71 ms < 100 ms, so the d = 2 assumption holds on the board.
- **P-H2 (pre-registered now, runs only if P-H1 rule (a) holds):** deployment-faithful confirmation with `--hyb_ns 4`.
  - τ is the 4-sample u quantile at the realised q* of P-H1 (from `hybrid_probe_t2_ours_dagger2_ns4.npz`; e.g. q 0.35 → τ 0.03419).
  - Arms: H-u4 vs. H-fixed at matched budget, same cells. Rule: H-u4 − H-fixed CI > 0.
[2026-11-25 21:31 UTC] **P-H1 stage 1 complete (g207, 200 episodes per arm, no exclusion); q* = 0.32 (g208 at matched budget running).**
- **(c)** H-u 61.5 vs. dagger2 alone 63.5: **−2.0 [−6.5, +2.5] → NOT SUPPORTED.**
- **Reported:** H-all (call π0.5 at every decision) 62.5 vs. dagger2: −1.0 [−6.5, +4.0]; H-u vs. TurboVLA d0: −3.5 [−10.0, +2.5].
- **Analysis before any NO-GO** (π0.5 alone at 10 cm/s, zero latency, E5 scores 73.5, g127). Calling π0.5 at *every* decision buys nothing here, so no trigger can win in this protocol; the ceiling is the protocol, not the trigger. Candidate mechanism, from how the protocol executes:
  - LIBERO actions are end-effector *deltas*. In `aligned` mode π0.5's chunk runs from index 3 (the 150 ms it took), after the student has moved the arm in the meantime.
  - So π0.5's first three motions are skipped, and indices 5-7 lie beyond the 5-step horizon it is ever executed on (the teacher-horizon cliff, g160).
  - Our head was trained by DAgger at d = 2 with exactly this offset; π0.5 was not.
- **Related work found this tick (novelty narrowing):** **VLA Handover** (2611.08987, 6 Nov 2026).
  - SmolVLA on board → π0.5 on server, handed over permanently on the first FIPER alert.
  - The alert combines RND novelty with **entropy of B = 16 sampled action chunks**, i.e. a sample-dispersion signal like our u.
  - Results on quasi-static LIBERO with the simulator paused during the wait: Object 94.4% with 3.4 requests/episode vs. server-only 96.8%.
  - **So sample dispersion as a trigger is not new.** What remains ours: per-decision calls while the world keeps moving, an on-board Pi/Hailo student, and the equal-budget comparison to ULAP's fixed schedule.
- **Harness:** added `--hyb_exec hold` (arm holds while the VLA computes; its plan runs from its first action on arrival, i.e. stop-and-think, as π0.5 tolerates: −6 at 1.2 s, g129). g69 replay 282 / 280 and dummy-server test verified; the default `aligned` is unchanged.
- **g209, mechanism probe (rules fixed before data):** H-all with `--hyb_exec hold --hyb_dr 3` and H-all `aligned --hyb_dr 0`, same cells, 80 jobs, 4 extra π0.5 servers 10340-43.
  - If hold-DR3 − dagger2 (63.5) has CI > 0, the protocol (aligned execution of a delta-action teacher) caused the missing headroom. P-H1 is then re-run with `--hyb_exec hold` (u vs. fixed vs. random at matched budget, the same rules (a)-(c)).
  - If neither variant beats dagger2, a remote π0.5 adds nothing to this head at 10 cm/s under any tested execution, and the hybrid direction stops (GO/NO-GO recorded then).
[2026-11-25 22:25 UTC] **P-H1 stage 2 verdicts (g208, q* = 0.32, 200 episodes per arm, no exclusion):**
- **(a)** H-u 61.5 vs. ULAP fixed schedule 62.0: **−0.5 [−6.5, +5.5] → NOT SUPPORTED.**
- **(b)** H-u vs. random 62.0: **−0.5 [−5.5, +4.0] → NOT SUPPORTED.**
- All four arms (H-u, fixed, random, always-call) sit at 61.5-63.5, equal to dagger2 alone. This is consistent with the protocol ceiling noted at 21:31: when always-call gains nothing, the trigger cannot matter.
- P-H2 (4-sample deployment confirmation) does not run (it required (a)).
- g209 (hold execution / zero delay) decides whether the ceiling is the execution protocol. π0.5 servers 10330-37 stopped by the chain (verified 0).
[2026-11-26 00:38 UTC] **g209 verdict (mechanism probe, 200 episodes per arm, no exclusion):**
- **Always-call π0.5, hold execution, 150 ms:** 67.0 vs. dagger2 63.5, **+3.5 [−3.0, +10.5] → CI includes 0.**
- **Always-call, aligned, zero delay (executes 8 actions, see review 24):** 66.0 vs. dagger2, +2.5 [−4.0, +9.0].
- **Hold vs. aligned at 150 ms:** +4.5 [−2.5, +12.0], n.s.
- **References:**
  - hold-DR3 vs. π0.5 alone (E5, no pause, g127): −6.5 [−12.5, −1.0]. The pause costs about as much as the 1.2 s pause did (−6, g129), so the cost is the arm standing still on a moving belt, not the length of the pause.
  - DR0-E8 vs. π0.5 E5: −7.5 [−13.0, −3.0]. π0.5 itself loses ~7 points when executing 8 instead of 5 actions (horizon cliff, now shown on the teacher too).
- **By the pre-registered rule: neither variant beats dagger2 → the hybrid direction stops.**

| Direction | Purpose | Decision | Criterion |
|---|---|---|---|
| Pi ↔ π0.5 hybrid (any trigger) | method novelty vs. VLA-ULAP / VLA Handover | **NO-GO** | even calling π0.5 at *every* decision, with its best execution, gives only +3.5 [−3.0, +10.5] over the on-board head. The trigger has ≤ 3.5 points of headroom at 100% budget, so no budget-limited trigger can be resolved at n = 200 |
| uncertainty signal (flow-sample spread) | failure / disagreement detection | **park** | offline AUROC 0.92 is real, but VLA Handover already uses sample-dispersion triggers. It has no closed-loop value for this head |
| `--hyb_exec hold` finding | protocol | **keep (reported)** | a delta-action VLA's chunk cannot be executed time-aligned after another policy moved the arm (aligned −4.5 vs. hold, n.s.) |

- **Correction (00:39 UTC, after checking g130 before writing it up):** the server-only π0.5 at realistic latency still leads the on-board head. Sync, E5, release belt, same cells: 100 ms 70.0 (+6.5 [+1.0, +12.0] over dagger2), 200 ms 69.0 (+5.5 [−1.5, +12.0]), 1.2 s 67.5.
  - So the hybrid's always-call-hold arm (67.0, a 150 ms pause per 5 actions) is about what server-only π0.5 gives at that latency (noise: π0.5 is unseeded).
  - The pause effect is graded, not saturated: 0 / 100 / 200 / 1200 ms → 73.5 / 70.0 / 69.0 / 67.5. The g209 line above ("costs about as much as the 1.2 s pause") overstated saturation.
  - **Scope of the negative:** a server π0.5 does not *add* to the on-board head through per-decision calls. Run server-only at ≤ 100 ms, it is still ~5-6 points better on Spatial. The on-board case rests on Object (best Pi-deployable) and on running with no server at all.
- π0.5 servers 10340-43 stopped by the chain (verified 0).
[2026-11-26 00:51 UTC] **Next direction after the hybrid NO-GO: Q-Pi3, the Goal heads on the real Pi 5 + Hailo-8L (hardware-in-the-loop, g210).** Completes the board check for the third suite. Simulation gives DAgger +14.4 on Goal; Object survived the board (+20.0), Spatial was unresolved.
- **Pi files:** `t2_goal_demo_pi_full.pt`, `t2_goal_dagger2_pi_full.pt`. Exported as a direct copy of sd + normalisation, plus the 40-task CLIP text table; the table equals a fresh encoding to 4e-7, and the task order matches the client's `names.index(desc)`.
- **Setup (the Q-Pi2 protocol):** demo then dagger2, serial; 24 jobs each (Goal free-object tasks 1-6, 8, 9 × scene seeds 5000 / 6000 / 7000 × 5 episodes = 120 episodes per arm); release belt 10 cm/s, E8, nfe 4, `--dauto 1`. The chain starts, swaps and stops the Pi servers and the tunnel.
- **Rule (fixed before data):** "the Goal DAgger gain survives the board" if Pi dagger2 − Pi demo has a point estimate ≥ +7 (half the simulated +14.4) and CI > 0. Board vs. simulation per head on the same cells reported.
- Also noted (not pursued): `--safe 1` does not remove the collision class on Spatial task 5 (early lifts at steps 9-19 remain with the shrunk range 0.015), so the benchmark-side fix is not ready.
- [2026-11-26 00:54 UTC] Q-Pi3 first launch aborted before any result: the Goal pi_full files pickled numpy-2 arrays, and the Pi (numpy 1.24) could not load them. Chain, tunnel and Pi servers stopped, partial logs deleted. Re-exported with tensors (as the Object files were), load verified on the Pi, relaunched; both Pi servers report ready.
[2026-11-26 04:55 UTC] **Q-Pi3 verdict (g210; Goal heads on the real Pi 5 + Hailo-8L, 24 clusters × 5 episodes, 10 cm/s, E8, no exclusion):**
- **Pi dagger2 65.0 vs. Pi demo 44.2: +20.8 [+11.7, +31.7]. Rule (point ≥ +7, CI > 0): PASS** — the Goal DAgger gain survives the board.
- Board vs. simulation on the same cells: dagger2 65.0 vs. 66.7 (−1.7 [−7.5, +4.2]); demo 44.2 vs. 49.2 (−5.0 [−13.3, +2.5]).
- Simulation gain on the same cells: +17.5.
- Median decision time on the board: 46.6 ms (6,175 decisions).
- **The DAgger gain now survives the board on 2 of 3 suites** (Object +20.0, Goal +20.8); Spatial was +6.0 [−4.0, +16.0] at n = 100, unresolved.
- Pi servers and tunnel stopped by the chain (verified: 0 local processes; chain printed "pi servers stopped"). **Files left on the Pi:** `t2_goal_{demo,dagger2}_pi_full.pt` (2 × 48 MB) and the q-pi3 logs.
[2026-11-26 04:57 UTC] **g211: on-board head vs. the server VLA at realistic round trips, on all three suites (proper baseline for "why run on the Pi?"; rules fixed before data).**
- **Motivation:** after the hybrid NO-GO, the deployment question is binary: run our 21M head on the board (46.6 ms per decision, measured) or send every decision to π0.5 on a server. Spatial is already measured (π0.5 sync E5 at 0 / 100 / 200 / 1200 ms → 73.5 / 70.0 / 69.0 / 67.5 vs. ours 63.5; g127, g130, g129). Object and Goal have only π0.5 at zero latency (80.0, g150; 66.2, g198).
- **Runs:** π0.5 sync E5 with a 100 ms and a 200 ms round trip (`--d 2` / `--d 4`), Object and Goal, the same cells as g150 / g198. 160 jobs, 8 π0.5 servers 10350-57 (4 h timers, stopped by the chain).
- **Rules (per suite S and round trip r ∈ {100, 200 ms}, no exclusion, cluster bootstrap):**
  - "the on-board head beats the server VLA at r" if ours(S) − π0.5(S, r) has CI > 0;
  - "the server beats the on-board head at r" if CI < 0; otherwise a tie.
  - Ours = dagger2 heads: Object 85.0 (g162), Goal 65.0 (g205), Spatial 63.5 (g141).
- **Reference at zero latency:** Object +5.0 [−0.5, +10.5], Goal −1.2 [−8.1, +6.9], Spatial −10.0 [−16.5, −4.0].
- **Scope:** server compute is treated as part of the round trip (π0.5 itself takes ~100 ms on a GPU), so 100 ms is a lower bound for any real server.
[2026-11-26 05:54 UTC] **User: "why are you stopping finding new methods?"** I had recommended framing the project as system + measurement; that was my judgement, not a project rule, so the method search continues. **New method line: best-of-K action selection with a teacher-distilled verifier (P-V).**
- **Why this, from measured failure modes:**
  - On valid Spatial episodes π0.5 still leads by ~7 points (82.5 vs. 90.1, g141 vs. g127). The failures are tracking (`no_close` is the largest class, g147).
  - Every *training* lever saturated at ~62-65 (more rounds, a second teacher, a bigger head, resolution, filtering).
  - Selecting among the head's *own* samples at test time is untested here. The only selector tried was bidirectional decoding's backward-coherence criterion, which added nothing (item 4).
  - It costs no extra decision time on the board if K ≤ 4 (4 samples 39 ms; 4 + encoder ≈ 71 ms < 100 ms).
- **Prior art:** RoboMonkey (test-time sampling + a VLM action verifier, 2025), V-GPS (value-guided policy steering with an offline-RL Q-function, 2024), bidirectional decoding (Liu et al. 2024). Ours would be a teacher-distilled verifier small enough to run next to a 21M edge policy within its decision budget.
- **P-V0, headroom first (lesson of review 25: bound the gain with the cheapest decisive arm before building the method):**
  - `--sel_k K --sel oracle`: the head samples K chunks. The one nearest to π0.5's chunk on the same frame (first 5 actions, range-normalised) is executed. The π0.5 query costs no simulated time, so this is an upper bound for any learned verifier.
  - g69 replay 282 / 280 and dummy-server test verified; defaults unchanged.
  - Arms: K = 4 (Pi-feasible) and K = 16; dagger2, Spatial 10 cm/s, the g141 cells (200 episodes each); 8 π0.5 servers 10360-67.
- **Rules (fixed before data):**
  - **(a) headroom exists** if oracle-K4 − dagger2 (63.5, g141) has CI > 0. Then a learned verifier is trained (pre-registered separately).
  - **(b)** if only K16 passes, the headroom needs more samples than the board's budget (reported, not pursued on the Pi).
  - If neither passes, selection among the head's own samples cannot close the teacher gap: the needed actions are outside its sample support. NO-GO for verifier selection.
  - Reported: both arms vs. TurboVLA d0 (65.0) and π0.5 (73.5).
[2026-11-26 06:05 UTC: new 24 h goal window (user re-set /goal, now including cleanup of GPU memory / storage / temporary files on the Pi and GS11; to ~2026-11-27 06:00 UTC; hourly cron 73e2af7d replaces 6cbfa2fe)]
- **Cleanup pass:**
  - **Deleted (regenerable, closed experiments):** turbo_ft/rn50x4h_spatial.npy (2.66 GB, g196; regenerate with enc_sweep/embed_x4h_spatial.py) and turbo_ft/x4dn3aug_spatial.npy (0.66 GB, g203; enc_sweep/embed_x4dn3_aug.py).
  - **Also deleted:** two replay-verified harness backups (pre_hyb, pre_hold; pre_sel kept until the selector line closes), the 8 log symlinks used by the g212 chain, scratchpad test outputs, and /tmp/hyb_bench.py on the Pi.
  - **Pi:** no servers running, 4.5 GB free; the Goal pi_full files (2 × 48 MB) are kept as deployment artefacts.
  - **GPU:** all memory is held by running batches (16 π0.5 servers for g211 / g212 plus their eval jobs).
  - **/SSD is 93% full (151 GB free).** Older large dl_imp dirs that are candidates for removal, not deleted without asking: si/ 42 G, dfc2-4/ 24 G, es/ 7.5 G.
- [2026-11-26 06:08 UTC] **/SSD cleanup (user: "you can remove unimportant and unused things in /SSD"):** free space 151 → 266 GB. Rule used: delete only re-downloadable items not read for ≥ 11 months (ext4 relatime access times):
  - HF dataset caches red_pajama-1T sample (25 G, last read 2024-08), slim_pajama-6B (23 G, 2024-11), datasets/downloads (20 G, 2025-05);
  - HF models gpt2-large (24 G, 2025-04), openvla-7b (14 G, 2025-06), opt-1.3b (7 G, 2025-12).
  - Everything read in 2026 and everything not re-downloadable was kept.
[2026-11-26 06:37 UTC] **g211 verdicts on complete arms (no exclusion; ours = dagger2 heads):**
- **Object, 100 ms:** ours 85.0 vs. π0.5 82.0, +3.0 [−3.0, +9.0] → **tie**.
- **Object, 200 ms:** ours 85.0 vs. π0.5 79.0, **+6.0 [+1.0, +11.0] → the on-board head beats the server VLA.**
- **Goal, 100 ms:** 65.0 vs. 65.0, +0.0 [−7.5, +7.5] → **tie**.
- Goal 200 ms is still running (6/32).
- **Reading so far (with Spatial, g130: server ahead at 100 ms +6.5, n.s. at 200 ms):**
  - On Object the on-board 21M policy matches a 3.6B server VLA at a 100 ms round trip and beats it at 200 ms.
  - On Goal it matches at 100 ms.
  - On Spatial the server keeps its lead at 100 ms.
  - The crossover round trip is ≤ 200 ms on Object and lies above 200 ms on Spatial.
[2026-11-26 07:12 UTC] **g211 complete.** Goal 200 ms: 65.0 vs. π0.5 64.4, +0.6 [−7.5, +8.8] → **tie**.

| suite | π0.5 at 0 ms | 100 ms | 200 ms | ours (on board, 46.6 ms) | verdict at 100 / 200 ms |
|---|---|---|---|---|---|
| Object | 80.0 | 82.0 | 79.0 | 85.0 | tie / **on-board wins (+6.0 [+1.0, +11.0])** |
| Goal | 66.2 | 65.0 | 64.4 | 65.0 | tie / tie |
| Spatial | 73.5 | 70.0 | 69.0 | 63.5 | **server wins (+6.5 [+1.0, +12.0])** / tie (+5.5 [−1.5, +12.0]) |

- **Reading:** in this benchmark, with round trips of 100-200 ms (a lower bound for a real server), the 21M on-board policy is never significantly worse than the 3.6B server VLA on Object and Goal. On Object at 200 ms it is better. Spatial is the exception at 100 ms.
- π0.5 servers 10350-57 stopped by the chain (verified 0).
[2026-11-26 07:24 UTC] **P-V0 verdict (g212, oracle best-of-K, Spatial 10 cm/s, 200 episodes per arm, no exclusion):**
- **(a)** oracle-K4 65.0 vs. dagger2 63.5: **+1.5 [−2.5, +5.5] → NOT SUPPORTED.**
- **(b)** oracle-K16 62.0: −1.5 [−5.5, +2.5] → NOT SUPPORTED.
- Reported: K4 vs. TurboVLA d0 65.0, +0.0; K16 vs. π0.5 −11.5 [−17.5, −5.0].
- **By the rule: NO-GO for verifier selection.** Even a perfect teacher-matching selector among the head's own 4 or 16 samples cannot lift it, so the actions π0.5 would take are not in the head's sample support at these states.
  - Together with the hybrid result (always-call +3.5 n.s.), the Spatial gap is not a decision-time problem in either form (calling the teacher, or choosing among own samples). It is a property of the learned policy, and every training lever tried saturated at ~62-65.
- Cleanup: π0.5 servers 10360-67 stopped by the chain (GPUs at 1 MiB each after), harness backup `pre_sel` deleted.

| Direction | Decision | Criterion |
|---|---|---|
| best-of-K verifier (P-V) | **NO-GO** | oracle headroom +1.5 [−2.5, +5.5] at K4, −1.5 at K16 |

**Next (pre-registered now): LIBERO-10 (long-horizon), the fourth suite, for method generality and proper baselines.**
- **Why:** the closest prior work fails exactly here (VLA Handover: Long 63.6% vs. server-only 93.2%). DAgger, the board result and the edge-vs-server answer are so far shown on short-horizon suites only. The 21M head on 520-step, two-object tasks is the hardest test of the method.
- **Data:** `train_t2.py --suite ten` (instructions in `baselines/data/libero10_instructions.json`, from the g99 task descriptions). Demo head `t2_l10_demo.pt` training now (cuda:0).
- **Steps** (the Goal protocol):
  - (1) g213: π0.5 gate (still ≥ 85%, the official π0.5 LIBERO-10 level is ~92%) + π0.5 at 10 cm/s;
  - (2) g214: demo-head eval, still + 10 cm/s;
  - (3) DAgger r1 → r2 with π0.5 labels;
  - (4) eval dagger2_l10;
  - (5) baselines at 10 cm/s: TurboVLA CPU / NPU / zero latency, SmolVLA zero latency.
- **Rules (fixed before data):**
  - **(a)** dagger2_l10 − l10demo at 10 cm/s, CI > 0 → DAgger replicates on long-horizon tasks;
  - **(b)** best Pi-deployable on LIBERO-10 if dagger2_l10 − each of TurboVLA CPU / NPU and SmolVLA has CI > 0;
  - **gate:** π0.5 still < 85% → (3)-(4) stop.
- **Stated before data:** tasks whose belt target is a fixture error at v > 0 for every arm. Comparisons use the intersection of clusters.
- **Servers:** 8 π0.5 servers 10370-77, 10 h timers, stopped by the last chain step that needs them.
[2026-11-26 08:44 UTC] **LIBERO-10 step (1)-(2) complete:**
- **g213 gate:** π0.5 still 92.5% (200 episodes) ≥ 85% → **PASSED** (matches its published ~92%). π0.5 at 10 cm/s: 75.5%.
- **g214:** demo head still 85.5%, 10 cm/s 54.5%. π0.5 − demo at 10 cm/s: +21.0 [+13.0, +29.0], the headroom DAgger can close.
- **No fixture errors on LIBERO-10:** all 10 tasks run at 10 cm/s.
- Task 5 (book → caddy) is 0% at 10 cm/s for both arms (lifted at step ~50-85, never placed; still 100%), the same pattern as the Goal wine-bottle tasks. It hits every arm equally; the cause is to be inspected.
- The g215 chain applied the gate itself and started DAgger r1 (40 jobs, P 16, π0.5 10370-77).
- [2026-11-26 08:50 UTC] **Task 5 (book → caddy) at 10 cm/s, inspected with `--trace` (demo head, 2 episodes):**
  - The book is never in the hand. The gripper closes ~7-8 cm above the thin, moving book (hand z 0.97-0.98 vs. book 0.90), the release belt then stops, and the arm carries an empty gripper to the caddy.
  - So this is a real grasp-timing failure on a thin moving object (the "closes off the target" mechanism of the 10 cm/s open problem), not a harness bug. It is kept in all comparisons.
  - Side note: `t_lift` fired at step 52 in one episode while the book rose only 1.6 cm (spawn-settle z0). This is not used in any rule (no-exclusion arms only).
[2026-11-26 08:52 UTC] **New training-signal method (review 26: "the Spatial gap needs a new training signal"): DART-style noise-injected DAgger (P-D).**
- **Why:**
  - P-V0 showed the teacher's actions lie outside the head's sample support at the failure states, although DAgger trains on teacher labels at the states the head visits.
  - DART (Laskey et al. 2017) widens the training state distribution around the policy's own trajectory with injected noise whose covariance matches the policy's error, so the teacher labels recoveries from the deviations the policy will actually make. It is a standard imitation baseline we never ran against DAgger here.
  - Ours would be DART + DAgger for a VLA → edge distillation on moving objects. Not a new algorithm, a principled lever we have not tested.
- **Noise level (not tuned):** per-dimension std of (head's first action − π0.5's first action) on the held-out r3 states (`baselines/dart_sigma.py`, 57,678 states): xyz 0.163 / 0.142 / 0.254, rot 0.020 / 0.040 / 0.026 (env units). The gripper is left clean. Scale α = 1 as derived (no sweep).
- **Harness:** `--dart SIGMA.npy` adds that noise to arm dims 0-5 of every executed action. g69 replay 282 / 280 verified; smoke OK.
- **g217c (collection):** the r3 protocol exactly (dagger2 driving, the r3 seeds 19000-22000 and init states, vset 0 / 5 / 10, π0.5 labels), plus DART noise. 40 jobs, 4 new π0.5 servers 10380-83.
- **Train** `t2_ours_dagger2dart.pt` on r1 + r2 + the DART round (same recipe). **Eval g217:** Spatial 10 cm/s, the g141 cells.
- **Rules (fixed before data):**
  - **(a)** "DART beats a clean extra DAgger round at equal data" if dag2dart − dagger3 (61.0, g144; r1-3 clean) has CI > 0;
  - **(b)** "DART lifts the plateau" if dag2dart − dagger2 (63.5, g141) has CI > 0.
  - Reported: vs. TurboVLA d0 (65.0) and π0.5 (73.5).
- [2026-11-26 09:37 UTC] **Recent-research check for P-D (novelty):**
  - **Policy-Calibrated DAgger** (Wang & Kantor, CMU, arXiv 2609.30462, 24 Sep 2026) already combines DAgger with noise calibrated from the policy's own error.
    - Their noise comes from a diffusion policy's spread / partial denoising, computed offline. Noised states are relabelled toward the expert, with no noise in the expert's loop.
    - It beats DAgger without noise and matches the best hindsight noise level. Tested on lever reaching in clutter, 3D sim + 2D reacher, with static targets.
  - So "DAgger + policy-calibrated noise" is published. P-D is a moving-object, VLA-teacher, edge-student test of that idea (noise from measured student-vs-teacher error, injected in the student's loop, labelled by π0.5). It is reported as such, not as a new method.
  - Also related: VLA-OPD (2603.26666, on-policy reverse-KL distillation for VLAs on LIBERO) and VLA-AD (2605.16241, VLA → lightweight student with VLM supervision).
  - VLA-OPD's reverse-KL objective is a candidate next training signal if DART fails: it trains the student on its own samples, scored by the teacher's likelihood. That is not possible here without π0.5 likelihoods (flow model, no tractable density), so not queued.
[2026-11-26 11:18 UTC] **User: "how do we select where to run, Pi or server?"** Post-hoc, cross-fitted routing analysis on existing arms (no new runs). Per-task routing was chosen on half the scene seeds and scored on the other half (2-fold, 10 episodes per task per fold).

| suite, RTT | always Pi | always server | per-task routed |
|---|---|---|---|
| Spatial 100 ms | 63.5 | 70.0 | 66.5 |
| Spatial 200 ms | 63.5 | 69.0 | 71.5 |
| Object 100 ms | 85.0 | 82.0 | 85.0 |
| Object 200 ms | 85.0 | 79.0 | 82.5 |
| Goal 100 ms | 65.0 | 65.0 | 60.0 |
| Goal 200 ms | 65.0 | 64.4 | 65.0 |

- Per-task routing is not reliably better than one choice per suite at this sample size: it loses in 3 of 6 cells, so per-task estimates from 10 episodes are mostly noise.
- **Supported selection rule:** choose per suite (task family) at the measured round trip; default to the Pi unless the server's advantage has CI > 0 at that round trip; always keep the Pi policy as the fallback.
- Per-decision switching is already ruled out (g207-g209).
[2026-11-26 11:51 UTC] **P-D verdict (g217, DART-style noise-injected DAgger, Spatial 10 cm/s, 200 episodes per arm, no exclusion):**
- **(a)** dag2dart 64.0 vs. dagger3 (clean extra round, equal data) 61.0: **+3.0 [−0.5, +7.0] → NOT SUPPORTED** (CI just reaches below 0).
- **(b)** vs. dagger2 63.5: +0.5 [−5.0, +6.0] → NOT SUPPORTED. On valid episodes (per-arm exclusion) 82.5 vs. 82.5.
- Reported: vs. TurboVLA d0 −1.0; vs. π0.5 −9.5 [−15.0, −4.0].
- **NO-GO as a plateau-lifter.** The noisy round is at least as good as a clean extra round (point +3.0) but does not move the plateau.
- Cleanup: π0.5 10380-83 stopped by the chain after collection (verified). The DART round's records are kept as data.

| Direction | Decision | Criterion |
|---|---|---|
| DART-style noise-injected DAgger (P-D) | **NO-GO** | +3.0 [−0.5, +7.0] vs. equal-data clean round; +0.5 vs. dagger2 |

**Before giving up on the Spatial gap: a mechanism probe that re-examines the failure classification (P-G0, grounding vs. tracking).**
- The g147 phase split called the largest failure class `no_close` ("never closed within 6 cm of the *target* bowl") and read it as tracking.
- But Spatial is the only suite with an identical distractor (two black bowls; the instruction says which one by its relation to other objects). A close on the *wrong* bowl is also `no_close` under that definition.
- The student matches π0.5 on Goal and Object, which have no identical distractor. So a grounding error ("which bowl") would explain why the gap is Spatial-only, and also why every action-level lever (DART, selection, more rounds) fails.
- **Harness (`--trace`):** now also records every object's highest rise and all hand-object xy distances at the first close command. g69 replay 282 / 280 verified.
- **g218:** dagger2 and π0.5 (zero latency, E5), traced, on the g141 / g127 cells (80 jobs; π0.5 servers 10390-93).
- **Classification (fixed before data):** a failed episode is **wrong-bowl** if, at the first close, the nearest object in xy is a black bowl other than the target, or a non-target black bowl rose ≥ 3 cm during the episode.
- **Rule (fixed before data):** "grounding explains the Spatial gap" if student wrong-bowl rate − π0.5 wrong-bowl rate ≥ half of (π0.5 − student) success, i.e. ≥ 5 points of the 10-point gap (no exclusion, point estimates; bootstrap CI reported).
  - If met, the next method targets grounding: an auxiliary loss predicting the target bowl's position, with the simulator's privileged label at training only and no cost at deployment.
  - If not, the gap is tracking / precision and is reported as an open limit of action-only distillation.
[2026-11-26 11:57 UTC] **User: "focus on the results on pi."** From now on, experiments that run on or measure the board come first; simulation runs are only screens.
- **Board measurement, done now: real Pi → GS11 round trip for one π0.5 decision.**
  - The Pi sends the deployment payload (two 256 × 256 RGB frames + state + task, 384.5 KB) over the SSH reverse tunnel to a π0.5 server on GS11. 200 requests.
  - **Wall RTT median 97.1 ms, p90 188.0, p99 235.1.** Server compute median 90.3 ms (p90 172.7; the GPU was shared with running batches). Network + serialisation median 5.2 ms (p90 20.2).
  - **So the g211 operating points (100 / 200 ms) are the measured median and p90 of this lab's real link.** At the measured median the server ties our head on Object and Goal and leads on Spatial. Its p90 tail (~190 ms) is where our head wins on Object.
  - Cleanup: server 10395 stopped, /tmp/pi_rtt.py removed from the Pi and GS11. The Pi's numpy 1.24 cannot unpickle numpy-2 replies; the client maps the module name, a deployment note.
- **Q-Pi1b (g219): resolve the Spatial board result** (Q-Pi1: dagger2 E8 − demo = +6.0 [−4.0, +16.0], n = 100, unresolved).
  - Same heads, same protocol (release belt 10 cm/s, E8, nfe 4, `--dauto 1`, serial on the board), on the *other* half of the cells: scene seeds 7000 / 8000, init0 10 / 15, 100 more episodes per arm.
  - **Rules (fixed before these data):**
    - **(a)** the pooled Q-Pi1 + Q-Pi1b result (40 clusters, 200 episodes per arm), Pi dagger2 − Pi demo, CI > 0 → "the Spatial DAgger gain survives the board";
    - **(b)** the new half alone is reported;
    - board vs. simulation per head on the same cells is reported.
  - The chain starts / swaps / stops the Pi servers and the tunnel itself.
[2026-11-26 13:01 UTC] **LIBERO-10 verdict (a) (g216 vs. g214, 200 episodes per arm, no exclusion):**
- dagger2_l10 68.5 vs. l10demo 54.5 at 10 cm/s: **+14.0 [+5.0, +23.0] → SUPPORTED.** DAgger replicates on the long-horizon suite, the 4th suite.
- Still: 94.0 vs. 85.5, +8.5 [+1.5, +16.0].
- vs. π0.5 at 10 cm/s: −7.0 [−14.5, +0.5] (n.s.; the student closes ~2/3 of the +21 gap).
- Simulation screen only. Per the Pi-first rule it must be confirmed on the board (Q-Pi4, pre-registered below).
- π0.5 servers 10370-77 stopped by the chain (verified 0).
- **Step (5), g220: LIBERO-10 baselines at 10 cm/s** (160 jobs, the g206 protocol): TurboVLA CPU (d24) / NPU estimate (d7) / zero latency (d0), all E12, SmolVLA d0.
  - Rule (b) as pre-registered at 07:24: best Pi-deployable on LIBERO-10 if dagger2_l10 − each of TurboVLA CPU / NPU and SmolVLA has CI > 0; TurboVLA d0 reported.
  - TurboVLA servers 10000-07, 4 h timers, stopped by the chain.
- **Q-Pi4 (pre-registered now, runs on the board after Q-Pi1b):** LIBERO-10 demo vs. dagger2 heads on the real Pi 5 + Hailo-8L, the Q-Pi3 protocol, 100 episodes per arm (all 10 tasks × scene seeds 5000 / 6000 × 5 episodes; 520-step episodes make 3 seeds ~10 h of board time).
  - Rule: Pi dagger2 − Pi demo, point ≥ +7 (half the simulated +14.0) and CI > 0.
[2026-11-26 13:15 UTC] **P-G0 verdict (g218, traced, Spatial 10 cm/s, 200 episodes per arm, classification fixed before data; `rt_gate/analysis/grounding.py`):**

| | success | wrong-bowl failures | other failures |
|---|---|---|---|
| dagger2 (student) | 63.5 | 9.5 | 27.0 |
| π0.5 (teacher) | 71.5 | 10.0 | 18.5 |

- Wrong-bowl excess (student − teacher) **−0.5** vs. the required ≥ 4.0 (half the 8.0 gap); bootstrap CI of (excess − gap/2) [−9.2, +0.3]. **NOT MET → grounding does not explain the Spatial gap.** The student picks the wrong bowl no more often than π0.5 (~10% each).
- The whole gap sits in the non-grounding failures (27.0 vs. 18.5): reaching / closing on the right, moving bowl. That confirms the earlier tracking reading.
- The student arm reproduces g141 exactly (63.5, trace determinism).
- Cleanup: π0.5 servers 10390-93 stopped by the chain (verified 0).

| Direction | Decision | Criterion |
|---|---|---|
| grounding auxiliary loss (P-G) | **NO-GO (not run)** | wrong-bowl rates equal (9.5 vs. 10.0) |
| Spatial gap overall | **reported as an open limit** | decision-time (hybrid, best-of-K), training-signal (DART, more rounds, 2nd teacher, filtering, balancing) and interface (resolution, features) levers all fail. The 8-point gap is in moving-bowl tracking / closing precision |
[2026-11-26 15:45 UTC] **Q-Pi1b verdict (real Pi 5 + Hailo-8L, Spatial, release belt 10 cm/s, E8, no exclusion):**
- **(a) pooled Q-Pi1 + Q-Pi1b (40 clusters, 200 episodes per arm): Pi dagger2 61.5 vs. Pi demo 52.0, +9.5 [+3.5, +16.0] → SUPPORTED.** The Spatial DAgger gain survives the board.
- **(b)** new half alone (seeds 7000 / 8000): 65.0 vs. 52.0, +13.0 [+5.0, +21.0].
- Board vs. simulation, same 40 cells: dagger2 61.5 vs. 63.5 (−2.0 [−6.5, +2.0]); demo 52.0 vs. 54.0 (−2.0 [−7.5, +4.0]).
- **The DAgger gain now survives the real board on all three short-horizon suites:** Spatial +9.5, Object +20.0, Goal +20.8. The board stays within ~2-5 points of simulation for every head.
- Pi servers and tunnel stopped by the chain; Q-Pi4 (LIBERO-10 on the board) started right after (servers ready).
[2026-11-26 17:27 UTC] **LIBERO-10 verdict (b) (g220, complete after the g220r rerun of 9 jobs lost to the server timer; 10 cm/s, 200 episodes per arm, no exclusion):**
- dagger2_l10 68.5 vs.:
  - TurboVLA CPU 52.0, **+16.5 [+7.0, +26.0]**;
  - TurboVLA NPU estimate 64.5, +4.0 [−4.5, +12.5];
  - SmolVLA 26.0, **+42.5 [+31.5, +53.5]**;
  - reported: TurboVLA d0 62.0, +6.5 [−2.0, +14.5].
- **(b) "best Pi-deployable on LIBERO-10": NOT SUPPORTED** (the TurboVLA NPU estimate is a tie). The same pattern as Goal: ahead of every baseline, but resolved only against TurboVLA CPU and SmolVLA.
- Cleanup: all TurboVLA servers stopped (verified 0); g220r rerun log kept.
- **Board status across the four suites:**
  - DAgger survives the board: Spatial / Object / Goal ✓;
  - LIBERO-10 on the board running (Q-Pi4);
  - best Pi-deployable: Object ✓; Goal, LIBERO-10 ahead but unresolved; Spatial tie.
[2026-11-26 17:40 UTC] **P-A: one on-board head for all four suites (deployment consolidation; Pi-first).**
- **Why:** the Pi currently needs a separate 48 MB head per suite and a server-side choice of file. A single 21M head for all 40 tasks is what a deployed board would run. g170 showed non-inferiority for 2 suites (Spatial + Object); this extends it to all four.
- **Data:** `train_t2.py --suite all` (new: Spatial demos in decode order + Object + Goal + LIBERO-10 demo rows; DAgger r1-r2 of all four suites, 632,184 frames; same recipe, 60k iterations) → `t2_all_dagger2.pt`.
- **Eval g222:** the single head on each suite's 10 cm/s cells (g141 / g162 / g205 / g216), 160 jobs.
- **Rule (fixed before data, the g170 criterion):** "one head serves all four suites" if, for every suite, all − per-suite dagger2 has a point estimate ≥ −3 (non-inferiority margin) with no exclusion; CIs reported. Per-suite refs: Spatial 63.5, Object 85.0, Goal 65.0, LIBERO-10 68.5.
- **If met: Q-Pi5 on the board.** The single file on the real Pi, Object + LIBERO-10 cells, 100 episodes each, compared with the per-suite board results; the same non-inferiority margin applies.
[2026-11-26 18:38 UTC] **P-A verdict (g222, one head for all four suites, 10 cm/s, no exclusion):**
- Spatial 59.5 vs. 63.5: **−4.0 [−11.0, +3.0]**; Object −0.5 [−6.0, +5.0]; Goal −0.6 [−6.2, +5.6]; LIBERO-10 −3.0 [−9.0, +3.0].
- **Rule (every suite ≥ −3): NOT MET** (Spatial −4.0). Q-Pi5 not run.
- **Beyond success rate:** median steps-to-success and lift times are identical per suite (Spatial 109 / 49, Object 145 / 62-63, Goal 92 / 48-49, LIBERO-10 256 vs. 249 / 96 vs. 95). The single head is not slower or more hesitant; per-task deltas are ±5-25 points on 20 episodes each, scattered both ways.
- **Self-criticism:** P-A was a consolidation step (incremental). The user's re-set goal (18:2x) rules such steps out of the method slot; it is recorded as a deployment check only.
[2026-11-26 18:45 UTC] **User re-set the /goal** (24 h, to ~2026-11-27 17:45 UTC): no heuristic / easy / incremental proposals; checks every 30 min (cron 2f02ed53); clean up after jobs; analyse results with every clue, not success rate alone.

**P-V2: token-level vs. logit-level distillation for the edge student. Our DAgger (sampled teacher actions) vs. on-policy velocity-field distillation (FastOPD-style), at equal teacher states.**
- **Why this, from recent research:** the closest recent methods to our core method distil π0.5 through its velocity field on student-visited states, not through sampled actions:
  - FastOPD (2610.02832): π0.5 → compact flow-map student, 84% retained;
  - multi-teacher OPD (2610.21522) and VLA-MOPD (2611.12286);
  - Any-OPD (2608.03316): heterogeneous students via representation bridging.
  - Sampled actions are the analogue of distilling sampled *tokens*; the velocity field is the analogue of distilling *logits*.
  - None of them tests a 21M edge student, moving objects or a board. This is the proper recent baseline for our method, not a variant of it.
- **Teacher endpoint** (`baselines/pi05_vel.py`, served by serve_pi05.py, `vel` / `norm` requests):
  - One prefix pass and a 10-step own sample, then the KV cache repeated for K query points and one denoise step.
  - Returns pi0.5's velocity at the query points (first 16 × 7 of its 50 × 32 chunk; the tail is filled with its own path) plus the usual label chunk.
- **Verified:**
  - duplicate queries identical;
  - v(t = 1) matches a batch-1 recomputation to 0.024 on scale 1.05 (bf16);
  - the label equals its sample de-normalised exactly.
  - **Normalisation found by test:** the checkpoint's post-processor uses **MEAN_STD** for actions, not the QUANTILES in its config.
- **Query points** (`--vrec 1`): x_t = t n + (1 − t) a_student at t = 1, .75, .5, .25. Here a_student is the driving head's clean chunk mapped to pi0.5's space and n ~ N(0, I) in that space.
  - The first design (mapping the head's own noisy path) put points ~9× outside pi0.5's noise scale on the rotation dims (range ±17), so it was rejected before any data.
  - g69 replay 282 / 280 verified.
- **Clue already visible in the 1-episode test:** pi0.5's denoised estimate x − t v correlates 0.99 with its own sample at t ≥ 0.5 (RMSE 0.10-0.14 std).
  - So its action distribution at these states is sharp, near-unimodal; the velocity field mainly adds the *correction direction* from the student's action toward the teacher's (RMSE 0.27 at t = 0.25).
  - **Prediction stated now:** if the student's errors are systematic biases (as the tracking analysis suggests), the correction field is informative beyond a sample. If they are variance, it is not.
- **g223c (collection):** the r1 protocol exactly (demo head driving, seeds 11000-14000, vset 0 / 5 / 10, 400 episodes). Each step gets both the action label and 4 velocity queries. 8 π0.5 servers 10410-17.
- **Arms** (trained from scratch, same recipe, demos + this round, *both in pi0.5's normalised action space* so the targets are comparable):
  - **A (token):** action-label DAgger;
  - **B (logit):** velocity regression only on the round (student v(x, s = 1 − t) ≈ −v_teacher);
  - **C:** A + B.
  - Eval at Spatial 10 cm/s, the g141 cells.
- **Rules (fixed before data):**
  - **(a)** B − A CI > 0 → velocity-level distillation beats action-level at equal teacher states;
  - **(b)** C − A CI > 0 → it adds to it.
  - **Beyond success:**
    - held-out action error vs. π0.5 (P-H0 states, per dimension);
    - close geometry and failure phases (`close_geometry.py`, `fail_phase.py`);
    - flow-sample spread.
[2026-11-26 20:19 UTC] **Q-Pi4 verdict (LIBERO-10 heads on the real Pi 5 + Hailo-8L, 20 clusters × 5 episodes, 10 cm/s, E8, no exclusion):**
- **Pi dagger2 69.0 vs. Pi demo 52.0: +17.0 [+3.0, +30.0]. Rule (point ≥ +7, CI > 0): PASS.** The DAgger gain survives the board on the long-horizon suite.
- **The board result now holds on all four suites:** Spatial +9.5, Object +20.0, Goal +20.8, LIBERO-10 +17.0.
- **Board vs. simulation, same cells:** dagger2 69.0 vs. 61.0 (+8.0 [−5.0, +21.0]); demo 52.0 vs. 51.0.
- **Beyond success rate:**
  - **Decision delays on the board:** mean 1.18 (demo) / 1.21 (dagger2) simulated steps of 50 ms; 18-21% of decisions take 2 steps (the 520-step episodes do not change the board timing).
  - **Speed:** median steps-to-success 258 vs. 256, so DAgger does not make the policy faster; first lift is later for dagger2 (103.5 vs. 89).
  - **Per task, the gain is concentrated on the two-object tasks:** task 4 (two mugs on two plates) 2 → 8 / 10, task 7 (soup + cream cheese in basket) 2 → 8, task 1 10 / 10, task 8 (both moka pots) 3 → 6.
  - Task 3 (bowl into drawer + close) drops 10 → 7. Task 5 (book) is 0 for both (the thin-object close-above failure).
- Pi servers and tunnel stopped by the chain (verified: "pi servers stopped", no local tunnel). Files left on the Pi: t2_l10_{demo,dagger2}_pi_full.pt (2 × 48 MB) + logs.
[2026-11-26 21:11 UTC] **P-V2 rule (a) (g223, complete arms, Spatial 10 cm/s, 200 episodes per arm, no exclusion, traced):**
- velocity-only 59.0 vs. token-only 58.5: **+0.5 [−5.0, +6.0] → NOT SUPPORTED.** Valid episodes: 78.6 vs. 77.5.
- **Beyond success rate (same states, same recipe, same action space):**
  - **Held-out divergence from π0.5** (13,669 r3 states, env units): 0.0785 vs. 0.0782, equal on every dimension. Sample spread 0.016 vs. 0.016.
  - **Failure phases** (% of all episodes): no_close 25.5 vs. 22.5, drop 11.5 vs. 15.0, no_lift 3.5 vs. 3.0. A shift from drops to misses, not a reduction.
  - **Wrong-bowl:** 3.5 vs. 4.0%.
  - **Close geometry, valid episodes:** in both arms failures close with ~1.0-1.3 cm more sideways offset (perp) than successes (0.3-0.5 cm). Height at close and lead along the belt are identical across arms.
  - So the velocity field changes nothing about *where* the head closes. The prediction stated before data ("helps only if the student's errors are systematic biases the correction field can fix") is answered: the residual lateral offset is not corrected by velocity-level supervision either.
- Rule (b) (both − token) waits for the 'both' arm (28/40).
[2026-11-26 21:17 UTC] **P-V2 rule (b):** token+velocity 62.5 vs. token 58.5: **+4.0 [−2.5, +11.0] → NOT SUPPORTED.**
- Beyond success: drops fall 15.0 → 9.5% of episodes, no_close stays 25.5%. Failures close with the largest sideways offset seen so far (perp median +1.97 cm [+1.11, +2.89]) and higher (4.95 cm vs. 3.97 in successes).
- **P-V2 closed:**

| Direction | Decision | Criterion |
|---|---|---|
| velocity-level (logit-level) OPD vs. action-level DAgger | **NO-GO** | (a) +0.5 [−5.0, +6.0]; (b) +4.0 [−2.5, +11.0]; equal held-out teacher divergence |

  - **Write-up value:** the cheaper action-level DAgger loses nothing against the FastOPD / MOPD-style velocity distillation at the 21M edge scale and equal teacher states.
- **Board-side re-measurement (idle GPU): real Pi → GS11 π0.5 round trip median 71.1 ms, p90 84.4, p99 276.2.** Server compute 60.3 ms (p90 62.0); network + serialisation median 10.5 ms with a heavy tail (p99 211 ms).
  - The earlier 97 / 188 ms was inflated by a shared GPU. The real operating point is ~70-85 ms, between the 0 and 100 ms points of g211 / g130.
  - Conclusions unchanged: π0.5 leads on Spatial; ties on Object and Goal at ≥ 100 ms; Object +5.0 n.s. at 0 ms.
  - The p99 tail is the network (SSH tunnel), which a deployment fallback to the on-board policy covers.
  - Cleanup: server 10395 stopped, /tmp/pi_rtt.py removed (Pi and GS11).
- **New clue to follow (non-incremental mechanism probe, P-L0):** in every arm analysed (dagger2, token, velocity, both), failed valid grasps close with a **positive sideways offset** (x, perpendicular to the belt; failure medians +0.97 to +1.97 cm, quartiles all > 0) vs. +0.17 to +0.54 in successes. π0.5's failures do not (+0.02, n = 6); they fail by timing along the belt.
  - x is roughly the depth axis of the agentview camera, so a depth-estimation bias of the 7 × 7 keypoint interface is the candidate mechanism.
  - **g224 test:** dagger2 traced on the still cells (v = 0, the g141 tri cells).
  - **Rule (fixed before data):** "the lateral bias is perception (motion-independent)" if still-bowl failures also show a positive x offset with lower quartile > 0, and |x offset| correlates with the bowl's x position (Spearman p < 0.05 over all closes). Otherwise it is motion-coupled.
- [2026-11-26 21:24 UTC] **Correction before g224 data** (`rt_gate/analysis/lateral_bias.py`, all valid traced episodes, not only those moving at the close):
  - π0.5's failures *also* close with a positive x offset: median +5.47 cm [+1.40, +11.43] (n = 13) vs. +0.26 in its successes.
  - dagger2 failures: +1.83 [+0.32, +4.27] (n = 25); token arm +1.45 (n = 32).
  - The earlier "π0.5's failures do not" used the 6 failures moving at the close. With all 13 it does not hold.
  - **So the +x miss is a shared failure geometry of the task (student and teacher), not a student-specific perception bias.** The student has more of these failures, not a different kind.
  - x offset does not correlate with bowl x in any arm (Spearman |ρ| ≤ 0.14, p ≥ 0.10).
  - g224 (still bowls) still runs under its pre-registered rule; this correction lowers its prior.
[2026-11-26 21:27 UTC] **Q-Pi6: sustained deployment on the board (thermal / latency stability).** No VLA-on-Pi work we found reports this, and our board runs so far were short batches with idle gaps.
- **Setup:** the deployed stack (npu_server x4dn3 + pi_policy_server with t2_ours_dagger2_pi_full.pt), driven from GS11 through the tunnel with deployment-sized requests (4 frames + state, nfe 4).
  - **Phase A, 15 min:** realistic duty, one decision per 400 ms (the E8 replanning interval).
  - **Phase B, 15 min:** continuous back-to-back decisions (worst case).
  - A Pi-side logger (read-only `vcgencmd` / sysfs) records SoC temperature, ARM clock, throttle flags and fan state every 5 s.
- **Rules (fixed before data):**
  - "Sustained deployment is stable" if, in each phase, the median decision time of the last 5 min is within +10% of the first 5 min and no throttle bit is set.
  - Reported: temperature trajectory, clock, fan, p99 decision time, and the split encoder vs. head.
- The Pi has an active cooler (`pwmfan` hwmon), so stability is the prior. A failure would matter for deployment claims.
[2026-11-26 21:29 UTC] **P-L0 verdict (g224, dagger2 traced on still bowls, 200 episodes):**
- Still success 99.0%; only 2 failures (x offset −1.16 cm, not positive). Successes' x offset −0.16 [−1.46, +0.99].
- Still bowls show a weak dependence of the offset on bowl x (Spearman ρ −0.30, p 2e-5) that the moving cells did not.
- **Rule: NOT MET** (still failures are not positive-x) → **the +x miss is motion-coupled, not a static perception bias.**
- **Combined with the 21:24 correction:**
  - The residual 10 cm/s failures (student and π0.5 alike) are sideways misses that appear only when the bowl moves along the belt (y), even though the miss is in x. That points to the arm's own approach dynamics while it tracks y-motion (cross-axis coupling of the delta-EEF controller), not to perception or the training signal.
  - The student has about twice as many of these misses as π0.5 (valid episodes: 17.5 vs. 9.2% failures).
  - A mechanism test of the controller coupling (hand x-drift during y-tracking in the last 10 steps before the close) can be run on the existing traces without new episodes.
- [2026-11-26 21:31 UTC] **Controller / strategy clue from existing traces** (moving valid episodes, last 10 steps before the first close):
  - **Neither policy tracks the bowl:** hand |vy| 2.2-2.9 cm/s vs. bowl |vy| ~10 cm/s.
  - **Both approach mostly in x** (hand |vx| 5-7 cm/s): an *intercept* strategy (wait for the bowl to arrive while closing the x gap), not pursuit.
  - **Hand x relative to the bowl over those 10 steps:** student successes −2.51 cm, student failures **−1.74**; π0.5 successes −2.91, failures −3.05.
  - So the student's failures close **before completing the x approach** (≈ 0.8 cm short of its own successes, ≈ 1.2 cm short of π0.5). That matches their +x offset at the close.
  - **Mechanism candidate:** the student's close is cued by the bowl *arriving along y* while its x approach lags. π0.5 couples the close to the x approach.
  - Testable next: the lag between "x gap < 1 cm" and the close command, per arm.
[2026-11-26 21:37 UTC] **P-L1 (rule fixed before computing; existing g218 traces, moving valid episodes):** "the student closes before finishing its x approach more often than π0.5" if the fraction of first closes issued while |hand x − bowl x| > 1 cm is higher for dagger2 than for π0.5, with a cluster-bootstrap CI of the difference > 0. Also reported: per arm and outcome, and the lag from the first step with |x gap| < 1 cm to the close.
- [2026-11-26 21:41 UTC] **P-L1 verdict:** closes with x gap > 1 cm: student 61.5% vs. π0.5 64.5%, diff **−3.0 [−13.3, +6.4] → NOT SUPPORTED.**
  - By outcome: student successes 56.8% / failures 84.0%; π0.5 successes 60.9% / failures 100%.
  - Lag from x gap < 1 cm to the close: 17-22 steps in every group.
  - **Reading:** both policies fail the same way (closing before the x approach finishes); the student just enters that situation more often. The 21:31 "close cued by y-arrival" mechanism is not student-specific. The Spatial gap now has a full behavioural description (same failure kind, ~2× the rate) and no student-specific mechanism found by four probes (grounding, lateral bias, still bowls, x-gap timing).
[2026-11-26 21:50 UTC] **Q-Pi6 verdict (sustained deployment on the real Pi 5 + Hailo-8L; data and scripts in `rt_gate/analysis/qpi6/`):**

| phase | decisions | rate | board decision (encode now + head), median first 5 min → last 5 min | p99 | encoder / head |
|---|---|---|---|---|---|
| A: 400 ms cadence, 15 min | 2,248 | 2.50 / s | 41.9 → 41.7 ms (−0.4%) | 56.0 | 15.7 / 26.1 ms |
| B: back-to-back, 15 min | 10,291 | 11.43 / s | 51.5 → 50.5 ms (−1.9%) | 58.7 | 15.7 / 35.2 ms |

- **Thermal:** SoC 45.0 → median 53.2 → max 63.7 °C (first 2 min 50.1, last 2 min 61.6). The fan started (0 → 4,961 rpm). The ARM clock varied 1.5-2.4 GHz (DVFS). Throttle flags **0x0 throughout**.
- **Rule (last-5-min median within +10% of first-5-min, no throttle bit): MET in both phases → sustained deployment is stable.**
- **Beyond the headline:**
  - Under continuous load the head (NumPy on the CPU) slows from 26 to 35 ms while the Hailo encoder stays at 15.7 ms. The CPU, not the NPU, is the load-sensitive part, a deployment note for a heavier head.
  - The GS11-side wall time (72-79 ms median, p99 ~290) is the tunnel and 4-frame transfer of this test harness, not the robot loop.
- Cleanup verified: Pi servers, logger and tunnel stopped, /tmp log removed on the Pi (SoC back at 50.5 °C); scratch files moved to the archive folder.
[2026-11-26 21:52 UTC] **P-S: the capacity-latency frontier of the on-board distilled student (how small can a VLA-distilled policy on the Pi be?).**
- **Why (deployment research, not a tweak):** the project's original question was model size vs. reaction time.
  - Q-Pi6 shows the CPU head, not the NPU encoder, is the load-sensitive part (26 → 35 ms under load).
  - g169 showed a 6×-FLOP head adds nothing at 10 cm/s, so the 12M head may be past the knee.
  - No VLA-distillation work we found reports a student-size frontier at the edge scale (FastOPD: one 451M student; TinyVLA / SmolVLA: fixed sizes).
- **Arms:** dagger2-recipe heads (Spatial demos + DAgger r1-r2, same recipe, same encoder) at width w ∈ {256, 512} with 4 blocks, plus the existing w 1024 (63.5, g141). Eval at Spatial 10 cm/s, the g141 cells.
- **Board cost of each width:** measured with the deployed NumPy head at nfe 4 (Pi bench, as in the 4-sample bench).
- **Rule (fixed before data):** the frontier knee is the smallest w whose success is ≥ dagger2 − 3 (non-inferiority, the g170 margin).
- **Beyond success:** held-out teacher divergence and sample spread (`heldout_err.py`), failure phases, close geometry.
- [2026-11-26 21:55 UTC] **P-S board cost (Pi 5, deployed NumPy head, 1 sample, nfe 4, 1 thread, 60 runs):** w 256: 3.29 ms; w 512: 5.44 ms; **w 1024 (deployed): 13.45 ms**; w 2048 × 6 blocks (g169): 67.0 ms. Head matmul params 0.60 / 2.24 / 8.68 / 50.9 M.
  - With the 15.7 ms Hailo encoder, a w 512 head would cut the board decision from ~42 to ~34 ms at the realistic cadence (from the Q-Pi6 split). Training for w 256 / 512 and the g225 eval are chained.
  - Pi /tmp bench script removed.
- [2026-11-26 21:58 UTC] **Recent research for P-S (edge-size VLAs):**
  - NanoVLA (2510.25122): nano-scale VLA family for Jetson Orin Nano, decoupled vision-language fusion with cached instruction features.
  - Shallow-π (2601.20262): depth-distilled π0, 18 → 6 layers, ~10 Hz on Jetson Orin.
  - LiteVLA-Edge (2603.03380): 4-bit GGUF, 150 ms on Jetson AGX Orin.
  - VLA-AD (2605.16241): VLM-supervised distillation into lightweight students; notes 7B models take > 1 s per step on edge devices.
  - **All target Jetson-class GPUs; none reports a student-size frontier on a CPU + small-NPU board.** Our P-S frontier (0.6-9 M-parameter heads, 3-13 ms on the Pi CPU) is two orders of magnitude below these, which is its point.
[2026-11-26 22:29 UTC] **P-S verdict (g225, Spatial 10 cm/s, 200 episodes per arm, no exclusion, traced):**
- **w 512: 61.5 vs. w 1024 63.5, −2.0 [−6.5, +2.5]** (≥ −3); **w 256: 59.5, −4.0 [−10.0, +1.5]** (< −3).
- **By the rule the frontier knee is w = 512:** 2.24 M head-matmul parameters (vs. 8.68 M), 5.4 ms on the Pi CPU (vs. 13.5 ms).
- **Beyond success rate:**
  - **Held-out teacher divergence** w 256 / 512 / 1024: 0.0777 / 0.0718 / 0.0681. **Sample spread** 0.046 / 0.039 / 0.030: shrinking adds action noise roughly 2× faster than bias.
  - **Failure phases** (% of all episodes):
    - w 512: no_close 25.5, drop 9.0 (= w 1024: 25.0 / 9.0);
    - w 256: drops rise to 14.0. The extra noise shows up as unstable grasps.
  - **Close geometry** (+x miss in failures: +1.5 to +2.0 cm) and x-gap closes (64.3% vs. 61.5%, +2.8 n.s.) match w 1024.
- **Q-Pi7 (pre-registered now; board confirmation of the knee):** the w 512 head on the real Pi 5 + Hailo-8L, Spatial 10 cm/s, the same 40 cells as the pooled Q-Pi1 + Q-Pi1b dagger2 (61.5%, 200 episodes).
  - **Server:** `pi_policy_server_w.py`, a copy that reads width / depth from the checkpoint and splits FiLM by width. Its NumPy head matches the torch policy to 8e-7 (w 512) and 3e-7 (w 1024) on the same weights and noise. Copied to the Pi as new files; the original server is untouched.
  - **Rules:** (a) non-inferiority on the board: Pi w 512 − Pi w 1024 ≥ −3 points; (b) the board decision time (encode + head) is reported, prediction ~34 ms vs. ~42 ms.
[2026-11-26 23:15 UTC] **P-Q: can the action head move onto the Hailo-8L (int8 only)? Fake-int8 screen before any compile.**
- **Why (deployment):** Q-Pi6 / Q-Pi7 show the CPU head is the load-sensitive part (26 → 35 ms under load for w 1024; 16.7 ms for w 512), while the NPU encoder is fixed at 15.7 ms.
  - A head on the NPU would free the CPU and make the decision time load-independent.
  - The open question is whether int8 quantization of a *flow* head (4 Euler steps through a quantized velocity field) degrades closed-loop control on moving objects. VLA quantization work (e.g. QuantVLA / BitVLA-style) targets large VLAs on GPUs, not an int8 flow head in a moving-object closed loop.
- **Fake quantization (`rt_gate/fq_head.py`, `--fq_head`):** every Linear gets per-output-channel symmetric int8 weights and per-tensor symmetric int8 inputs, with scales calibrated as max |input| over 2,048 held-out r3 states (`baselines/fq_calib.py`); LayerNorm / GELU stay float. g69 replay 282 / 280 and a smoke test verified.
- **Offline clue (13,669 held-out states):**
  - w 1024: teacher divergence 0.0681 → 0.0723 with int8, sample spread 0.030 → 0.042;
  - w 512: 0.0718 → 0.0751, spread 0.039 → 0.045.
  - Int8 adds noise of about the size of halving the width.
- **g227:** fake-int8 w 1024 and w 512 heads, Spatial 10 cm/s, the g141 cells, traced, 80 jobs.
- **Rules (fixed before data):** "the head survives int8" if fq − float of the same width ≥ −3 points (non-inferiority; float refs w 1024 63.5, w 512 61.5). If met, compiling the head with the Dataflow Compiler is the next step; if not, the head stays on the CPU.
[2026-11-26 23:45 UTC] **P-Q verdict (g227, fake-int8 heads, Spatial 10 cm/s, 200 episodes per arm, no exclusion, traced):**
- **w 1024:** int8 60.5 vs. float 63.5, **−3.0 [−8.0, +2.0]** (at the margin, ≥ −3).
- **w 512:** int8 62.5 vs. float 61.5, **+1.0 [−4.5, +6.0]**.
- **Rule (≥ −3): MET for both widths → the head survives int8.**
- **Beyond success:**
  - drops 11.0 / 11.5% vs. 9.0% float (the added action noise shows up as slightly less stable grasps);
  - no_close 25.0 / 24.0% (unchanged);
  - failure close geometry unchanged (+x miss +1.9 / +2.1 cm).
  - w 512 int8 is the better deployment candidate: no measurable loss, and the smaller graph.
- **Next pre-registered step: compile the w 512 head for the Hailo-8L (P-Q2).**
  - The 4 Euler steps are unrolled into one graph. Inputs: the CPU-side fixed projection h0 (w), the noise a (16 × 7) and the task FiLM vectors (4 blocks × 2w); output: the chunk.
  - Feasibility gates, in order:
    - ONNX export matches torch;
    - the DFC parses it (LayerNorm / GELU / elementwise mul);
    - the int8 HAR matches float in emulation;
    - HEF on the board: time and output vs. the NumPy head.
  - Board success test only if all gates pass.
- [2026-11-26 23:58 UTC] **P-Q2 gates so far (`rt_gate/export_head_npu.py`, `/SSD/dl_imp_vla/dfc5/compile_head.py`):**
  - **(1) ONNX:** unrolled 4-step w 512 head vs. the training-side policy, max abs diff 2.2e-5 (scale 0.35).
  - **(2) DFC parse:** OK (3 vector inputs as N × 1 × 1 × C).
  - **(3) int8 HAR in the quantized emulator** (opt level 1, 500 calibration states): error / variance 0.0065, max abs 0.68 (normalised units).
  - **HEF compiled:** 23.6 MB.
  - **Prediction from the Hailo bytes law (0.60 ms / MB): ~14 ms per head inference**, i.e. *not* faster than the CPU head's 5.4 ms matmul (16.7 ms with pre-processing). Stated before the board timing.
  - **(4) board time and output** run on the Pi after Q-Pi7 (the Hailo is in use by Q-Pi7's encoder server).
[2026-11-27 02:08 UTC] **Q-Pi7 verdict (w 512 head on the real Pi 5 + Hailo-8L, Spatial 10 cm/s, the same 40 cells / 200 episodes as the pooled w 1024 board arms):**
- **Pi w 512 61.5 vs. Pi w 1024 61.5: +0.0 [−5.5, +5.5] → non-inferiority (≥ −3) MET.** Board = simulation for w 512 (61.5 vs. 61.5).
- **Beyond success (board logs):**
  - Median board decision 32.4 ms (encode 15.7 + head 16.6) vs. 47.0 ms (15.8 + 31.3) for w 1024; p99 42.6 vs. 61.1 ms.
  - **Every w 512 decision lands within one 50 ms simulated step** (dd mean 1.00, 0% two-step), vs. dd 1.26 and 25.7% two-step for w 1024.
  - Steps-to-success 108 vs. 109 and first lift 48 vs. 49: the same behaviour, a third faster per decision.
- **Deployment recommendation from the board:** the w 512 head (2.2 M head matmul parameters). Equal success, 31% lower median decision time, no two-step decisions.

**P-Q2 gate 4 (compiled w 512 head HEF on the Hailo-8L, 200 test states):**
- **Board time 13.86 ms** (p90 13.87). The Hailo bytes law predicted ~14 ms from the 23.6 MB HEF before the measurement, so the law holds for an MLP / flow-head graph too.
- Output vs. float: error / variance 0.0080, max abs 1.74, first-action mean |error| 0.026-0.037 per dim (normalised).
- **Verdict: NO-GO for the NPU head.**
  - The CPU w 512 head costs 16.6 ms *including* ~11 ms of CPU-side pre-processing (keypoints, state, FiLM) that an NPU head would still need. So NPU would be ~11 + 13.9 ≈ 25 ms vs. 16.6 ms on the CPU.
  - It also needs a second network on the Hailo (context switches with the encoder).
  - Int8 robustness was real (P-Q), but the byte-bound NPU latency of a dense head exceeds the CPU's matmul time.
- Cleanup: Pi /tmp files removed by the script (verified); dfc5 HAR / HEF deleted (regenerable with compile_head.py); ONNX, calib and logs kept.

| Direction | Decision | Criterion |
|---|---|---|
| w 512 head for deployment | **GO** | board non-inferior (+0.0), 32 vs. 47 ms, 0% two-step decisions |
| head on the Hailo NPU | **NO-GO** | 13.9 ms on the NPU + ~11 ms CPU pre-processing > 16.6 ms all-CPU, as the bytes law predicted |
[2026-11-27 02:12 UTC] **P-S board energy (Q-Pi8, measurement completing the frontier):** SoC energy per decision of the w 512 vs. w 1024 head on the board, by the PART2 §2f method (PMIC `vcgencmd pmic_read_adc`, Σ I × V over the rails, Hailo card not included). 3 min idle, then 3 min back-to-back decisions per head through `pi_policy_server_w.py`.
- Reported: decisions / s, mean SoC power, J per decision, J above idle. Prediction: w 512 lower by roughly its CPU-time share.
[2026-11-27 02:20 UTC] **Q-Pi8 result (board SoC energy, PMIC Σ I × V, Hailo card excluded; back-to-back decisions, 3 min each; data in `rt_gate/analysis/qpi8/`):**
- Idle SoC 1.94 W.
- **w 512:** 13.91 decisions / s, 5.85 W, **0.421 J / decision (0.281 J above idle)**.
- **w 1024:** 11.02 decisions / s, 6.12 W, **0.555 J / decision (0.379 J above idle)**.
- **w 512 uses 24% less SoC energy per decision (26% above idle) at equal board success (Q-Pi7).**
- In this stress client each decision also re-encodes the previous frames (enc-prev 19.2 ms), so absolute J / decision is above the PART2 0.31 J loop figure. The w 512 vs. w 1024 comparison is like-for-like.
- **Capacity-latency-energy frontier on the board, complete:** w 512 = equal success, −31% median decision time, −24% energy, 0% two-step decisions.
- Cleanup verified: Pi servers stopped, /tmp/pmic_log.sh removed.
[2026-11-27 02:28 UTC] **New line (deployment generality, from recent research): third-person camera viewpoint robustness of the edge-distilled student (P-VP).**
- **Why:** LIBERO-Plus (2510.13626) finds camera viewpoint the most damaging perturbation for VLAs (e.g. OpenVLA 76.5 → 1.1). Follow-ups (motion-centric frames 2605.11809, TBD-VLA 2606.07895, WARP-VLA 2610.11508) attack it.
  - On a real Pi robot the camera mount will not match the training rig, so this is a deployment risk.
  - Unlike pixel noise (where plain feature augmentation matched privileged distillation, g203), a viewpoint change cannot be applied to stored demo frames. Only on-policy rendering can produce it. That makes this the case where privileged teacher distillation should be *necessary*.
- **Harness `--campose THETA,DZ`:** orbits the agentview camera by θ about the vertical axis through its look-at point on the table plane (plus height DZ). Applied after every reset, with one open-gripper no-op step to re-render; '0,0' is the matched control.
  - g69 replay 282 / 280 verified.
  - Rendered views at 0 / 20 / 40° checked by eye (`figures/campose_views_0_20_40.png`: scene stays in view).
  - 1-episode smoke: the dagger2 head succeeds at 0° and fails at 20° and 40° (task 0).
- **P-VP0 (screen, still bowls, the g141 tri cells with scene seeds 5000 / 6000 = 100 episodes per arm):** dagger2 and π0.5 (zero latency, sync E5) at θ ∈ {0, 10, 20, 30}°. 160 jobs, π0.5 servers 10430-33.
- **Rules (fixed before data):**
  - "the edge student inherits the teacher's viewpoint robustness" if at every θ the student's drop from its θ = 0 success is within 10 points of π0.5's drop. Otherwise the student is more fragile.
  - Beyond success: failure phases and close geometry per θ (traced).
- **Conditional next (P-VP1, pre-registered now):** if the student is more fragile, privileged-view DAgger. The student drives with a randomised θ ∈ [−30, 30]°; π0.5 labels each state from the canonical view (camera restored, re-rendered for the teacher only). Compared at equal data with a DAgger round where π0.5 also sees the perturbed view.
[2026-11-27 03:56 UTC] **P-VP0 verdict (g228, still bowls, 100 episodes per arm, traced; camera orbited θ about the table look-at point):**

| θ | dagger2 (21 M on-board student) | π0.5 (3.6 B teacher) | student − teacher |
|---|---|---|---|
| 0° | 98.0 | 99.0 | — |
| 10° | 92.0 | 99.0 | −7.0 [−12.0, −2.0] |
| 20° | 83.0 | 99.0 | −16.0 [−25.0, −8.0] |
| 30° | 60.0 | 96.0 | −36.0 [−50.0, −22.0] |

- **Rule (student drop within 10 points of the teacher's at every θ): NOT MET** at 20° (15 vs. 0) and 30° (38 vs. 3). **The edge student does not inherit π0.5's viewpoint robustness.**
- **Beyond success:**
  - The student's failures under rotation are mostly **drops** (1 → 5 → 11 → 25% of episodes from 0° to 30°), plus misses at 30° (no_close 13%).
  - Its first close still lands near the bowl (median hand-bowl offset within ±0.5 cm in x, 1.9-3.6 cm in y at every θ). So it *finds* the bowl but grasps it badly from the rotated view.
  - π0.5's only failures at 30° are 4 drops.
  - Contrary to LIBERO-Plus's general finding, the LIBERO-finetuned π0.5 is robust to a 30° orbit, so it can label perturbed views.
- **Triggers P-VP1** (pre-registered 02:28): privileged-view DAgger vs. same-view DAgger at equal data. The harness `--pvlab 1` re-renders the canonical view for the teacher only.
  - Verified with a recording dummy teacher: the teacher image at θ = 20° is identical to θ = 0° (mean |Δpixel| 0.00), while the student's view differs (26.7).
  - `--campose rand30,0` draws θ ~ U[−30, 30]° per episode. g69 replay 282 / 280.
- [2026-11-27 03:58 UTC] **P-VP1 launched (g229).**
  - **Collection (g229c, 80 jobs):** two extra DAgger rounds from the dagger2 head on the r3 protocol (seeds 19000-22000, vset 0 / 5 / 10, 400 episodes each), with θ ~ U[−30, 30]° per episode.
    - (A) `dagger_pv1`: π0.5 labels the canonical view (privileged view);
    - (B) `dagger_sv1`: π0.5 labels the same rotated view.
    - 8 π0.5 servers 10440-47.
  - **Training:** r1 + r2 + (A) → `t2_ours_dagger2pv.pt`; r1 + r2 + (B) → `t2_ours_dagger2sv.pt`. The equal-data clean control is the existing dagger3 (r1 + r2 + clean r3).
  - **Eval (g229, 180 jobs):** all three heads at θ = 0 / 20 / 30°, still, the g228 cells, traced.
  - **Rules (fixed before data):**
    - **(a)** privileged-view − same-view at θ = 30°, CI > 0 → the canonical-view teacher matters;
    - **(b)** privileged-view − dagger3 at θ = 30°, CI > 0 → viewpoint-randomised DAgger works at all;
    - no-harm: privileged-view at θ = 0° ≥ 95 (dagger2 98).
  - **Beyond success:** drop / no_close rates per θ (the student's rotation failure mode is drops).
- [2026-11-27 04:40 UTC] **Recent-research check for P-VP1 (novelty / baselines):**
  - Closest: Acar et al. (RA-L 2023, 2303.07026): a multi-camera teacher → single-camera student with camera randomisation. They report randomisation alone is not enough without distillation guidance, which is exactly P-VP1's arm B (same-view labels) vs. A (canonical-view teacher) question.
  - DAgger from privileged teachers into vision students is standard (DextrAH-RGB 2412.01791; VIRAL 2511.15200; ViLoMan 2609.19340; Isaac Lab tutorial).
  - **Not found:** a canonical-view *VLA* teacher labelling a viewpoint-randomised edge student, or a test of viewpoint robustness for an on-board distilled student against its VLA teacher.
  - So P-VP1 is an application of privileged-view distillation, reported as such, with a mechanism contrast (A vs. B at equal data) that Acar et al. lacked for a robust teacher.
- [2026-11-27 05:41 UTC] **P-VP clue** (`baselines/view_err.py`; the dagger2 head's first action vs. π0.5's canonical-view label on the 37 finished dagger_pv1 files, 62k states; features from the rotated view):

| \|θ\| | xyz error (env units) | rotation | gripper |
|---|---|---|---|
| 0-10° | 0.119 / 0.089 / 0.159 | 0.015 / 0.028 / 0.019 | 0.113 |
| 10-20° | 0.145 / 0.112 / 0.195 | 0.017 / 0.034 / 0.022 | 0.114 |
| 20-30° | 0.154 / 0.110 / **0.227** | 0.019 / 0.035 / 0.023 | **0.148** |

  - Rotation errors barely move.
  - The growth is in **vertical (z, +43%)** and x (+30%) translation, and in gripper timing at 20-30° (+31%).
  - That matches the closed-loop failure mode (drops): the student mis-estimates *height* and close timing from a rotated monocular view, not the bowl's identity or orientation.
- [2026-11-27 06:01 UTC] User: "are we testing hybrid running? ... i think it is not important." Confirmed: no hybrid jobs since g209 (closed NO-GO 2026-11-26 00:38); the π0.5 servers running now are DAgger labellers for P-VP1. The hybrid line stays closed; the Pi-vs-server measurements remain write-up context only.
[2026-11-27 06:16 UTC] **User: "when do we get the baseline results on the Pi board?" then "you should get the pi baselines results using both NPU and CPU the same as ours."**
- **Status so far:** every baseline success number was simulation with Pi-*measured* latency injected (TurboVLA CPU 1.18 s → d24; TurboVLA NPU-vision *estimate* → d7; SmolVLA 30 s). No baseline has run hardware-in-the-loop yet, and TurboVLA's NPU+CPU deployment was only an estimate, because its DINOv3 backbone failed 4 Hailo compile attempts (2026-11-21: RoPE slice/concat, prefix-token concat mapping, attention-matmul quantisation).
- **Q-Pi9 (now):** TurboVLA hardware-in-the-loop.
  - The official checkpoint's per-decision graph (DINOv3 + projection + fusion + action head) is re-exported with the BERT text outputs as inputs (`baselines/export_turbovla_pi.py`; the export wrapper equals the full model forward exactly, max |Δ| 0.0).
  - It runs on the Pi with onnxruntime (`q_pi9/pi_turbovla_server.py`).
  - GS11 relay `baselines/serve_turbovla_pi.py` does the official pre- / post-processing.
  - **Verified:** Pi ONNX vs. torch fp32 max |Δ| 2e-6 on 24 real frames; end-to-end relay vs. local fp32 policy max |Δ| ≤ 1e-6 on 3 real frames. Pi time 1.18-1.21 s per decision.
  - Harness: a remote policy's reported 'ms' now feeds `--dauto` (g69 replay 282 / 280).
- **Q-Pi9a (CPU-only, runs first, g230):** TurboVLA on the Pi CPU, Object 10 cm/s, the Q-Pi2 cells (seeds 5000 / 6000, 100 episodes), sync E12, delay from the board's measured time. Rule: our board dagger2 (83.0, Q-Pi2) − board TurboVLA, CI > 0. Board vs. its simulated d24 arm (g182) reported.
- **Q-Pi9b (NPU + CPU, the user's fair deployment):** a new attempt to compile TurboVLA's DINOv3 for the Hailo-8L, removing the three known blockers by construction:
  - patchify **and the prefix-token concat on the CPU** (tokens enter the NPU as an input);
  - **RoPE as inputs plus a fixed linear map** (rotate-half as a 64 × 64 matrix, cos / sin as network inputs instead of broadcast constants);
  - if the attention-matmul quantisation still fails, per-layer 16-bit activations or clipping.
  - If it compiles, its board time and output fidelity are gated, then the same board run with vision on the NPU and the rest on the CPU, exactly our split.
- [2026-11-27 06:20 UTC] **Q-Pi9b progress:** the rewritten DINOv3 (`/SSD/dl_imp_vla/dfc6/export_dino_npu.py`) equals TurboVLA's own vision encoder on 80 real LIBERO views (max |Δ| 0.0; token scale 26.5). **The Hailo DFC 3.34 now parses it**: the RoPE and prefix-concat blockers of 2026-11-21 are gone. Inputs are mapped as 1 × 261 × 768. Quantisation and compile are running (`compile_dino.log`); the 256-token attention-matmul quantisation failure of 2026-11-21 is the remaining risk.
- Q-Pi9a (TurboVLA CPU-only on the board, g230) running.
- [2026-11-27 07:27 UTC] **Q-Pi9b gate (3) result:** DINOv3 on the Hailo DFC.
  - **Translation is exact:** native and fp-optimised emulators vs. TurboVLA's vision encoder give err / var 0.0000, cos 1.0000.
  - **int8 quantisation (opt level 1, 64 calibration views) destroys it:** err / var 3.48, cos 0.21.
  - So the remaining blocker is quantisation of DINOv3's large-activation layers (token scale ~26; DINOv3 is known for high-norm outlier tokens), not the graph.
  - The compile of this HAR continues only to obtain the *board timing* of DINOv3 on the Hailo (latency does not depend on the weight values).
  - The accuracy fix is being diagnosed with the DFC layer-wise noise analysis (`dfc6/noise.py`); candidate fixes are 16-bit precision on the offending layers or activation clipping.
- **Demo videos (user request, 2026-11-27 06:5x):**
  - `demo/make_demo.py` renders the same scene and belt seed for ours / TurboVLA CPU / TurboVLA NPU-estimate / π0.5 (SmolVLA optional) at their deployment latencies, using the evaluation harness.
  - Harness options `--frames_every`, `--frames_wrist`; g69 replay 282 / 280.
  - `demo/run_demo.sh` starts and stops its own servers.
  - **First video** (`demo/videos/spatial_t0_10cms.mp4`): all four succeed — ours at step 75, π0.5 85, TurboVLA-NPU-estimate 114, TurboVLA-CPU 247.
[2026-11-27 07:48 UTC] **P-VP1 verdicts (g229, still bowls, 100 episodes per arm, traced, no exclusion):**

| θ | privileged-view DAgger (A) | same-view DAgger (B) | dagger3 (clean extra round) | π0.5 (g228) |
|---|---|---|---|---|
| 0° | 98.0 | 96.0 | 97.0 | 99.0 |
| 20° | 99.0 | 92.0 | 83.0 | 99.0 |
| 30° | 92.0 | 93.0 | 60.0 | 96.0 |

- **(a) A − B at 30°: −1.0 [−9.0, +6.0] → NOT SUPPORTED.** The canonical-view teacher is not needed, because π0.5 is itself robust to the rotation, so its same-view labels are as good. (At 20° A − B = +7.0 [+1.0, +13.0], post-hoc, not a rule.)
- **(b) A − dagger3 at 30°: +32.0 [+19.0, +46.0] → SUPPORTED.** Viewpoint-randomised on-policy DAgger closes the viewpoint gap: 60 → 92-93 at 30°, vs. π0.5's 96.
- **No-harm:** A at 0° 98.0 ≥ 95 ✓.
- **Beyond success:** the rotation failure mode is fixed where it lived. Drops at 30° fall from 33% (dagger3) to 4% (A and B); no_close 1-3%.
- **Reading:** the student does not inherit the teacher's viewpoint robustness from canonical-view data (P-VP0), but acquires it in one 400-episode on-policy round with randomised cameras.
  - This needs on-policy rendering; demo frames cannot be re-rendered from new viewpoints.
  - The privileged-view variant adds nothing measurable at 30° with a robust teacher. Acar et al.'s "distillation guidance is needed" holds here only in the sense that the guidance must come from a teacher queried on the new views, whichever view the teacher sees.

| Direction | Decision | Criterion |
|---|---|---|
| viewpoint-randomised DAgger for the edge student | **GO** (write-up; deployment recipe) | +32.0 [+19.0, +46.0] at 30°, no cost at 0° |
| canonical-view (privileged) labels vs. same-view | **NO-GO** (equal) | −1.0 [−9.0, +6.0] at 30° |

- Cleanup: π0.5 10440-47 stopped by the chain (verified at the time of the eval: GPUs held only by eval jobs).
- [2026-11-27 07:49 UTC] **Q-Pi9b:**
  - The DFC layer-wise noise analysis crashes inside the RoPE matmul (`q @ R`, an activation × constant matmul; 768 vs. 780 dimension mismatch in its quantised op).
  - **v2 export:** the rotate-half is folded into extra dense projections of the normed input (`q @ R = h @ (Rᵀ W_q)ᵀ + b_q R`, same for k), so RoPE uses only dense layers plus elementwise ops with the C / S inputs. Still equal to TurboVLA's encoder on 80 real views (max |Δ| 0.0). Sensitivity check: dropping RoPE changes the output by up to 222, so the comparison is live.
  - v2 quantisation (opt level 1) running. It compiles only if the quantised emulator reaches cos ≥ 0.95 vs. float.
  - The v1 build keeps compiling for timing.
- [2026-11-27 08:40 UTC] **Q-Pi9b v2:** folding RoPE into dense layers does not fix quantisation (quantised emulator err / var 1.66, cos 0.21; not compiled by the guard). So the int8 failure is DINOv3's activation ranges, not RoPE.
  - Layer-wise noise analysis on the v2 HAR (no activation × constant matmul now) is running, to find the layers that need 16-bit or clipping.
  - The v1 timing build is in "Building HEF" (multi-context).
- [2026-11-27 08:42 UTC] **Q-Pi9b v1 HEF compiled** (137.5 MB, multi-context, 1 h 54 min). Its int8 accuracy is broken (cos 0.21), but latency does not depend on the weights.
  - **Prediction from the Hailo bytes law (0.60 ms / MB), stated before the board run: ~82 ms per view → ~165 ms for TurboVLA's two views** + 108 ms CPU tail (measured 2026-11-20) ≈ 0.27 s per decision. That is below the 0.35 s estimate used for the d7 "NPU" arm.
  - The board timing runs after Q-Pi9a frees the Pi (queued: `qpi9b_time.sh`; no Hailo use during the CPU run, so its measured delays stay clean).
[2026-11-27 08:58 UTC] **Q-Pi9b board timing: TurboVLA's DINOv3 on the Hailo-8L, measured.**
- **117.7 ms per view** (median of 37, p90 117.9). The bytes-law prediction was ~82 ms (137.5 MB HEF): the law under-predicts this ViT by 43%, consistent with the 30% miss already recorded for ViT-B (2026-11-20). The law holds for CNNs and our flow head, not for transformers.
- **TurboVLA NPU + CPU decision time** = 2 views × 117.7 + 108 ms CPU tail (measured 2026-11-20) ≈ **0.34 s**. That is **the delay-7 setting already used for the "TurboVLA NPU estimate" arms** (g182, g183, g206, g220; 7 × 50 ms = 0.35 s). Those arms are now timing-faithful on the board.
- **Accuracy caveat:** int8 quantisation of DINOv3 still breaks its output (cos 0.21, two attempts), and the DFC's layer-wise noise analysis crashes inside its own attention matmul (768 vs. 780 shape bug). So the delay-7 arms run TurboVLA's *float* vision at the *measured NPU* speed, an **upper bound** for TurboVLA's real NPU + CPU deployment.
- The timing ran during Q-Pi9a (Pi CPU baseline) for ~6 s (08:58:06-08:58:12 UTC, Hailo only); Q-Pi9a decisions in that window are checked for timing contamination at its verdict. Files removed from the Pi.
[2026-11-27 09:25 UTC] **User: "you can test harder tasks in server." → P-HD: harder dynamics than the 10 cm/s belt (rules fixed before data).**
- **Why:** the current belt is ±5 cm at 10 cm/s with random direction flips at rate 1/τ (τ = 1 s) plus bounces at the range ends. The dynamic-manipulation literature argues conveyor-like motion is too predictable (DynamicVLA 2601.22153), and VLALagBench (2611.03103) goes up to 20 cm/s on LIBERO.
- **Cells:** (v 20 cm/s, τ 1.0 s) and (v 20 cm/s, τ 0.25 s, four times more direction flips), plus the existing (10, 1.0) base.
- **Policies** (deployment-faithful timing), Spatial + Object, the base cells' seeds / init states, traced, 480 jobs (g231):
  - ours (dagger2, async E8 d2);
  - TurboVLA with NPU + CPU timing (sync E12 d7 = the board-measured 0.34 s);
  - π0.5 (zero latency, reference).
- **Rules (per suite, no exclusion, cluster bootstrap; `analysis/did4.py`):**
  - **(a)** "the on-board policy degrades less than TurboVLA under harder dynamics" if DiD = (ours_hard − ours_base) − (turbo_hard − turbo_base) has CI > 0, at (20, 0.25);
  - **(b)** the same for (20, 1.0);
  - **(c)** reported: ours vs. π0.5 gap per cell.
- **Beyond success:** failure phases (no_close vs. drop), hand-bowl offset at the first close, hand velocity matching in the last 10 steps, steps-to-success.
- **Servers:** TurboVLA 10000-07, π0.5 10460-67, 5 h timers, stopped by the chain.
[2026-11-27 10:49 UTC] **Q-Pi9a verdict (TurboVLA fully on the real Pi 5 CPU, hardware-in-the-loop, Object 10 cm/s, the Q-Pi2 cells, 100 episodes, no exclusion):**
- **Our board policy 83.0 vs. board TurboVLA 53.0: +30.0 [+20.0, +41.0] → SUPPORTED.** The first baseline measured fully on the board loses by 30 points to our on-board policy.
- Board vs. its simulated d24 arm (g182, same cells): 53.0 vs. 60.0, −7.0 [−15.0, +1.0].
- **Beyond success:**
  - **Measured delays:** median 24 steps (1.2 s), p99 25, 1,886 decisions. 5 decisions (0.3%) took 26-35 steps; the 35 falls in the 6-s Hailo-timing window at 08:58, so contamination is negligible.
  - **TurboVLA on the board needs a median 501 steps to succeed** (ours ~145 on Object), first lift at step 214.
  - The stop-and-think pauses dominate its episode time.
- Cleanup: Pi servers and tunnel stopped by the chain (verified 0 local relays); `~/llm_cost/q_pi9` (444 MB ONNX + refs) removed from the Pi (regenerable with `baselines/export_turbovla_pi.py`).
[2026-11-27 10:54 UTC] **Q-Pi10 (pre-registered now): the viewpoint result on the real board.** The int8 Hailo encoder sees the rotated view; that is the part simulation cannot check.
- Arms: dagger2 (`t2_ours_dagger2_pi_full.pt`) and the viewpoint-randomised head (`t2_ours_dagger2pv_pi_full.pt`, exported like the others); still bowls, θ = 30°, the g229 cells (seeds 5000 / 6000, 100 episodes each), `--policy pi --dauto 1`.
- **Rules:**
  - **(a)** board pv − board dagger2 at 30°, CI > 0 (sim: +32);
  - **(b)** board pv within 10 points of sim pv (92).
- The chain starts / swaps / stops the Pi servers and the tunnel.
[2026-11-27 11:11 UTC] **P-HD rule (b), Spatial (complete arms, 200 episodes each):**
- ours 63.5 → 57.0 (−6.5); TurboVLA-NPU-timing 64.5 → 53.0 (−11.5); **DiD +5.0 [−2.0, +12.0] → NOT SUPPORTED** (ours loses less, not resolved).
- At 20 cm/s ours 57.0 vs. TurboVLA 53.0.
- **Beyond success: the two degrade differently.**
  - TurboVLA's misses rise to 39.0% (no_close; from ~25% at 10 cm/s), with few drops (4.5%): its 0.34 s pauses lose the faster bowl before it closes.
  - Ours keeps reaching (no_close 29.5%) but drops more (12.0%).
- Rule (a) (τ 0.25) and Object wait for their TurboVLA arms.
[2026-11-27 11:41 UTC] **P-HD rule (a), Spatial (20 cm/s, τ 0.25; complete arms):**
- ours 63.5 → 56.5 (−7.0); TurboVLA-NPU-timing 64.5 → 55.0 (−9.5); **DiD +2.5 [−5.5, +11.0] → NOT SUPPORTED.**
- **Beyond success:**
  - TurboVLA again fails by missing (no_close 36.5%, drops 5.0%), ours by a mix (no_close 28.0%, drops 14.0%).
  - **At the first close:** hand-bowl xy offset median 5.95 cm (p75 14.0) for ours vs. 6.64 (p75 **29.8**) for TurboVLA. TurboVLA's tail of closes lands far from the bowl.
  - **Hand speed along the belt in the last 10 steps:** ours 3.0 cm/s vs. TurboVLA 1.0 (bowl ~20). Neither tracks; ours moves with the bowl about 3× more.
- Object comparisons wait for TurboVLA's Object arms (21/40).
[2026-11-27 12:11 UTC] **P-HD rule (b), Object (20 cm/s, τ 1.0; complete arms):**
- ours 85.0 → 73.0 (−12.0); TurboVLA-NPU-timing 70.5 → 58.5 (−12.0); **DiD +0.0 [−13.0, +11.5] → NOT SUPPORTED** (equal degradation).
- **The level gap persists at the harder setting: ours 73.0 vs. TurboVLA 58.5, +14.5 [+5.5, +23.5]** (same as at 10 cm/s, +14.5).
- **Beyond success:** on Object both fail mostly by closing without a lift (no_lift: ours 20.5%, TurboVLA 28.0%); TurboVLA also misses more (no_close 9.5% vs. 0.5%).
- π0.5 arms started.
[2026-11-27 12:13 UTC] **User: "focus on harder tasks or benchmarks that we can run on the Pi board." → Q-Pi11 (pre-registered now; queued after Q-Pi10).**
- The board-runnable harder task is the P-HD dynamics: belt 20 cm/s with direction flips every 0.25 s on average.
  - Our dagger2 heads on the real Pi (`--policy pi --dauto 1`), Spatial then Object, the g231 cells with scene seeds 5000 / 6000 (100 episodes each).
  - The chain (`g233.sh`) starts / swaps / stops the Pi servers and the tunnel.
- **Rules (fixed before data):**
  - **(a)** board within 10 points of the simulated arm on the same cells (sim Spatial 56.5, Object 71.5 on all cells);
  - **(b)** reported: board harder vs. board 10 cm/s on the same heads (Spatial 61.5, pooled Q-Pi1 + 1b; Object 83.0, Q-Pi2).
- **Baselines on the board at this setting:** TurboVLA-CPU at 1.2 s / decision needs ~8 h per 100 episodes (Q-Pi9a), which does not fit the window. TurboVLA-NPU cannot run accurately (int8). So the baseline comparison at this difficulty stays at board-measured *timing* in simulation (g231).
- **Board-runnable harder benchmarks for after the window (proposal, not queued):** LIBERO-Plus-style perturbations in the same harness (camera viewpoint: done in sim, board check Q-Pi10 running; lighting, object layout and sensor noise not yet), and a moving destination with a small target.
[2026-11-27 12:39 UTC] **User (again): "you can test harder tasks in server." → P-JD: sudden target displacement mid-approach (rules fixed before data).**
- **Why this task:** the belt results (T1b, P-HD) showed that *predictable* motion barely separates fast from slow policies: a slow policy can aim at where the object will be. A sudden displacement is the canonical test of closed-loop reaction. The information arrives at an unpredictable instant, so a policy with decision cadence C cannot respond before it has re-observed.
  - Closest prior work: AsyncMixVLA (2611.28585, LIBERO-Long mid-rollout perturbations such as a 3 cm post-grasp slip, solved by switching policies); LIBERO-ReAct (2610.12914, perturbs the robot's actions and state, not the object); VLALagBench (2611.03103, moving targets, not jumps).
  - None measures **reaction time** from the trajectory, or splits it into information latency (set by the execution schedule) and policy response (set by skill). Both are board-runnable here.
- **Perturbation** (`rt_eval_exp.py --jump 6,8`): once per episode, when the hand first comes within 8 cm (xy) of the target before any close command, the target is teleported 6 cm in the first of 8 compass directions (seeded order) that keeps it ≥ 8 cm from every other object.
  - 6 cm exceeds half the gripper opening, so a policy that does not re-perceive must miss.
  - Control arm `--jump_ghost 1`: same trigger and direction recorded, nothing moved; this is identical to a plain still-object run.
  - Smoke: g69 replay 282 / 280 ✓; the trigger fires at t ≈ 20-33 in 9/9 smoke episodes.
- **Arms** (still objects, v = 0; the g231 cells, 200 episodes per arm, Spatial + Object; jump and ghost for each):
  - ours dagger2 (async E8 d2);
  - TurboVLA with NPU timing (sync E12 d7) and with board-CPU timing (sync E12 d24);
  - π0.5 (sync E5 d0, reference).
  - Jobs: g234a = ours + TurboVLA, 480 jobs; g234b = π0.5, 160 jobs, after g231.
- **Metrics:**
  - success;
  - **reaction time** RT = first step after the jump at which the hand has moved ≥ 3 cm along the jump direction. The null comes from the ghost arm with its phantom direction; never → censored, counted as ∞;
  - **information latency** IL = arrival of the first plan computed from a post-jump frame. Schedule bounds, predicted before data: π0.5 [1, 5], ours [3, 10], TurboVLA-NPU [8, 26], TurboVLA-CPU [25, 60] steps;
  - **response** = RT − IL;
  - failure phases;
  - trigger and moved rates per arm. No episode is excluded.
- **Rules (per suite, cluster bootstrap, `analysis/did4.py`):**
  - **(a)** DiD = (ours_jmp − ours_gho) − (turbo7_jmp − turbo7_gho), CI > 0 → "the on-board policy recovers from a sudden displacement better than TurboVLA at its NPU speed";
  - **(b)** mechanism: median RT ours − turbo7, CI < 0;
  - **(c)** reported: TurboVLA-CPU and π0.5 DiDs, ours vs. π0.5 jump cost, IL against the schedule bounds, response (skill) per policy.
- **Prediction, for falsifiability only (not a rule):** (a) holds on both suites. If (b) holds but (a) does not, reaction speed does not turn into recovery, and the bottleneck is re-grasping skill (response), not compute.
- **Board follow-up (Q-Pi12, queued after Q-Pi11):** the same jump / ghost on the real Pi for ours (`--policy pi --dauto 1`), Spatial; rule: board jump cost within 10 points of sim.
[2026-11-27 12:43 UTC] **Q-Pi10 interim (dagger2 arm complete; rule (a) waits for the pv arm): the board does *better* than simulation at 30°.**
- Board dagger2 at θ = 30°: **79.0** vs. simulated 60.0 (g228, same cells): **+19.0 [+9.0, +30.0]** (paired cluster bootstrap, no exclusion).
  - At θ = 0° every head was within 8 points of simulation, so this is a new board-vs-sim gap, and it lies outside that band.
  - Board decision delays: median 1 step, 25% two-step. The simulated arm used a fixed delay of 2.
  - Board failures: none without a lift; all 21 failures are after a lift. Simulated: 3% no lift, 37% after a lift.
- **Mechanism probe g235 (fixed before data):** simulated dagger2 at 30° with delay 1 (otherwise identical, traced, 20 jobs).
  - If it lands within 8 points of the board's 79, the delay explains the gap (the rotated-view policy is timing-sensitive).
  - If it scores ≤ 68, the delay does not explain it, and the board's int8 Hailo encoder numerics are the next suspect (Hailo-emulator features on the rotated frames vs. float).
[2026-11-27 13:28 UTC] **g235 result (delay probe, fixed before data):** simulated dagger2 at 30° with delay 1 scores **62.0** (vs. 60.0 at delay 2; +2.0 [−8, +12]). The board's 79.0 remains +17.0 [+5, +29] above it. **The delay does not explain the board-sim gap.**
- **Next suspect, as pre-registered:** the board's int8 Hailo encoder. **g236 (fixed before data):**
  - Setup: simulated dagger2 with the encoder replaced by the **DFC's int8 emulator of the same quantized HAR the board's HEF was compiled from** (`rt_gate/hailo_emu_server.py`, persistent Keras model, 23 ms per frame; fidelity on the held-out test frames cos 0.9978, err/var 0.0031, matching the compile record). Torch head, delay 2, at θ = 30° and θ = 0°, the g228 cells, traced.
  - `vla_gate/npu_client.py` takes `NPU_PORT` (comma list, one port per process picked by pid); the harness is unchanged.
  - **Rule:** if emu-30° is within 8 points of the board's 79 (≥ 71), the int8 encoder numerics explain the gap. That would mean the quantised encoder is *more* viewpoint-robust than the float one, and the next step is a feature-level mechanism check. If it scores ≤ 68, the gap is outside the encoder (Pi-side preprocessing or the NumPy head).
  - Emu-0° is the no-harm check: within 8 points of float 98.
[2026-11-27 14:04 UTC] **P-HD complete (g231; all arms 200 episodes, no exclusion).**
- **Rule (a), Object (20 cm/s, τ 0.25):** ours 85.0 → 71.5 (−13.5), TurboVLA-NPU-timing 70.5 → 58.5 (−12.0), **DiD −1.5 [−12.0, +9.0] → NOT SUPPORTED**.
  - All four P-HD DiDs are n.s. (+5.0, +2.5, +0.0, −1.5): **harder belt dynamics degrade both policies alike.** The Object level gap (+13.0 to +14.5) persists.
- **(c) ours vs. π0.5 (zero latency), per cell:**
  - Spatial τ 1.0: −4.5 [−9.5, 0.0]; Spatial τ 0.25: **−10.5 [−16.0, −6.0]**;
  - Object τ 1.0: +2.5 [−5.5, +10.0]; Object τ 0.25: −2.0 [−8.5, +4.5].
- **Beyond success: the student's extra failures are drops.**
  - Spatial τ 0.25: drops 14.0% vs. π0.5's 6.5%; misses (no_close) 28.0 vs. 24.5. Object τ 0.25: drops 8.0% vs. 1.5% (no_lift 16.5 vs. 17.5).
  - TurboVLA's are misses and no-lifts (Object no_lift 28.5%).
  - The same signature appeared under camera rotation (P-VP0: drops 1 → 25% from 0° to 30°, π0.5 ≤ 4%).
  - **So the student-specific weakness under harder conditions is grasp retention, not reaching or timing.** The closest a method can target is the gripper-close / lift segment: action divergence from π0.5 just before and after the close.
- Cleanup: the chain stopped TurboVLA servers 10000-07 and π0.5 servers 10460-67 (0 left).
[2026-11-27 14:13 UTC] **g236 result (rule fixed before data): the int8 encoder does not explain the board's +19 at 30°.**
- Simulated dagger2 with the DFC int8 emulator of the board's encoder: **60.0 at 30°** (float 60.0, +0.0 [−11, +11]) and 98.0 at 0° (float 98.0, no harm). The board's 79.0 stays +19.0 [+5, +32] above.
- Failure phases are the same as float: drops 28% vs. 25%, misses 7 vs. 13%. Quantisation changes neither the rate nor the failure kind.
- **Remaining differences between board and sim:** (i) the real HEF vs. its emulator; (ii) the Pi's NumPy head, whose flow noise is one `default_rng(0)` stream for the whole server session, while simulation re-seeds torch per episode (A.seed + ep), the same draws in every simulated arm.
- **g237 (fixed before data), cheapest split first:** simulated dagger2 at 30° with only the flow-noise stream changed (`--noise_seed 1`, `2`; new option, the scene / numpy streams are unchanged, g69 replay 282 / 280). 2 × 100 episodes.
  - If either seed reaches ≥ 71, or the three seeds (0, 1, 2) span ≥ 15 points, the board-sim gap is within flow-noise-realisation variance. Then every simulated arm that shares the noise stream understates variance at 30°, and the viewpoint numbers need multi-seed reporting.
  - If all three stay within 60 ± 8, the gap is board-specific (real HEF or NumPy head). The next split, the real Hailo HEF with the torch head in simulation, needs the Pi after Q-Pi11.
[2026-11-27 14:20 UTC] **Q-Pi10 verdict (real Pi 5 + Hailo-8L, hardware-in-the-loop, still bowls, θ = 30°, the g228 cells, 100 episodes per arm, no exclusion):**
- **(a) Board viewpoint-randomised head (pv) 94.0 vs. board dagger2 79.0: +15.0 [+2.0, +27.0] → SUPPORTED.**
- **(b) Board pv 94.0 vs. simulated pv 92.0: +2.0 [−3.0, +8.0], within 10 → SUPPORTED.**
- The board gain (+15) is smaller than the simulated one (+32 vs. dagger3; dagger2 sim 60), because the *board dagger2* is 19 points above its simulation. That gap is being split (g235 delay ✗, g236 int8 encoder ✗, g237 flow-noise seed running).
- **Beyond success:**
  - pv removes the rotation failure kind: failures after a lift (drops) fall 21% → 3% (no-lift 0 → 3%). It succeeds sooner: median t_ok 97.5 vs. 118 steps, first lift at 51 vs. 54.5.
  - Decision delays on the board: median 1 step for both; two-step decisions 33.8% (pv) vs. 25.2% (dagger2), same width-1024 head. The pv arm ran later, under higher server load (g234), so the board-side encode-to-decision wait varies with the GS11 load.
[2026-11-27 14:29 UTC] **P-JD scheduling fix.** g234a runs its 480 lines in file order with 24 slots, so the ghost (control) arms would only start after every jump arm, past the window. The ghost lines now also run in a second launcher (g234c, 16 slots, ours → TurboVLA-NPU → TurboVLA-CPU). `rt_run_exp.sh` skips a `--jump` job whose output already exists, so neither launcher repeats the other's finished jobs. Rules unchanged.

[2026-11-27 14:29 UTC] **User: "are there other harder benchmarks?" → P-PRO: a LIBERO-PRO-style position perturbation (rules fixed before data).**
- **Why:** LIBERO-PRO (2510.03827) reports that π0 / π0.5 collapse when initial object positions change, and reads high LIBERO scores as partly memorisation. The distillation question is whether the 21M student memorises layouts *more* than its 3.6B teacher.
  - Our g97 language probe already showed TurboVLA ignores the text when the layout identifies the task.
- **Perturbation** (`rt_eval_exp.py --initpos 8`, new): right after reset, the target object is moved 8 cm in the first of 8 compass directions (seeded order) that keeps it ≥ 8 cm from every other object centre. The frame is re-rendered without a sim step.
  - So `--initpos 0` is bit-identical to an unperturbed run. Smoke: the t = 78 / 74 / 78 of the g234 ghost smoke are reproduced; g69 replay 282 / 280 ✓.
  - **Controls** = the g234 ghost arms, the same unperturbed cells.
  - Caveat: on Spatial, moving the target can break the relation the instruction names ("the bowl between the plate and the ramekin"). The success check still names the same object, as in LIBERO-PRO.
- **Arms** (g238, 120 jobs, still objects, scene seeds 5000 / 6000 = 100 episodes per arm, traced): ours dagger2 (async E8 d2), TurboVLA-NPU timing (sync E12 d7), π0.5 (sync E5 d0); Spatial + Object.
  - Own servers: TurboVLA 10030-31, π0.5 10490-93, stopped by its chain.
- **Rules (per suite, `did4.py`-style DiD with cluster bootstrap, clusters complete in all arms):**
  - **(a)** DiD (ours_pro − ours_gho) − (π0.5_pro − π0.5_gho), CI < 0 → "the student memorises layouts more than its teacher";
  - **(b)** DiD (ours_pro − ours_gho) − (turbo7_pro − turbo7_gho), CI > 0 → "ours is more position-robust than TurboVLA".
- **Beyond success: memorisation index.** At the first close command, is the hand nearer the *old* target position p0 than the new one p1? Reported per policy, and among failures. Also failure phases.
[2026-11-27 14:45 UTC] **g237 result (fixed before data): the flow noise does not explain the board's +19 at 30°.**
- Simulated dagger2 at 30° with only the flow-noise stream changed: seed 1 **61.0**, seed 2 **58.0** (seed 0: 60.0).
  - Between-seed SD of the 100-episode rate is 1.5 points (span 3), while the within-cell SD across seeds is 11.8 points: individual episodes are noisy, the 100-episode mean is not.
  - Failure kinds are stable (drops 29-30%).
  - The board's 79.0 stays above every seed (+18.0 [+9, +27], +21.0 [+11, +30]).
- **Board and sim agree on which cells are hard** (cell-level r = 0.78). The board's gain concentrates in tasks 5, 6 and 8 under both scene seeds.
- **Implementation equivalence check (no data needed):**
  - The board's NumPy head, the exact `pi_policy_server.py` code with the exported `t2_ours_dagger2_pi_full.pt`, matches the simulator's torch head to **1.2e-6** on 20 random inputs with shared initial noise.
  - State and action normalisation are identical (0.0); weights are equal; the 40 text embeddings match open_clip RN50 on the task names exactly (0.0); the task-name order is identical.
- **Ruled out:** delay (g235), int8 numerics as emulated (g236), flow-noise realisation (g237), head / normalisation / text implementation (this check).
  - **Left:** the real Hailo HEF output vs. its DFC emulator on rotated frames. This is the only board component not reproduced on GS11.
- **Next (pre-registered now, needs the Pi's Hailo, so it runs after Q-Pi11):** simulated dagger2 at 30° with `--npu 1` through a tunnel to the Pi's `npu_server.py` (real HEF features, torch head on GS11, fixed delay 2), the g228 cells.
  - If it scores ≥ 71: the real chip's numerics differ from the emulator in a way that helps rotated views, and a feature-level HEF-vs-emulator comparison follows.
  - If it scores ≤ 68: the gap comes from the interaction of the board's variable decision delay with the episode, and a timing-replay probe follows.
[2026-11-27 15:10 UTC] **Throughput fix for P-JD / P-PRO.**
- `serve_turbovla2.py` serves one client at a time, and a job holds its connection for all 5 episodes. So 24 slots on 8 servers queue three deep. The g234c smoke job waited 42 min in that queue, and no ghost (control) arm had started.
- **Fix:**
  - 16 extra TurboVLA servers (10040-55) for **g234d**: ours ghost arms → TurboVLA-NPU ghost arms → TurboVLA-NPU Object jump arm, 200 jobs, launched with priority. g234c was stopped (by PID), since g234d covers it.
  - 8 extra servers (10060-67) for **g238b**, the P-PRO TurboVLA arms, 40 jobs.
  - The `rt_run_exp.sh` skip guard now also covers `--initpos` jobs, so the original launchers skip outputs that already exist.
  - `extra_servers_stop.sh` stops the extra servers when both batches are done.
- Rules unchanged. TurboVLA-CPU arms (rule (c) only) stay in g234a's queue.
[2026-11-27 15:14 UTC] **Clue for the student's drop excess (post-hoc analysis, no rule; `baselines/phase_err.py`).**
- Setup: dagger2 against π0.5's labels on held-out dagger_r3 states (Spatial, 10 of 40 files, ~13.7k states), split by grasp phase from the executed gripper command.
- **Gripper error peaks just before the close:** |err| 0.381 with flow-sample spread 0.281. The 4 samples disagree about *when* to close, i.e. a bimodal gripper.
- **During carry** the z error is the largest of any phase (0.175 vs. 0.062 on approach). The student commands *open* where π0.5 keeps closed on **3.5%** of carry steps (early release), and 3.1% the reverse.
- This matches the observed failure kind: drops after lifting are 2× π0.5's at 20 cm/s and dominate under camera rotation.
- dagger3 shows lower numbers (carry early release 1.8%), but r3 is its training data, so that comparison is in-sample and not evidence.
- **Method candidate (for after the window, not queued):** treat the gripper as a discrete latent with its posterior estimated from the flow's own samples, instead of a continuous flow dimension, and distil π0.5's close/hold decision as a classification with label-time consistency.
  - Prior art to check first: discrete gripper heads in ACT / OpenVLA-OFT (continuous L1), hybrid discrete-continuous flow / diffusion policies (e.g. HybridFlow-style), π0-FAST tokenisation.
  - Cheapest test first: re-score with a held-out round and a pre-registered rule on carry-phase early release.
[2026-11-27 15:16 UTC] **Prior-art check for the discrete-gripper candidate (one standard search):**
- Knowledge Insulating VLA (2505.23705): discrete action tokens for the backbone plus a flow expert for continuous actions. The split is backbone vs. expert, not gripper vs. arm.
- DAM-VLA (2603.00926): separate diffusion models for arm and gripper, picked per step by a router. This is the closest prior art for "gripper is different".
- DFM-VLA (2603.26320): fully discrete flow matching over action tokens.
- **Not found:** a flow-matching *edge* policy that distils the teacher's close / hold decision as a calibrated discrete latent, evaluated by carry-phase release errors and drop rates.
- **Required baselines if pursued:** DAM-VLA-style separate gripper head, and the plain continuous flow (ours).
[2026-11-27 15:41 UTC] **Lost-job rerun g239r:** 47 jobs (24 oursSp_gho, 13 oursOb_gho, 8 oursOb_pro8, 2 turbo7Sp_pro8) failed. 45 were CUDA OOM at peak load (GPUs 1-2) and 2 were refused by dead TurboVLA servers 10061 / 10065 (restarted). Rerun unchanged, P 8; the skip guard prevents duplicates.
[2026-11-27 16:11 UTC] **P-JD verdict, Spatial (sudden 6 cm target jump mid-approach; all four arms complete, 200 episodes each, no exclusion):**
- **(a) DiD = (ours 57.5 − 99.0) − (TurboVLA-NPU 59.0 − 88.0) = −41.5 − (−29.0) = −12.5 [−25.5, −1.5] → NOT SUPPORTED.** The point estimate is the *opposite* sign: our success drops more.
  - **Exposure caveat:** the trigger needs the hand within 8 cm before any close. It fires in 99.5% of our episodes (moved 84.5%) but only 87% of TurboVLA's (moved 72%). TurboVLA's untriggered ghost episodes succeed only 66.7% (n 24): those are episodes where it closes early or fails anyway.
  - **Conditional on an actual jump**, recovery is equal: ours 49.7% (n 169) vs. TurboVLA 51.4% (n 144). Recovery is not better for the faster policy.
- **(b) Median RT ours − TurboVLA: −39.5 steps [−181, −22] → SUPPORTED** (ours reacts sooner).
  - **Critique of the metric:** the ghost arms show the RT threshold is also crossed by ordinary motion (ghost medians 50 vs. 137.5; ghost difference −87.5 [−291, 0]), so the raw RT difference partly measures how much each policy moves, not reaction.
  - **Excess over ghost** (P(RT ≤ k) jump − ghost, post hoc): ours +7.9 points by k = 10 steps, then flat (+8.8 at 30); TurboVLA +5.7 at 10, rising to +12.4 at 30. Ours redirects sooner, TurboVLA later, and both end up redirecting a similar share.
- **Information latency** matches the schedule bounds fixed before data exactly: ours 3-10 (median 6), TurboVLA-NPU 8-26 (median 15). The response after the information (RT − IL) is similar: medians 8 vs. 9 steps.
- **Failure kind after a jump:** mostly *after-lift* failures (ours 37.9%, TurboVLA 36.1% of moved episodes), then no-lift 12.4 / 12.5%. Both policies usually find and lift the displaced bowl, then fail to complete the place.
- **Reading (the pre-registered branch "(b) holds, (a) does not"):** faster information does reach our policy sooner (by ~9 steps, as the schedule predicts), but it does not turn into recovery. **The bottleneck after a disturbance is the post-grasp skill on an off-distribution layout, not compute.**
  - This is the second independent result, after P-HD, against "fast beats big" as the lever on LIBERO-scale dynamics.
  - It points the same way as the drop / carry-phase clue (15:14).
- Object verdict waits for TurboVLA's Object arms (jump 10/40, ghost 21/40).
[2026-11-27 16:42 UTC] **P-PRO π0.5 arms starved:** g238's 8 slots were held by TurboVLA lines queued on its 2 serial servers, so only 1 of 40 π0.5 jobs had started. **g238c** runs the other 39 on 8 π0.5 servers (10490-93 + new 10494-97, stopped by g238c_stop.sh), Spatial first. Rules unchanged.
[2026-11-27 16:43 UTC] **P-PRO rule (b) (8 cm target shift at reset; ours and TurboVLA-NPU arms complete; 100 episodes per arm, 20 clusters by design, controls = the g234 ghost arms on the same clusters):**
- **Spatial:** ours 99.0 → 50.0 (−49.0), TurboVLA 86.0 → 51.0 (−35.0), **DiD −14.0 [−36.0, +5.0] → NOT SUPPORTED.**
- **Object:** ours 100.0 → 48.0 (−52.0), TurboVLA 97.0 → 55.0 (−42.0), **DiD −10.0 [−22.0, +2.0] → NOT SUPPORTED.**
- Neither policy is position-robust: an 8 cm shift halves both. Our larger drops partly reflect our near-ceiling controls (99-100 vs. 86-97).
- **Beyond success: memorisation index** (first close nearer the target's *old* position than its new one):
  - **Object:** ours **64.0%** vs. TurboVLA 35.0%, **+29.0 [+17.0, +41.0]** (cluster bootstrap, post hoc).
  - **Spatial:** 57.0 vs. 51.0, +6.0 [−3, +17]. On Spatial the shift can break the instruction's relation, so Spatial is the weaker probe.
  - Among failures, both go to the old place in 60-73% of episodes. Our Object failures add a *place* failure (14% vs. 2%), consistent with a memorised trajectory carried out to the end.
- **Reading:** the distilled student reaches for where the object *used to be* far more often than TurboVLA. That is direct evidence of layout memorisation from a 1,693-demo + DAgger training set, and it is the same weakness LIBERO-PRO reports for VLAs.
  - **Rule (a)** (student vs. its teacher π0.5) decides whether distillation *adds* to this; it waits for the π0.5 arms (g238c).
- **Method implication (candidate, not queued):** DAgger with layout-randomised resets. The same mechanism that fixed the viewpoint (P-VP1: on-policy states under the perturbation, labelled by a robust teacher) applies to positions, *if* π0.5 itself is position-robust. Rule (a) measures exactly that.
[2026-11-27 16:46 UTC] **P-JD verdict, Object (all four arms complete, 200 episodes each, no exclusion):**
- **(a) DiD = (ours 62.0 − 99.0) − (TurboVLA-NPU 59.0 − 96.0) = +0.0 [−9.5, +9.0] → NOT SUPPORTED.** On Object the exposure is equal (trigger and jump in 100% of episodes for both), so this is the clean version: **the jump costs both policies exactly 37 points.**
- **(b) Median RT ours − TurboVLA: −23.5 [−81.5, +1.0] → NOT SUPPORTED** (CI touches 0).
  - The excess over ghost is only +0.5 to +3.0 points at k = 10-30 for both: on Object the 3 cm-along-the-jump criterion rarely marks a redirect.
  - Information latency again equals the schedule bounds (ours 3-10, median 6; TurboVLA 8-26, median 10).
- **Failure kind after a jump:** after-lift failures 24.5% vs. 22.0%, no-lift 13.5% vs. 19.0%.
- **P-JD overall:** the faster policy gets the new information sooner, exactly as its schedule predicts, but **its recovery from a sudden displacement equals TurboVLA's at 0.34 s on both suites** (Spatial 49.7 vs. 51.4 given a jump; Object −37 vs. −37).
  - The limit is the post-disturbance manipulation skill (re-grasp, then place with a changed layout), shared by both compact policies. This adds to the P-PRO evidence of layout memorisation.
- **TurboVLA-CPU (rule (c), d24)** arms continue in g234a, and π0.5 ghost arms in g234b; they are reported when complete.
[2026-11-27 17:05 UTC] **Q-Pi11 verdict, Spatial (real Pi 5 + Hailo-8L, hardware-in-the-loop, belt 20 cm/s with flips every 0.25 s; 100 episodes, scene seeds 5000 / 6000, no exclusion):**
- **(a) Board 62.0 vs. simulated 58.0 on the same 20 clusters: +4.0 [−2.0, +10.0], within 10 → SUPPORTED.** The registered all-cell sim value was 56.5; on the board's cells the sim arm is 58.0.
- **(b) reported:** board at 20 cm/s τ 0.25 = 62.0 vs. board at 10 cm/s (Q-Pi1, g219p, same clusters) = 58.0, +4.0 [−5.0, +13.0]. **On the board the harder dynamics cost nothing measurable**, while simulation lost 7 points (63.5 → 56.5, all cells).
- **Beyond success:**
  - Board failures are after-lift failures (37.0%; no-lift 1.0%) vs. sim 42.0% / 1.5%.
  - Median steps to success 106 in both.
  - Board decision delays: median 1 step, **38.2% two-step** (vs. 18-26% in earlier board runs). GS11 was heavily loaded (≈ 80 sim jobs + 40 servers), so frames reached the Pi later. The board result holds even under a worse delay profile than simulation's fixed d2.
- **Pattern:** for the second time (Q-Pi10: +19 at 30°), the board is at or above simulation on a harder condition. The causal split of Q-Pi10 has so far ruled out delay, emulated int8, flow noise and the head implementation. The real-HEF test is next.
- Object (Q-Pi11b) running on the board.
[2026-11-27 17:06 UTC] **P-PRO rule (a), Spatial (π0.5 arms complete; 100 episodes per arm, 20 clusters by design, controls = g234 ghost arms):**
- **DiD = (ours 50.0 − 99.0) − (π0.5 65.0 − 98.0) = −49.0 − (−33.0) = −16.0 [−28.0, −6.0] → SUPPORTED: the distilled student memorises layouts more than its teacher.**
- **Beyond success:**
  - Memorisation index (first close nearer the old position): ours 57.0% vs. π0.5 46.0%, **+11.0 [+1.0, +22.0]** (post hoc).
  - Failure kinds: ours misses (no_close 22% vs. 10%) and drops (19% vs. 9%); π0.5 fails more by closing without lifting (15% vs. 9%).
  - π0.5 reaches the moved bowl but still loses a third of its success.
- **Implication for the layout-randomised DAgger candidate:** π0.5 at 65% under the shift is a weaker labeller than for viewpoint (96% at 30°). Labels at shifted layouts would be wrong in about a third of the states it fails on, so the first test must measure label quality (teacher success from the student's states) before any training.
- Object rule (a) waits for π0.5's Object arm (g238c).
[2026-11-27 17:10 UTC] **P-JD rule (c), ours vs. π0.5 (zero latency, sync E5), all arms complete (200 episodes each):**
- **Spatial:** ours 99.0 → 57.5 (−41.5), π0.5 98.5 → 67.0 (−31.5), DiD **−10.0 [−17.0, −3.5]**.
- **Object:** ours 99.0 → 62.0 (−37.0), π0.5 97.0 → 84.0 (−13.0), DiD **−24.0 [−32.5, −15.5]**.
- π0.5's information latency is 1-5 steps (median 3, the schedule bound) vs. ours 3-10 (median 6).
- **Mechanism reading:** ours vs. TurboVLA-NPU differ by ~4-9 steps of information latency and recover equally. A further ~3 steps between ours and π0.5 cannot plausibly buy 24 points. **So π0.5's better recovery is skill, not speed.** This is the first test in this project where the big model's advantage is large *and* clearly not latency.
- **Method candidate (pre-registered rule, for after the window; not launched):** *disturbance DAgger*. The student drives with `--jump 6,8` and π0.5 labels the post-jump states (it recovers 84% on Object / 67% on Spatial, so its labels at those states are mostly good). Compared at equal labels against a clean DAgger round. Rule: jump-arm success CI > 0, no-harm on ghost ≥ 95.
  - Differs from RMD (g151, equivalent to DAgger r1): RMD labelled *static counterfactual* ±2 cm shifts before the lift; this labels the *on-policy recovery states after a real disturbance*.
  - Prior art to beat or cite: OGPO / LIBERO-ReAct (2610.12914, recoverability via offline goal-conditioned RL) and AsyncMixVLA (2611.28585, switching to a big policy). Ours keeps the big model out of the loop at deployment.
[2026-11-27 17:40 UTC] **P-PRO rule (a), Object (π0.5 arm complete; 100 episodes per arm, 20 clusters):**
- **DiD = (ours 48.0 − 100.0) − (π0.5 78.0 − 96.0) = −52.0 − (−18.0) = −34.0 [−46.0, −21.0] → SUPPORTED** (Spatial −16.0 [−28, −6] also SUPPORTED). **On both suites the distilled student memorises layouts more than its teacher.**
- **Memorisation index:**
  - π0.5's first close is nearer the old position in only **6.0%** of episodes; ours 64.0%, TurboVLA 35.0%.
  - Median hand distance at the first close: π0.5 2.2 cm from the new position (7.1 cm from the old one), ours 5.4 / 4.3 cm.
- π0.5's failures are mostly *place* (11%), with no misses; ours miss and fail to lift (no_close 10%, no_lift 23%).
- **Implication:** on Object π0.5 is a good position-robust labeller (78% with a moved target, finds the new position 94% of the time). **Layout-randomised DAgger (the viewpoint recipe applied to positions) is well-founded for Object.** On Spatial (π0.5 65%) the label quality must be checked first.
- Cleanup: π0.5 servers 10480-87 stopped (g234b done); 10490-97 and TurboVLA 10030-31 stopped by g238_stop2 at 17:13.
[2026-11-27 18:22 UTC] **Q-Pi11 verdict, Object (real Pi 5 + Hailo-8L, belt 20 cm/s with flips every 0.25 s; 100 episodes, scene seeds 5000 / 6000, no exclusion):**
- **(a) Board 76.0 vs. simulated 71.0 on the same 20 clusters: +5.0 [−4.0, +15.0], within 10 → SUPPORTED** (Spatial: +4.0, also SUPPORTED).
- **(b) reported:** board at 20 cm/s τ 0.25 = 76.0 vs. board at 10 cm/s (Q-Pi2, g167, same clusters) = 83.0, −7.0 [−18.0, +4.0].
- **Beyond success:**
  - Board failures: no-lift 16.0%, after-lift 8.0% (sim 15.0 / 14.0). Median steps to success 148 in both.
  - Two-step decisions 17.2%, back to the normal board level once GS11 load fell.
- **Q-Pi11 overall:** at the hardest belt setting, the on-board policy matches or beats simulation on both suites (+4 / +5), the third such board result after Q-Pi10.
- Cleanup: the g233 chain stopped the Pi servers and the tunnel (verified: no hailo-venv python on the Pi, no local tunnel); my four Q-Pi10/11 server logs on the Pi removed.
[2026-11-27 18:42 UTC] **g234e:** 14 TurboVLA-CPU Object ghost jobs were lost when the g234 TurboVLA servers hit their 6 h timers (18:39). They are rerun unchanged on fresh servers (2 h timers), which are stopped at the end.
[2026-11-27 19:06 UTC] **User: "so what? why dont you do anything? what should you do considering our project?" → two launches, both aimed at what the window's tests found.**

**P-LR: layout-randomised DAgger on Object (rules fixed before data).**
- **Why:** P-PRO showed that the on-board student memorises layouts far more than π0.5 (Object DiD −34; first grasp at the old position 64% vs. 6%). π0.5 is a good position-robust labeller on Object (78% with a moved target). Viewpoint-randomised DAgger already fixed the analogous viewpoint gap (board +15). This tests whether the same mechanism (on-policy states under the perturbation, labelled by a teacher that is robust to it) transfers to object layout.
  - Prior art: LIBERO-PRO / LIBERO-Plus diagnose the weakness, but neither repairs it by distillation into an edge policy. MimicGen-style object-pose augmentation edits demos offline and has no teacher labels at the shifted on-policy states.
- **Collection (g240c, 80 jobs):** the dagger2 Object head drives on the r2 protocol (vset 0 / 5 / 10, belt rand, init0 20, 10 episodes per job), seeds 19000-22000 (fresh), labels from 8 π0.5 servers 10500-07.
  - **(A)** `dagger_objlr1`: target shifted at every reset by U[0, 8] cm (`--initpos rand8`, new; fixed shifts reproduce g238 exactly; g69 replay 282 / 280);
  - **(B)** `dagger_obj3`: identical but unshifted. This is the equal-data control.
- **Training:** obj r1 + r2 + (A) → `t2_obj_dagger3lr.pt`; obj r1 + r2 + (B) → `t2_obj_dagger3.pt` (same recipe as `t2_obj_dagger2`).
- **Eval (g240, 160 jobs):** both heads on
  - (i) the P-PRO cells with an 8 cm shift;
  - (ii) the same cells unshifted;
  - (iii) Object 10 cm/s (the g162 cells).
- **Rules:**
  - **(a)** lr − d3 at the 8 cm shift, CI > 0 → layout-randomised DAgger repairs layout memorisation;
  - **(b)** no-harm: lr − d3 at 10 cm/s, CI lower bound > −5;
  - **(c)** reported: memorisation index (target ≤ π0.5's 6%) and failure phases.
- **If (a) holds**, the head goes to the board (Pi, `--policy pi`) on the same cells.

**Q-Pi12: real Hailo HEF in the simulator loop** (the last untested cause of the board's +19 at 30°; rule fixed at 14:45):
- Simulated dagger2 at 30° with `--npu 1` through an SSH tunnel to the Pi's `npu_server.py` (real HEF features, torch head on GS11, fixed delay 2), the g228 cells, 20 jobs.
- ≥ 71 → chip numerics differ from the emulator; ≤ 68 → timing-replay probe next.
[2026-11-27 19:15 UTC] **User: "keep the goal considering our project." → P-DD: disturbance DAgger on Object (rules fixed before data), sharing P-LR's equal-data control.**
- **Why:** in P-JD, π0.5 loses 13 points to a sudden 6 cm jump on Object, ours loses 37. The information-latency analysis showed the gap is skill, not speed. π0.5 recovers 84% of jumped episodes, so its labels at post-jump states are mostly good.
  - Differs from RMD (g151, tie with DAgger r1): RMD labelled frozen ±2 cm counterfactuals before the lift. P-DD labels the student's *own recovery states after a real disturbance*.
  - Prior art: OGPO / LIBERO-ReAct (recoverability via offline goal-conditioned RL); AsyncMixVLA (switch to a big policy at runtime). Ours keeps the big model out of the deployed loop.
- **Collection (g242c, 40 jobs):** exactly the P-LR protocol and seeds (19000-22000, vset 0 / 5 / 10, the dagger2 Object driver) with `--jump 6,8` → `dagger_objjd1`. π0.5 servers 10510-17. The control is P-LR's clean round `dagger_obj3` (same seeds and protocol), so all three round-3 arms have equal data.
- **Training:** obj r1 + r2 + jd1 → `t2_obj_dagger3jd.pt`.
- **Eval (g242, 200 jobs):**
  - jd and d3 on the P-JD Object cells (jump and ghost, 200 episodes each);
  - jd at 10 cm/s on the g162 cells (d3's arm comes from g240).
- **Rules:**
  - **(a)** (jd_jmp − jd_gho) − (d3_jmp − d3_gho), CI > 0 → disturbance DAgger reduces the jump cost;
  - **(b)** no-harm: jd − d3 at 10 cm/s, CI lower bound > −5;
  - **(c)** reported: P-JD reaction excess over ghost, failure phases, and jd vs. π0.5's jump cost (−13).
[2026-11-27 19:31 UTC] **OOM on GPU 1 (16 π0.5 servers + ~50 sim jobs):**
- Losses: 7 of 20 Q-Pi12 jobs, 12 collection jobs, and π0.5 servers 10511 / 10513 / 10515 at load.
- **Fixes:**
  - The P-LR and P-DD chains are replaced by `g240_chain2.sh` / `g242_chain2.sh`. They rerun missing collection jobs (up to 3 passes, remapped onto live π0.5 servers by `rerun_missing2.py`) *before* training, so the three round-3 arms keep equal data. Missing eval jobs are rerun the same way.
  - The 7 Q-Pi12 jobs are rerun on GPU 0 with 2 slots (`g241r_chain.sh`, own Pi npu_server and tunnel, stopped at the end).
- **Q-Pi12 partial (13 / 20 clusters, no verdict):** real HEF 61.5 vs. float sim 58.5 on the same clusters (+3.1 [−13.8, +20]); board 80.0 on those clusters. It points to "the chip is not the cause", but the rule waits for all 20.
[2026-11-27 20:08 UTC] **Q-Pi12 verdict (real Hailo HEF features in the simulator loop, torch head, delay 2, dagger2 at 30°; complete, 100 episodes):**
- **Real HEF in sim 62.0** vs. float sim 60.0 (+2.0 [−12, +15]); **≤ 68 → the chip's numerics do not explain the board's +17-19.** The board stays +17.0 [+3, +31] above.
- Failure kinds are unchanged: drops 24%, misses 11%.
- **Ruled out:** delay (fixed 1 or 2), int8 (emulated and real chip), flow-noise seed, and the head / normalisation / text implementation.
- **What remains is the board's *software path* as a whole** (`--policy pi --dauto 1`: Pi server process, its frame decoding, its once-per-session NumPy noise stream, measured variable delays).
- **Q-Pi13 (pre-registered now):** run the exact board software path on GS11. `pi_policy_server.py` (unchanged code, path-adapted) with the Hailo-emulator encoder behind it, harness `--policy pi --dauto 1` (new env `PI_PORT`, comma list picked by pid; default 9912 unchanged), the g228 / g232 cells at 30°.
  - If ≥ 71: the software path reproduces the board, so a code-path difference between `--policy pi` and `--policy sp` causes the gap, and it is found by bisecting the two.
  - If ≤ 68: the board's advantage needs the real hardware's timing; a delay-sequence replay follows.
[2026-11-27 20:40 UTC] **Q-Pi13 relaunched.** The first launch stalled. Jobs picked servers by pid, two collided on the same single-client server, and the NumPy head ran with uncapped BLAS threads (~3 CPU-h in 28 min). Now there is one server per job stream (4 × 5 jobs, serial) with BLAS threads capped at 4, as on the Pi's 4 cores. The first episode completed (delays 1-2 steps, like the board). Rule unchanged.
[2026-11-27 21:11 UTC] **Q-Pi13 result (board software path on GS11; complete, 100 episodes):**
- **69.0**, inside neither registered band (≥ 71 / ≤ 68) → **INCONCLUSIVE by the rule.**
  - vs. sp-path sim 60.0: +9.0 [−3, +21];
  - vs. board 79.0: +10.0 [+2, +19].
  - So the software path reproduces about half the gap.
- **Beyond success:** misses fall to 3% (sp-path sim 11-13%); drops are unchanged (24%).
- **Delay profile differs:** 45.9% two-step decisions on this GS11 path (emulator + load) vs. 25.2% on the board; fixed-delay sim is 0% (d1: 62.0) or 100% (d2: 60.0).
  - Pattern across arms: fixed delays 60-62, jittered delays 69 (46%) and 79 (25%). **Delay *jitter*, not its mean, is the candidate.**
- **Q-Pi14 (pre-registered now):** sp path (torch head, float encoder) with `--dauto 1 --dd_mix p` (new: each decision's delay is 2 with probability p, else 1, seeded; g69 replay 282 / 280), p ∈ {0.25, 0.46}, the g228 cells at 30°, 40 jobs.
  - If p = 0.25 reaches ≥ 71: **scheduling jitter explains the board's advantage**, and fixed-delay simulation understates robustness under rotation. Then every fixed-delay simulated number in PI_RESULTS needs a jitter caveat, and jitter becomes a method candidate (randomised replanning phase).
  - If ≤ 68: the remaining pi-path difference (the server's per-session NumPy noise stream) is tested next.
[2026-11-27 21:41 UTC] **Q-Pi14 verdict (delay jitter in the sp path at 30°, 100 episodes per arm):**
- p = 0.25: **63.0** (+3.0 [−8, +13] vs. fixed d2); p = 0.46: **64.0** (+4.0 [−6, +14]). Both ≤ 68 → **jitter does not explain the board's advantage.** The board stays +15 to +16 above.
- Failure kinds are unchanged: drops 23-25%, misses 8-11%.
- **Where the 30° board-sim gap stands after six probes:**

| Probe | Score at 30° | vs. sim 60 |
|---|---|---|
| sim, delay 1 | 62 | +2 |
| sim, int8 emulator | 60 | 0 |
| sim, flow-noise seeds | 58-61 | −2 to +1 |
| sim, real HEF | 62 | +2 |
| sim, delay jitter | 63-64 | +3 / +4 |
| board software path on GS11 | 69 | +9 (n.s.) |
| **real board** | **79** | **+19 [+9, +30]** |

- No single component explains the gap. The board path reproduces about half, and its distinct feature is that misses are almost gone (3% vs. 8-13%).
- **Decision (constructive, not a stop rule):** the diagnostic is parked here. Its practical conclusion is that **simulation is conservative for the on-board policy under camera rotation**: the board did as well or better on every board-vs-sim check this week (0-8 straight-on, +19 at 30°, +4 / +5 at 20 cm/s). PI_RESULTS says so.
- GPU time goes to the method tests (P-LR eval, P-DD).
- If the gap matters later, the next split is the pi path with the emulator in float mode (`hailo_emu_server.py PORT HAR native`) vs. int8 mode. It is cheap and isolates int8 × pi-path interactions.
[2026-11-27 21:41 UTC] **Q-Pi15 launched (the P-JD board follow-up pre-registered at 12:39, renamed because Q-Pi12 went to the HEF probe):**
- Our Spatial dagger2 head on the real Pi (`--policy pi --dauto 1`), `--jump 6,8` and ghost, the g234 cells with scene seeds 5000 / 6000 (100 episodes per arm), jump and ghost jobs interleaved. Own Pi servers / tunnel, stopped at the end.
- **Rule (as registered):** board jump cost (jmp − gho) within 10 points of the simulated jump cost on the same clusters.
- **Beyond success:** information latency on the board (measured delays) vs. the schedule bound, reaction excess over ghost, failure phases.
[2026-11-27 22:08 UTC] **P-LR rule (b) (complete arms, Object 10 cm/s, 200 episodes each): dagger3lr 86.5 vs. dagger3 85.5, +1.0 [−2.5, +4.5]; lower bound > −5 → SUPPORTED (no harm).** dagger3 vs. dagger2 at 10 cm/s: +0.5 [−3, +4].
- **Descriptive, complete lr arms (rule (a) waits for d3_pro8, 10 / 20):**
  - With the target shifted 8 cm, dagger3lr scores **76.0** (dagger2 48.0; π0.5 78.0); unshifted 100.0.
  - **Memorisation index 23.0%** (dagger2 64.0%, π0.5 6.0%). At the first close the hand is 2.8 cm from the new position (dagger2 5.4).
  - Failures moved from misses / no-lift (dagger2 no_close 10%, no_lift 23%) to *place* (15%; no_close 0%, no_lift 5%), the same failure profile as π0.5 (place 11%).
[2026-11-27 22:16 UTC] **P-LR verdict (complete; Object; 8 cm target shift at reset; 100 episodes per arm; equal-data control = clean round 3):**
- **(a) dagger3lr 76.0 vs. dagger3 46.0: +30.0 [+15.0, +43.0] → SUPPORTED. Layout-randomised DAgger repairs layout memorisation.**
  - The extra clean round alone adds nothing (dagger3 46.0 ≈ dagger2 48.0).
  - The lr head **matches its teacher**: vs. π0.5 at the same shift (78.0), −2.0 [−14, +11].
- **(b) no harm:** 10 cm/s +1.0 [−2.5, +4.5]; unshifted 100.0 vs. 100.0.
- **Beyond success:**
  - Memorisation index 64.0% → **23.0%** (π0.5 6.0%). Hand at the first close 2.8 cm from the new position (dagger3 5.4).
  - Failures change kind: dagger3 fails by not lifting (30%) and dropping (12%); dagger3lr fails at the *place* stage (15%; no-lift 5%, drop 4%, no misses), the profile of π0.5.
  - The remaining failures are no longer about *where* the object is.
- **Novelty framing:** LIBERO-PRO / LIBERO-Plus report that VLAs memorise layouts. Here a 21M on-board student distilled with on-policy, layout-randomised teacher labels closes the gap to its 3.6B teacher at equal data, while a clean extra round does not. Same mechanism as the viewpoint result (P-VP1), now for object position.
- **Q-Pi16 (pre-registered now; starts after Q-Pi15 on the board):** dagger3lr and dagger2 Object heads on the real Pi (`--policy pi --dauto 1`), 8 cm shift, the same 20 clusters, traced. `t2_obj_dagger3lr_pi_full.pt` exported in the board format and copied to the Pi.
  - **Rules:** (a) board lr − board dagger2, CI > 0; (b) board lr within 10 points of sim (76.0).
[2026-11-27 22:17 UTC] **P-LR-Sp: layout-randomised DAgger on Spatial (rules fixed before data).** This is the second suite for the P-LR result, with the harder labeller case.
- **Why Spatial is harder:** π0.5 itself scores only 65% at an 8 cm shift on Spatial (78% on Object), and moving the bowl can break the instruction's relation. Prediction: a smaller gain than Object's +30.
- **Collection (g247c, 40 jobs):** the Spatial round-3 protocol (g143: dagger2 driver, seeds 19000-22000, vset 0 / 5 / 10, init0 20) with `--initpos rand8` → `dagger_lrsp1`. π0.5 servers 10520-27.
- **Training:**
  - r1 + r2 + lrsp1 → `t2_ours_dagger3lr.pt`;
  - equal-data clean control r1 + r2 + r3 → `t2_ours_dagger3r.pt`, retrained now with the same code (the old dagger3 dates from 2026-11-23).
- **Eval (g247, 160 jobs):** the P-PRO Spatial cells at 8 cm and unshifted, and Spatial 10 cm/s (the g141 cells).
- **Rules:**
  - **(a)** lr − d3r at 8 cm, CI > 0;
  - **(b)** no-harm at 10 cm/s, CI lower bound > −5;
  - **(c)** reported: memorisation index (dagger2 57%, π0.5 46%), failure phases, and lr vs. π0.5 (65.0).
[2026-11-27 22:38 UTC] **P-DD rule (b) (complete arms, Object 10 cm/s, 200 episodes each): dagger3jd 81.5 vs. dagger3 85.5, −4.0 [−7.5, −0.5]; the lower bound is below −5 → NOT SUPPORTED. Disturbance DAgger costs some belt performance.**
- The cost is spread: no-lift 10.0 vs. 8.0%, after-lift 8.5 vs. 6.5%; median steps to success 145 vs. 143.
- **Descriptive, complete jump arms (rule (a) waits for d3 ghost, 26 / 40):**
  - Under the 6 cm jump, dagger3jd scores **89.5** vs. dagger3 70.5 (+19.0 [+11.0, +27.5]); ghost 100.0.
  - It is **above its teacher π0.5 (84.0): +5.5 [+0.5, +10.0]**.
  - The equal-data clean round also helps under the jump (dagger2 62.0 → dagger3 70.5).
  - Failures under the jump: no misses, no-lift 2.0% (dagger3 11.5%), drops 6.0%, place 2.5% (dagger3 8.5%).
- **Reading so far:** labelling the student's own post-disturbance states transfers recovery beyond the teacher's level, at a cost of ~4 points on the nominal belt. The trade-off suggests that **mixing** (jump episodes in a fraction of the round, as P-LR randomised the shift magnitude from 0) is the next arm, rather than all-jump collection.
[2026-11-27 22:40 UTC] **P-DD-mix (rules fixed before data):** the P-DD round with real jumps in a seeded 50% of episodes (`--jump_frac 0.5`, new; g69 replay 282 / 280), the rest ghosts. Same seeds and protocol → `dagger_objjdm1` → `t2_obj_dagger3jdm.pt` (r1 + r2 + jdm1). Equal data vs. dagger3 and dagger3jd.
- **Why:** full-jump DAgger gave +19 under jumps but −4.0 [−7.5, −0.5] on the nominal belt. Mixing perturbed and clean on-policy states is the principled middle: the round then covers both state distributions.
- **Eval (g248, 120 jobs):** the P-JD Object jump / ghost cells and 10 cm/s.
- **Rules:**
  - **(a)** jdm jump-cost DiD vs. d3, CI > 0;
  - **(b)** no-harm at 10 cm/s vs. d3, lower bound > −5;
  - **(c)** reported: jdm vs. jd under the jump (does halving the perturbed data keep the recovery?).
- 4 π0.5 servers 10530-33 (GPU memory: P-LR-Sp holds 8).
[2026-11-27 22:42 UTC] **P-DD rule (a) (complete, 200 episodes per arm, P-JD Object cells): jump cost dagger3jd −10.5 (100.0 → 89.5) vs. dagger3 −29.5 (100.0 → 70.5), DiD +19.0 [+11.0, +27.5] → SUPPORTED.**
- **Overall:** (a) ✓, (b) ✗ (belt −4.0 [−7.5, −0.5]). Disturbance DAgger works for recovery but is not free; P-DD-mix (running) tests the 50% mix.
- **Beyond success:**
  - Reaction excess over ghost (P(RT ≤ k) jump − ghost) is small for all heads (jd +2 / +4 / +5.5; d3 +3 / +3 / +1.5; π0.5 +6 / +4.5 / +6.5 at k = 10 / 20 / 30). On Object, the 3 cm redirect criterion does not separate them.
  - The gain shows in the *post-grasp* phases: after-lift failures 9.0% (d3 20.5%, π0.5 11.0%) and no-lift 1.5% (d3 9.0%, π0.5 5.0%).
  - So what transfers is completing the grasp-and-place on a displaced object, not a faster redirect.
[2026-11-27 22:42 UTC] **Prior-art check for "on-policy perturbation DAgger from a VLA teacher into an on-board student" (one standard search):**
- RPD (VLA → RL student) and VLA-OPD (on-policy VLA distillation, 2603.26666): distillation into smaller policies, but not under perturbations or with perturbation-targeted states.
- HERMES (2508.20085): viewpoint / geometry randomisation for sim-to-real; no VLA teacher.
- GS-VLA (2608.19066): viewpoint canonicalisation for frozen VLAs; a perception fix, not distillation.
- LIBERO-PRO (2510.03827) and the camera-pose study: diagnosis only.
- A Stanford CS224R student report: filtered DAgger with a privileged-state teacher and 5 cm randomisation (not peer-reviewed).
- **Not found:**
  - a VLA teacher labelling an edge student's on-policy states under viewpoint / layout / disturbance perturbations;
  - the equal-data control (the clean extra round), which shows the gain is the perturbation, not the data;
  - a student exceeding its VLA teacher on disturbance recovery (89.5 vs. 84.0).
- **Baselines to add before a write-up:**
  - VLA-OPD-style on-policy distillation without perturbations (≈ our clean round, already measured);
  - a perception-side fix such as GS-VLA-style canonicalisation for viewpoint.
[2026-11-28 00:38 UTC] **P-LR-Sp rule (b) (complete, Spatial 10 cm/s, 200 episodes each): lr 65.5 vs. retrained clean control d3r 61.0, +4.5 [−0.5, +9.5] → SUPPORTED (no harm).** d3r vs. the original dagger2: −2.5 [−8.5, +3.0].
- **Descriptive, complete lr arms (rule (a) waits for d3r_pro8, 13 / 20):** at the 8 cm shift lr scores **50.0**, the same as dagger2 (50.0); unshifted 98.0.
  - **Memorisation index unchanged:** 57.0% (dagger2 57.0%; π0.5 46.0%).
  - Failure kinds: no_close 17%, no_lift 12%, drops 20% (dagger2 22 / 9 / 19).
- **Mechanism check (first-close nearest object):** the hand closes nearest the *target* in 81-85% of episodes for every head, shifted or not; the other identical bowl ≤ 2%. So Spatial's layout failures are not distractor confusion: the hand finds the bowl, the grasp then fails.
- **Reading (boundary condition, to be confirmed by rule (a)):** perturbation DAgger transfers robustness **only as far as the teacher has it**.
  - Successes so far, all with a robust teacher: viewpoint (π0.5 96% at 30°), Object layout (78%, memorisation 6%), disturbance (84%).
  - On Spatial layout, π0.5 itself scores only 65% with a 46% memorisation index, so it has little position-robust behaviour to label.
  - This is a predictive rule for when the method works: **the teacher's own success under the perturbation, measured before collection.**
[2026-11-28 01:08 UTC] **P-LR-Sp rule (a): lr 50.0 vs. d3r 48.0 at 8 cm, +2.0 [−7.0, +11.0] → NOT SUPPORTED.** Layout-randomised DAgger does not help on Spatial.
- Memorisation index: lr 57% / d3r 59% / π0.5 46%. Unshifted: 98 vs. 99.
- The boundary condition (00:38) is confirmed for this case: π0.5 is not position-robust on Spatial, so its labels carry no robust behaviour.

**P-DD-mix rule (a): jump cost jdm −21.5 vs. d3 −29.5, DiD +8.0 [+1.5, +14.0] → SUPPORTED.**
- Under the jump, jdm 78.5 vs. the full-jump jd 89.5 (−11.0 [−17.5, −5.0]). **Halving the perturbed episodes roughly halves the recovery gain** (+8 vs. +19): a dose-response, consistent with the gain coming from the labelled post-jump states.
- Failures: no misses; no_lift 6%, drops 9.5%, place 6%.
- Rule (b) (belt no-harm) waits for jdm 10 cm/s (14 / 40).

**P-TR (pre-registered now): does the teacher's own robustness *predict* when perturbation DAgger works?** This is a prospective test of the 00:38 boundary condition on two new suites.
- **Stage 1 screen (g249, 160 jobs):** π0.5 and our dagger2 heads on **Goal** and **LIBERO-10**, target shifted 8 cm at reset and unshifted, scene seeds 5000 / 6000 (100 episodes per arm), traced. 8 π0.5 servers 10540-47.
- **Prediction rule, fixed before data:** P-LR is predicted to help on a suite iff
  - (i) π0.5's memorisation index ≤ 20%, and
  - (ii) π0.5's success at 8 cm exceeds the student's by ≥ 15 points.
  - (Object met both: 6% and +30; Spatial met neither: 46% and +15 with memorisation high.)
- **Stage 2 (pre-registered conditional):** P-LR (same protocol) is run on the suite the rule predicts to work and on one it predicts not to. The prediction is scored by whether lr − d3 at 8 cm has CI > 0 where predicted and CI ∋ 0 where not.
[2026-11-28 01:19 UTC] **P-DD-mix rule (b) (complete, Object 10 cm/s, 200 episodes each): jdm 83.5 vs. d3 85.5, −2.0 [−5.5, +1.5]; the lower bound is just below −5 → NOT SUPPORTED (by 0.5 point).** jdm vs. full-jump jd at 10 cm/s: +2.0 [−1.5, +5.5].
- **Both the gain and the cost scale with the share of jump episodes:**

| Share of jump episodes | Jump-cost reduction vs. d3 (DiD) | Belt change vs. d3 |
|---|---|---|
| 0% (d3) | 0 | 0 |
| 50% (jdm) | +8.0 | −2.0 |
| 100% (jd) | +19.0 | −4.0 |

- So mixing moves along a trade-off line (about 4-5 points of jump recovery per belt point) but does not escape it.
- **Constructive reading:** the belt cost is not "too little clean data" (the 50% arm has more clean states and still pays half). It is more likely interference: the same states labelled for jump recovery shift the policy's behaviour near the grasp on an undisturbed belt.
- **Next principled candidate (proposal, not queued):** condition on the perturbation instead of mixing it. Recovery labels are applied only to states *after* a detected discontinuity (a visible object jump between consecutive frames), e.g. a one-bit "disturbance seen" input. The nominal belt behaviour then has no reason to change.
- Prior art to check: mode-conditioned / context-conditioned imitation (e.g. task-phase conditioning), recovery policies switched by anomaly detection (AsyncMixVLA switches whole policies).
[2026-11-28 01:35 UTC] **Q-Pi15 verdict (P-JD on the real Pi 5 + Hailo-8L, Spatial dagger2, 6 cm jump at 8 cm vs. ghost; 100 episodes per arm, scene seeds 5000 / 6000, no exclusion):**
- **Board jump cost −44.0 (100.0 → 56.0) vs. simulated −43.0 (99.0 → 56.0) on the same clusters: DiD −1.0 [−9.0, +6.0], within 10 → SUPPORTED.** The sudden-displacement result holds on the hardware.
- **Beyond success:**
  - **Board information latency** median 6 steps (range 2-10), the schedule bound with the measured 1-2 step delays (sim: 3-10, median 6).
  - Recovery given a jump: board 48.8% vs. sim 47.6%.
  - Reaction excess over ghost: board +7.5 / +13.2 / +11.6 vs. sim +7.6 / +9.4 / +9.8 at k = 10 / 20 / 30.
  - Failures: after-lift 34%, no-lift 10%.
- Cleanup: the Q-Pi15 chain stopped the Pi servers and the tunnel and removed its logs. Q-Pi16 (layout-randomised head on the board) is next in the queue.
[2026-11-28 01:37 UTC] **Prior-art check for disturbance-conditioned recovery (the 01:19 proposal):**
- Rewind-IL (2604.16683): runtime failure detection from inter-chunk action disagreement (TIDE) plus respawning. It is training-free and does not condition the policy.
- Phase-conditioned IL with failure recovery (2605.09410): a phase token resolves state aliasing for deformable objects.
- Anomaly detection + recovery policies (2510.23121; Rojas 2017-18): separate recovery policies switched on detection.
- Object-centric keypoint inverse policy (2411.03294): a separate OOD recovery policy, which needs object models.
- **Not found:** one on-board student conditioned on a detected-disturbance bit, distilled from a VLA teacher's recovery labels, and tested for *no nominal regression*.
- **The design choice the prior art suggests:** detect the disturbance from the policy's own signal, as TIDE-style chunk disagreement does. Our flow head already gives two such signals for free: plan-to-plan disagreement and sample spread. This avoids a privileged object-tracking flag, which would not exist on the board.
- **Proposal (not queued):** P-DC. `--jump` collection with a 1-bit input = (TIDE-style disagreement above its 99th percentile on clean episodes), ON for recovery labels only. Compare with jd / jdm on the jump cost and belt no-harm.
[2026-11-28 01:38 UTC] **Harness fix:** with `--trace 1` on LIBERO-Goal, the end-of-episode 'poi' record looked up fixture regions (e.g. wooden_cabinet_1_top_side) that have no body, which raised KeyError: 56 g249 Goal jobs were lost. Regions are now skipped (record-only change; dynamics untouched). The g249 chain's rerun passes pick the lost jobs up.
[2026-11-28 02:08 UTC] **P-TR stage 1, LIBERO-10 (complete arms, 100 episodes each):**
- π0.5 at 8 cm: 73.0 (unshifted 92.0); ours dagger2: 47.0 (unshifted 93.0).
- **Gap +26.0 [+14, +38]** → (ii) met.
- **π0.5 memorisation index 27.3%** (ours 41.0%) → (i) ≤ 20% NOT met.
- **Prediction (by the fixed rule): P-LR is NOT predicted to help on LIBERO-10.**
- Beyond success: our failures are no_close 18%, no_lift 23%; π0.5's are no_close 10%, no_lift 7%.

**P-TR stage 2, LIBERO-10 arm launched (P-LR-L10, g250):**
- **Collection:** the L10 round-2 protocol (g215r2: driver t2_l10_dagger2, vset 0 / 5 / 10, init0 20), fresh seeds 121000-124000. Two arms: (A) `--initpos rand8` → `dagger_l10_lr3`; (B) clean → `dagger_l10_3` (equal data). π0.5 servers 10550-57.
- **Training:** r1 + r2 + A → `t2_l10_dagger3lr.pt`; r1 + r2 + B → `t2_l10_dagger3.pt` (`--suite ten`).
- **Eval (160 jobs):** 8 cm / unshifted on the g249 L10 cells; 10 cm/s on the g216 cells.
- **Scoring of the prediction:** the prediction "no help" is **correct** if lr − d3 at 8 cm has CI ∋ 0, and **wrong** if CI > 0. Rule (b) no-harm as before.
- The Goal arm of stage 2 follows the Goal screen.
[2026-11-28 02:37 UTC] **P-TR stage 1, Goal (complete, 100 episodes each):**
- π0.5 at 8 cm: 68.0 (unshifted 99.0); ours 56.0 (unshifted 98.0); **gap +12.0 [0, +25]** → (ii) ≥ 15 NOT met.
- **π0.5 memorisation index 40.0%** (ours 61.3%) → (i) NOT met.
- **Prediction: P-LR is NOT predicted to help on Goal.**
- Beyond success: misses dominate for both (no_close 19 vs. 18%); ours adds no-lift (7 vs. 1%).
- **Constructive note:** neither unseen suite is predicted positive, so the rule's *positive* side cannot be tested prospectively within LIBERO. Two correct "no-help" predictions would be consistent but weak evidence, because no-help may simply be the base rate.
- I run **both** predicted-negative suites anyway: P-LR-L10 (g250, running) and **P-LR-Goal (g251, launched now; same design: Goal round-2 protocol g205r2, fresh seeds 131000-134000, lr vs. clean, equal data, π0.5 10560-67)**.
- The informative outcome is a *surprise*: CI > 0 on either suite would falsify the rule.
- **A positive prospective test needs a perturbation where π0.5 is robust.** The cheapest is viewpoint on Goal / LIBERO-10: π0.5 lost only 3 points at 30° on Spatial. Screen it first, using the same rule with the memorisation index replaced by π0.5's drop.
[2026-11-28 04:32 UTC] **Q-Pi16 verdict (real Pi 5 + Hailo-8L; Object; target shifted 8 cm at reset; 100 episodes per arm, 20 clusters, no exclusion; 1 job lost to GS11 GPU OOM was rerun):**
- **(a) Board layout-randomised head 78.0 vs. board dagger2 45.0: +33.0 [+22.0, +44.0] → SUPPORTED.**
- **(b) Board lr 78.0 vs. simulated lr 76.0: +2.0 [−9, +13], within 10 → SUPPORTED.** Board dagger2 45.0 vs. sim 48.0 (−3.0).
- **Beyond success:**
  - Memorisation index on the board: lr **18.0%** vs. dagger2 57.6%. Hand at the first close: 2.5 cm from the new position (dagger2 5.3).
  - Failure kinds: lr has no misses, no-lift 4%, drops 10%, place 8%; dagger2 has misses 10%, no-lift 22%.
  - Two-step decisions: 24.1% (lr) / 18.7% (dagger2).
- **So the second perturbation-DAgger result now holds on the hardware:** one π0.5-labelled round of layout-randomised on-policy states lifts the on-board policy from 45 to 78 under an 8 cm layout shift (π0.5 in sim: 78).
- Cleanup: Pi servers stopped, no tunnel left, Pi logs removed (verified).
- **Q-Pi17 (pre-registered now, board idle):** the disturbance-DAgger Object head (`t2_obj_dagger3jd`) on the board, `--jump 6,8` and ghost, the g234 Object cells with scene seeds 5000 / 6000, interleaved, 40 jobs. Rule: board jump cost within 10 points of its sim jump cost on the same clusters.
[2026-11-28 05:40 UTC] **P-TR-V: positive prospective test of the teacher-robustness rule, with viewpoint on unseen suites (pre-registered now).**
- **Why:** both unseen-suite layout screens came out "predicted no help", so the rule's positive side was untested. π0.5 is viewpoint-robust on Spatial (−3 at 30°), so viewpoint on Goal / LIBERO-10 is the cheapest place where a "yes" prediction can arise.
- **Stage 1 screen (g253, 160 jobs):** our dagger2 heads and π0.5 on Goal and LIBERO-10 at θ = 30° and 0°, still objects (belt tri v0), the g228 cell design (seeds 5000 / 6000, 100 episodes per arm), traced.
  - 1-episode smokes per suite at 30° ran cleanly (both failed the episode, t 302 / 522, so the student is fragile there too).
  - 4 π0.5 servers 10570-73 (cap of 8 total with the 4 live Goal servers).
- **Prediction rule (viewpoint version, fixed before data):** viewpoint-randomised DAgger (the P-VP1 recipe) is predicted to help on a suite iff
  - (i) π0.5's drop from 0° to 30° ≤ 10 points, and
  - (ii) π0.5 − student at 30° ≥ 15.
  - Spatial met both (3 and +36) and P-VP1 worked: +32.
- **Stage 2 (conditional):** run P-VP1-style DAgger on every suite the screen predicts "yes", plus one "no" if any. Score as in P-TR.
[2026-11-28 07:08 UTC] **P-LR-L10 verdict (complete; LIBERO-10; equal-data control = clean round 3; 100 / 200 episodes per arm):**
- **(a) lr 59.0 vs. d3 45.0 at 8 cm: +14.0 [+4.0, +24.0] → CI > 0. Layout-randomised DAgger HELPS on LIBERO-10.**
- **(b) no harm at 10 cm/s:** +2.0 [−5.5, +9.5]; the lower bound is just below −5 → NOT SUPPORTED by the strict rule, though the point estimate is positive. Unshifted 92 vs. 91.
- **P-TR prospective score: the rule predicted "no help" on LIBERO-10 and was WRONG.**
  - The rule (memorisation ≤ 20% and gap ≥ 15, fitted on Object / Spatial) is **falsified**.
  - Neither criterion alone fits all three suites. The gap alone predicts Spatial "yes" (65 − 50 = 15), and Spatial failed. The memorisation threshold rejected LIBERO-10 (27%), and LIBERO-10 worked.
  - The boundary condition stays a *post-hoc description*. I withdraw it as a predictive claim.
- **Beyond success: the mechanism differs from Object.**
  - On LIBERO-10 the memorisation index barely moves (36% vs. 39%). Object went 64 → 23%.
  - The gain comes from fewer misses (no_close 11 vs. 19%) and fewer failed lifts (16 vs. 19%); place failures 8 vs. 14%.
  - So on long-horizon tasks the shifted-layout labels improve grasp execution at new positions more than they change *where* the hand goes first.
- π0.5 at 8 cm: 73.0; lr vs. π0.5 −14.0 [−28, +1].
- **Running record of perturbation DAgger:** helps on viewpoint (Spatial), layout (Object, LIBERO-10), disturbance (Object). Fails on layout (Spatial). The Goal layout test (g251) is next.

**P-TR-V stage 1, Goal (complete):**
- π0.5 97.0 → 76.0 at 30° (**drop 21**); ours 97.0 → 71.0; **gap +5**.
- Predicted "no" by the viewpoint rule. Given the layout rule just failed, this prediction is now a weak test.
- LIBERO-10 at 30°: ours **6.0** (catastrophic); π0.5 pending.
[2026-11-28 07:17 UTC] **Q-Pi17 verdict (disturbance-DAgger Object head on the real Pi; 6 cm jump vs. ghost; 100 episodes per arm, seeds 5000 / 6000):**
- **Board jump cost −13.0 (99.0 → 86.0) vs. simulated −9.0 (100.0 → 91.0) on the same clusters: DiD −4.0 [−9.0, 0.0], within 10 → SUPPORTED.**
- On these clusters, the simulated equal-data control (dagger3) scores 71.0 under the jump, so the board jd head keeps a +15 lead over it (descriptive; no board dagger3 arm).
- **Beyond success:**
  - Information latency on the board: median 6 steps (sim 6).
  - Failures under the jump are after-lift 13% and no-lift 1% (sim jd: 9 / 0; sim d3: 22 / 7).
- **Three perturbation-DAgger heads now verified on the hardware:** viewpoint (94 vs. 79), layout (78 vs. 45), disturbance (86 under a jump).
- Cleanup: Pi servers stopped, tunnel closed, Pi logs removed (verified: no hailo-venv python on the Pi).
- **Q-Pi18 (pre-registered now, board idle):** the LIBERO-10 layout-randomised head (`t2_l10_dagger3lr`) and dagger2 on the real Pi, 8 cm shift, the g249 L10 cells (seeds 5000 / 6000), 40 jobs.
  - **Rules:** (a) board lr − board dagger2, CI > 0; (b) board lr within 10 of sim (59.0).
[2026-11-28 08:08 UTC] **P-LR-Goal rule (a) (complete pro arms, 100 episodes each): lr 60.0 vs. d3 53.0 at 8 cm, +7.0 [−4.0, +19.0] → NOT SUPPORTED** (CI ∋ 0). Unshifted 100 vs. 97. Rule (b) waits for 10 cm/s (32 / 40).
- **Beyond success:**
  - Memorisation index lr 47.3% vs. d3 61.8%: the direction is right, but smaller than on Object.
  - Misses fall (no_close 14 vs. 23%); other phases are similar.
  - π0.5 at 8 cm: 68.0 (lr −8.0 [−17, 0]).
- **P-TR scorecard (rule withdrawn at 07:08 but still scored):** Goal predicted "no" → correct (CI ∋ 0); LIBERO-10 predicted "no" → wrong (+14). One right, one wrong: no better than chance on two cases.
- **Layout-DAgger record:** Object +30 ✓ (board ✓), LIBERO-10 +14 ✓, Goal +7 (n.s.), Spatial +2 (n.s.). **The effect is positive in all four suites (point estimates +2 to +30), significant in two.** A meta-estimate across suites, rather than per-suite rules, is the honest summary.
- **Cross-suite estimate (post hoc, equal suite weights, cluster bootstrap within suite): layout-randomised DAgger vs. its equal-data clean round at an 8 cm shift = +13.2 [+7.5, +19.0] over the four LIBERO suites** (Object +30, LIBERO-10 +14, Goal +7, Spatial +2).
[2026-11-28 08:38 UTC] **P-LR-Goal rule (b):** 10 cm/s lr 64.4 vs. d3 65.6, −1.2 [−6.9, +4.4]; the lower bound is below −5 → NOT SUPPORTED by the strict rule (n.s. either way). 32 clusters by design: Goal tasks 0 and 7 have no free object for the belt, as in g205.

**P-TR-V stage 1 complete:**
- **Goal:** π0.5 97 → 76 at 30° (drop 21); ours 97 → 71; gap +5.
- **LIBERO-10:** π0.5 95 → 59 (drop 36); ours 89 → **6**; gap **+53**.
- **Both predicted "no"** (π0.5 drop > 10 on both). Again no positive prediction, so the viewpoint rule's positive side is also untestable here.
- Beyond success: unlike on Spatial (−3), π0.5 is *not* viewpoint-robust on Goal / LIBERO-10.

**P-TR-V stage 2 (as pre-registered: one "no" suite when none is "yes"): P-VP-L10 (g255), launched now.**
- **Design:** viewpoint-randomised DAgger on LIBERO-10 (`--campose rand30,0`, same-view π0.5 labels, the P-VP1 sv form). Same protocol and seeds as P-LR-L10, so its clean round `dagger_l10_3` (`t2_l10_dagger3`) is the equal-data control.
- **Eval:** vp and d3 at 30° and 0° (g253 L10 cells), and vp at 10 cm/s vs. d3 (g250).
- **Scoring:** the "no" prediction is correct if vp − d3 at 30° has CI ∋ 0, and wrong if CI > 0. No-harm at 10 cm/s, lower bound > −5.
- **Note:** a 53-point gap with a teacher that itself loses 36 points is the strongest test of "the teacher must be robust". If vp helps a lot here, teacher robustness is not required, only the teacher being better than the student under the perturbation.
[2026-11-28 09:19 UTC] **User: "can we LIBERO-PRO / LIBERO-Plus? are you testing harder tasks or benchmarks?" → P-BENCH: the official LIBERO-PRO and LIBERO-Plus benchmarks (setup started).**
- **So far** we ran *in-harness re-implementations* of single perturbations from these benchmarks:
  - LIBERO-PRO's object-position shift (8 cm at reset);
  - LIBERO-Plus's camera viewpoint (30° orbit);
  - sensor noise / blur (earlier);
  - our own harder dynamics (20 cm/s belt, sudden 6 cm jumps).
- These are not the official task sets, so the numbers are not comparable with published scores.
- **Setup:**
  - repos cloned to /SSD/dl_imp_vla/bench (LIBERO-plus, LIBERO-PRO);
  - LIBERO-Plus assets (6.4 GB) → /SSD/huggingface/Sylvest/LIBERO-plus;
  - LIBERO-PRO bddl / init files → /SSD/huggingface/zhouxueyang/LIBERO-Pro.
  - Both replace the `libero` package, so each gets its own copy of the env (env_plus, env_pro). The running env is untouched.
  - LIBERO-Plus lists apt packages (libmagickwand etc.), which are not installed. I check whether evaluation needs them before asking.
- **Plan (rules fixed before data):**
  - **Policies:** ours (dagger2 per suite, board-deployable), TurboVLA, π0.5; on a per-dimension subset of LIBERO-Plus (seeded) and on LIBERO-PRO's perturbation sets.
  - **Primary report:** per-dimension success with cluster CIs, vs. published π0.5 / OpenVLA-OFT numbers where the protocol matches.
  - **Then** the perturbation-DAgger heads (viewpoint, layout) on the matching dimensions; then ours on the Pi board for the best and worst dimension.
[2026-11-28 10:15 UTC] **P-BENCH setup done: the official LIBERO-Plus benchmark runs in our harness.**
- **env_plus** = a copy of env with the LIBERO-plus fork:
  - a .pth path entry;
  - its own LIBERO config;
  - ImageMagick from a private conda prefix (/SSD/dl_imp_vla/magick, no system install), preloaded by a `sitecustomize` so torch / mujoco libraries do not break its load;
  - LeRobot's init-state loader patched (env_plus copy only) to use the benchmark's own perturbed → base init mapping.
- Wrapper: `/SSD/dl_imp_vla/rt_run_plus.sh`.
- **Smoke:** task 1000 of LIBERO-Plus Spatial (a language perturbation: "could you please pick up the black bowl thats positioned between…") ran end to end; frames render the benchmark scene.

**P-BENCH-Plus (pre-registered now, g256):**
- **Sample:** a seeded stratified sample of LIBERO-Plus: 15 tasks per (suite × perturbation category), seed 20261128 → **420 tasks**, 1 episode each at init state 0 (the benchmark protocol: 1 trial per task).
- **Policies:**
  - **ours:** the per-suite dagger2 heads at deployment timing (async E8, delay 2);
  - **TurboVLA:** official checkpoint, sync E12, delay 0, i.e. the benchmark's no-latency protocol;
  - **π0.5:** sync E5, delay 0; runs after P-VP-L10's collection frees its servers (GPU cap).
- **Report:** success per category (7) and suite, with bootstrap CIs over tasks, next to the published LIBERO-Plus leaderboard (π0, π0-FAST, OpenVLA-OFT; those used all 10,030 tasks, so our sample is an estimate).
- **Rules (fixed before data):**
  - **(a)** ours − TurboVLA in the overall mean (CI over tasks) is reported. *Claim:* "ours ≥ TurboVLA on LIBERO-Plus" if the CI lower bound is > −5.
  - **(b)** per category, ours vs. π0.5 is reported, to locate the student's robustness gaps on the official benchmark. *Prediction from our in-harness tests:* the largest gaps are in Camera and Layout.
[2026-11-28 11:08 UTC] **P-BENCH-Plus compatibility fix:** LIBERO-Plus's fog / plasma sensor-noise generator uses `np.float_`, which was removed in NumPy 2. 16 of our 60 Sensor-Noise tasks crashed on it. Patched to `np.float64` in our clone (same values; dtype alias only). The chain's rerun pass reruns the crashed tasks.
- **Descriptive, ours (deployment delay 2; 404 / 420 tasks; not a verdict, since TurboVLA and π0.5 are pending):**
  - Overall **48.8%**.
  - By category: Light 68.3, Language 68.3, Robot init 58.3, Layout 41.7, Background 40.0, **Camera 31.7**, **Sensor noise 27.3 (44 / 60, the noise-crash subset excluded until rerun)**.
  - By suite: Object 64.1, Spatial 52.4, Goal 41.6, LIBERO-10 35.8.
  - Published leaderboard (all 10,030 tasks, no latency): π0 53.6, UniVLA 43.9, NORA 39.0, OpenVLA 15.6, OpenVLA-OFT 69.6.
[2026-11-28 11:14 UTC] **User re-set the 24-hour /goal** (same text as 2026-11-26). The window runs to ~2026-11-29 11:10 UTC. 30-min checks continue (cron 0a7e67c8). Priorities: the official-benchmark evaluation (LIBERO-Plus running, LIBERO-PRO next) with baselines; perturbation-DAgger heads on the official categories; board results first.
[2026-11-28 11:16 UTC] **User: "keep testing on harder benchmarks and tasks [on the] pi board" → Q-Pi19: the official LIBERO-Plus benchmark on the real Pi (pre-registered now; starts after Q-Pi18).**
- **Tasks:** 120 tasks = 4 suites × 6 categories × 5, a seeded subset (20261129) of the g256 sample. Language is excluded: the board's head looks up text embeddings by name.
- **Instructions:** LIBERO-Plus feeds policies `task.language`, which carries a perturbation suffix ("… table 11", "… view 20 15 100 0 0 initstate 0"). To match the simulator exactly, the board checkpoints get an **extended text table**: the 40 names + the 120 exact benchmark instructions, embedded with the same CLIP RN50 the simulator uses (`*_plus_pi_full.pt`). `PiP` reads the extended name list from `PI_NAMES` (new; default unchanged).
- **Run:** our per-suite dagger2 heads on the real Pi (`--policy pi --dauto 1`), LIBERO-Plus env (`rt_run_plus.sh`), init state 0, 1 episode per task, traced.
- **Rules (fixed before data):**
  - **(a)** board success on the 120 tasks within 10 points of simulated ours on the same tasks (paired bootstrap over tasks);
  - **(b)** reported per category: board vs. sim, failure phases, decision delays.
- About 10 h of board time.
- **Harder-benchmark queue on GS11 alongside it:** LIBERO-PRO (env_pro being set up) with the same three policies.
[2026-11-28 11:26 UTC] **P-BENCH-PRO (pre-registered now, g258): the official LIBERO-PRO benchmark.**
- **Setup:**
  - env_pro is a copy of env with the LIBERO-PRO fork, its HF bddl / init files and its own config; plus gym.
  - New harness option `--desc_from_bddl 1`: LIBERO-PRO writes its language perturbation into the BDDL file, while LeRobot reports the name-derived instruction, so the `_lan` suites read the BDDL instruction.
  - Smokes: `libero_spatial_swap` task 0 ran (positions swapped, as rendered); `libero_spatial_lan` task 0 ran with "lift the black bowl between the plate and ramekin and set it on the plate" (success). g69 replay 282 / 280.
- **Protocol:**
  - perturbations swap (position), object (appearance), lan (language), task (new task) × 4 suites × 10 tasks × 3 init states → **480 episodes per policy**. The `_env` suites have no released files, so they are skipped.
  - Policies: ours (per-suite dagger2, deployment delay 2); TurboVLA and π0.5 (delay 0, the benchmark protocol). The baselines start after g256 frees the servers.
- **Report:** success per perturbation and suite with cluster CIs (clusters = tasks), next to LIBERO-PRO's published π0 / π0.5 / OpenVLA numbers.
- **Rules (fixed before data):**
  - **(a)** ours − TurboVLA overall, CI reported. "Ours ≥ TurboVLA on LIBERO-PRO" if the lower bound is > −5.
  - **(b)** ours vs. π0.5 per perturbation. **Prediction:** the largest gap is in swap (position; our P-PRO result), and the 'task' suite is near 0 for every policy (unseen tasks).
  - **(c)** reported: the layout-randomised heads (P-LR) on the swap suites as a follow-up.
[2026-11-28 11:37 UTC] **P-VP-L10 rule (b) (complete, LIBERO-10 at 10 cm/s, 200 episodes each): vp 68.0 vs. d3 62.5, +5.5 [−1.5, +13.0] → SUPPORTED (no harm).**
- **Descriptive, complete vp arms (rule (a) waits for d3 at 30°, 14 / 20):**
  - At 30°, viewpoint-randomised DAgger scores **61.0**: dagger2 6.0, d3 so far 21.4 (70 episodes), and **π0.5 itself 59.0**.
  - At 0°: 94.0.
  - The student labelled by a teacher that loses 36 points under rotation ends up **level with that teacher** under rotation.
- Failure kinds at 30°: no_close 11%, no_lift 11%, place 13%, drops 4%.
[2026-11-28 12:07 UTC] **P-VP-L10 verdict (complete, LIBERO-10, camera orbited 30°, 100 episodes per arm, equal-data control = clean round 3):**
- **(a) vp 61.0 vs. d3 15.0: +46.0 [+30.0, +62.0] → SUPPORTED.**
- **(b) no-harm at 10 cm/s:** +5.5 [−1.5, +13.0] → SUPPORTED. Unshifted (0°): 94 vs. 94.
- **The viewpoint rule's "no" prediction is WRONG.** π0.5 loses 36 points under the rotation, yet its labels lift the student from 15 to 61, **level with π0.5 itself (59.0; +2.0 [−18, +22])**.
  - **What matters is that the teacher is better than the student under the perturbation, not that the teacher is robust.** Spatial layout (no effect) remains the exception: π0.5 65 vs. student 50 there, a +15 gap.
- **Beyond success:**
  - d3 fails at 30° mostly by **missing** (no_close 47%); vp cuts misses to 11%.
  - Remaining vp failures are spread: no_lift 11%, place 13%, drops 4%.
  - Hand offset at the first lift: vp 2.8 cm (successes).

**Perturbation-DAgger record (equal-data controls):**
- viewpoint: Spatial +32 (board +15), LIBERO-10 +46;
- layout: Object +30 (board +33), LIBERO-10 +14, Goal +7 (n.s.), Spatial +2 (n.s.);
- disturbance: Object +19 (board ✓).

**P-BENCH-OD (pre-registered now, g259): do the perturbation-DAgger heads transfer to the *official* LIBERO-Plus categories?**
- **Pairs** (new head vs. its equal-data control):
  - Spatial **Camera**: dagger2pv vs. dagger3 (the P-VP1 control);
  - LIBERO-10 **Camera**: dagger3vp vs. dagger3;
  - Object **Layout**: dagger3lr vs. dagger3;
  - LIBERO-10 **Layout**: dagger3lr vs. dagger3.
- **Tasks:** 60 LIBERO-Plus tasks per (suite, category), seeded (20261130); both heads on the same tasks, 1 episode each, deployment timing.
- **Rule (per pair):** new − control, paired bootstrap over tasks, CI > 0 → "the in-harness fix transfers to the official benchmark".
- Our perturbations were 30° orbits / 8 cm target shifts; LIBERO-Plus's camera and layout categories use their own, broader distributions. Transfer is not guaranteed, which makes this a real test.
[2026-11-28 12:37 UTC] **P-BENCH-OD pair 1, Spatial × LIBERO-Plus Camera (60 official tasks, paired): viewpoint head (dagger2pv) 68.3 vs. equal-data control (dagger3) 56.7, +11.7 [−1.7, +25.0] → NOT SUPPORTED (CI ∋ 0).**
- The direction is positive, and the failure kind matches the in-harness mechanism: after-lift failures (drops / place) 20.0% vs. 30.0%; no-lift 11.7% both; misses 0 vs. 1.7%.
- The in-harness 30° orbit gain (+32) shrinks on the official camera distribution (varied positions / angles / FOV, not only orbits). Partial transfer, unresolved with 60 tasks.
- Remaining pairs (L10 camera, Object layout, L10 layout) running.
[2026-11-28 12:55 UTC] **Q-Pi18 verdict (real Pi 5 + Hailo-8L; LIBERO-10; target shifted 8 cm at reset; 100 episodes per arm, 20 clusters):**
- **(a) Board layout-randomised head 66.0 vs. board dagger2 48.0: +18.0 [+8.0, +29.0] → SUPPORTED.**
- **(b) Board lr 66.0 vs. simulated lr 59.0: +7.0 [−4, +19], within 10 → SUPPORTED.**
  - Board dagger2 48.0 vs. sim 47.0.
  - Correction: the chain's own second comparison line compared the wrong arm (a sed slip in g254.sh left the Q-Pi16 Object arm in it). Recomputed here.
- **Beyond success:**
  - Failures fall in the first two phases: no_close 8 vs. 16%, no_lift 15 vs. 23%; drops 6 vs. 5%, place 5 vs. 8%.
  - Memorisation index 34 vs. 42%, the same mechanism as in sim on LIBERO-10 (better grasp execution at new positions, small change in where the hand goes first).
  - Two-step decisions 20.7 / 24.3%.
- **Three suites' perturbation-DAgger heads now confirmed on the board:** Spatial viewpoint (+15), Object layout (+33), LIBERO-10 layout (+18); plus disturbance (Object, jump cost = sim).
- Q-Pi19 (official LIBERO-Plus on the board) started automatically; Pi servers up with the extended-text Spatial head.
[2026-11-28 13:08 UTC] **Official-benchmark results (sim):**

**P-BENCH-OD (perturbation-DAgger heads vs. equal-data controls on official LIBERO-Plus tasks, 60 tasks each, paired):**
- Spatial Camera: +11.7 [−1.7, +25.0] ✗ (positive).
- **LIBERO-10 Camera: 33.3 vs. 15.0, +18.3 [+5.0, +31.7] → SUPPORTED: the viewpoint fix transfers to the official camera category.**
- **Object Layout: 51.7 vs. 61.7, −10.0 [−23.3, +3.3] → NOT SUPPORTED, negative point estimate.**
  - LIBERO-Plus "Objects Layout" mostly *adds* new objects and moves others (task names "… add_27").
  - Our lr head was trained only on 8 cm target shifts. The fix is specific to the perturbation it was trained on and does not generalise to distractor additions.
- LIBERO-10 Layout: running.

**P-BENCH-Plus rule (a) (ours vs. TurboVLA, 412 paired tasks; TurboVLA at delay 0, ours at deployment delay 2):**
- **47.8 vs. 46.6, +1.2 [−4.6, +7.0]; lower bound > −5 → SUPPORTED ("ours ≥ TurboVLA on LIBERO-Plus").**
- **By category (ours / TurboVLA):**
  - **ours ahead:** Robot init 58.3 / 38.3, Light 68.3 / 60.0, Camera 31.7 / 26.7, Language 68.3 / 66.7;
  - **ours behind:** Background 40.0 / 51.7, Sensor noise 23.1 / 34.6, Layout 41.7 / 46.7.
- **By suite:** Goal 41.6 / 21.8 (ours far ahead), LIBERO-10 33.0 / 45.6 (behind), Spatial 52.4 / 57.1, Object 64.1 / 61.2.
- π0.5 arms are running (rule (b)).

**P-BENCH-PRO, ours (complete, 120 episodes per perturbation):**
- lan **80.0**, object **67.5**, swap **0.8**, task **5.0**.
- **Swap (positions exchanged) collapses our policy to ~0 on every suite**, the strongest layout-memorisation evidence yet. Language paraphrases barely hurt (Spatial 46.7 is the weak one: its relational phrasing).
- TurboVLA / π0.5 arms follow.

**P-BENCH-PRO (c), pre-registered now (g260):** the layout-randomised heads on the swap suites.
- Object: dagger3lr vs. dagger3. LIBERO-10: dagger3lr vs. dagger3.
- 10 tasks × 5 init states each.
- Rule: lr − d3, CI > 0 per suite.
- Prediction: small, because swap moves *several* objects to each other's places, not one target by ≤ 8 cm.
[2026-11-28 13:32 UTC] **P-BENCH-OD complete. LIBERO-10 Layout: lr 48.3 vs. d3 53.3, −5.0 [−16.7, +6.7] → NOT SUPPORTED** (negative point estimate, like Object −10).
- **Beyond success:** on LIBERO-Plus layout tasks the lr heads fail more by *closing without lifting* (Object no_lift 16.7 vs. 10.0%; LIBERO-10 30.0 vs. 21.7%). After-lift failures are similar.
- So the target-shift training does not help with added distractors, and slightly hurts grasping in cluttered scenes.
- **Summary of transfer to the official categories:**
  - viewpoint fix: transfers (LIBERO-10 +18, Spatial +12 n.s.);
  - layout fix: does not (−10, −5).
- **Reading:** perturbation DAgger repairs the perturbation it was trained on (and its close relatives, such as other camera poses). It does not repair other perturbation types grouped under the same benchmark label. The method claim must name the perturbation, not the benchmark category.
[2026-11-28 13:54 UTC] **P-BENCH-PRO (c) (layout-randomised heads on LIBERO-PRO position swap; 10 tasks × 5 init states):**
- Object: lr 0.0 vs. d3 2.0 (−2.0 [−6, 0]); LIBERO-10: 0.0 vs. 0.0. **NOT SUPPORTED**, as predicted (small effect expected).
- **Beyond success: which object the hand closes on.**
  - On Object swap, *every* first close (100 / 100 episodes, both heads) is nearest a **non-target object**.
  - On LIBERO-10 swap, 72-82% non-target, 10-16% target.
  - In swapped layouts the policy grasps **the object now sitting where the target used to be**. This is pure position memorisation; the instruction's object identity is ignored.
  - The 8 cm target-shift training does not fix it, because that training never decoupled object identity from position (the target was always the only object moved).
- **Method implication (proposal, not queued):** identity-position decoupling needs on-policy states where *objects exchange places*, labelled by a teacher that grounds the instruction.
  - First check π0.5 on LIBERO-PRO swap (running in g258). If π0.5 is also ~0, no teacher in hand can label it, and the gap is a data problem for the whole LIBERO-trained family, not the student's.
[2026-11-28 13:56 UTC] **P-BENCH-IC (pre-registered now, g261): how much of our LIBERO-Plus loss is instruction noise?**
- LIBERO-Plus gives every non-language task a suffix-tagged instruction ("… table 11", "… view 0 0 100 358 10 initstate 0", "… noise 15", "… light 23", "… moved level4 sample4"). Our CLIP text encoder reads the tag as part of the task.
- **Run:** ours on the same 360 non-language tasks of g256, with `--desc_base 1` (new; replaces the instruction by the training instruction it starts with; g69 replay 282 / 280).
- **Rule:** base − suffixed, paired over tasks, overall and per category. CI > 0 → part of our LIBERO-Plus deficit is instruction-tag noise, not the visual / physical perturbation.
- This is a diagnostic, not a benchmark score: the official number stays the suffixed one.
- **Beyond success:** the change in failure phases per category.
[2026-11-28 15:08 UTC] **P-BENCH-Plus complete (420 sampled tasks, all three policies):**
- **Overall: ours 47.1, TurboVLA 46.0, π0.5 84.5** (π0.5 at delay 0; π0 published 53.6, OpenVLA-OFT 69.6).
- **Rule (a) (ours vs. TurboVLA):** ✓, +1.2 [−4.6, +7.0] on 412 paired tasks (13:08).
- **Rule (b) (ours vs. π0.5 per category):**

| Category | ours − π0.5 [95% CI] |
|---|---|
| Sensor noise | −68.3 [−80, −55] |
| Background | −53.3 [−65, −40] |
| Layout | −40.0 [−52, −28] |
| Camera | −36.7 [−50, −23] |
| Light | −30.0 [−43, −18] |
| Language | −21.7 [−33, −10] |
| Robot initial state | −11.7 [−27, +3] |

- Overall −37.4 [−42.4, −31.9].
- **My prediction (largest gaps in Camera and Layout) was wrong:** the largest gaps are **sensor noise and background**. These are *appearance* perturbations, where the 9.5M CNN encoder (frozen, distilled features) has no invariance. π0.5's SigLIP-based encoder is robust to them (90-93%).
- **Robot initial state is where the student is closest to the teacher** (−12, n.s.). This is consistent with DAgger's on-policy coverage of arm states.

**Next method (pre-registered now; P-APP): appearance-perturbation DAgger with a held-out split, so no test-set leakage.**
- **Why:** π0.5 is 90-93% on noise / background while the student is at 22-40%. By the P-VP-L10 finding, the teacher only needs to be better under the perturbation, and it is far better here.
- **Data:** a DAgger round in the LIBERO-Plus environment, restricted to **Sensor-Noise and Background tasks with even task id**. Test tasks are the g256 sample's odd-id tasks of those categories plus new odd-id tasks (no overlap with training).
  - Student = per-suite dagger2 drivers, π0.5 labels, equal-data control = a clean round on the base tasks (the existing clean round-3 data per suite where available).
- **Rule:** new − control on held-out noise / background tasks, CI > 0. No-harm on the base 10 cm/s cells, lower bound > −5 (now underpowered-aware: 400 episodes).
[2026-11-28 15:12 UTC] **P-BENCH-IC verdict (360 non-language LIBERO-Plus tasks, paired; ours with the base instruction vs. the official suffix-tagged one):**
- **Base 56.7 vs. suffixed 43.6: +13.1 [+8.1, +17.8] → SUPPORTED. About a third of our LIBERO-Plus deficit on these categories is instruction-tag noise, not the perturbation itself.**
- **Per category (base − suffixed):**
  - Robot init **+23.3** [+11.7, +35.0]; Camera **+16.7** [+5.0, +28.3]; Sensor noise **+15.0** [+3.3, +26.7]; Background +13.3 [0, +26.7];
  - Light +8.3 (n.s.); Layout +1.7 (n.s.: its tag "moved level4 sample4" is short).
- **Beyond success:** the suffix mostly turns successes into after-lift failures (97 vs. 73) and failed lifts (83 vs. 61). Misses are unchanged (23 vs. 22). The tag degrades *execution*, not *where* the hand goes, which fits the FiLM text conditioning modulating the whole action head.
- **Constructive criticism of the benchmark comparison:**
  - The official number is the suffixed one, and every policy sees the tags. Policies with a large language model (π0.5) learn to ignore numeric tags, while our CLIP-embedding + FiLM head is fragile to them.
  - That is a real weakness of the student. It is *also* a confound inside each category.
  - **Fix candidate (proposal):** text-embedding robustness via instruction-augmentation in distillation. During training, append random tags / paraphrases to the instruction while keeping π0.5's labels. This is cheap, offline, and targets a measured 13-point loss.
[2026-11-28 15:12 UTC] **P-TXT (pre-registered now, g263): instruction-suffix augmentation in distillation.**
- **Method:** `train_t2.py --txt_aug K,P` (new). Each instruction gets K = 8 variants with 1-3 random distractor tokens appended. The tokens are integers 0-499 and neutral words that occur in *no* LIBERO-Plus tag (no "table / view / light / noise / level / sample / initstate / add / moved / tb"). Each training sample uses a variant with probability P = 0.5. Same π0.5 labels, same data (Spatial r1 + r2).
- **Control:** the same data and code without augmentation (`t2_ours_dagger2r`), so the only difference is the augmentation.
- **Eval:**
  - the 105 Spatial tasks of the g256 LIBERO-Plus sample (official suffix-tagged instructions; includes the 15 Language tasks);
  - no-harm at 10 cm/s on the g141 cells, 400 episodes per arm.
- **Rules:**
  - **(a)** txt − ctl on the 90 non-language Spatial tasks, CI > 0;
  - **(b)** no-harm, lower bound > −5;
  - **(c)** reported: the Language category (paraphrases), where augmentation might also help.
- **Prediction:** (a) holds. The tag effect measured in P-BENCH-IC on Spatial was ~+13 points.
[2026-11-28 16:38 UTC] **P-TXT rule (a) (90 non-language Spatial LIBERO-Plus tasks, paired): txt-augmented 54.4 vs. same-code control 47.8, +6.7 [−3.3, +17.8] → NOT SUPPORTED** (positive, n.s.). Rule (b) (10 cm/s) is running.
- **Per category (15 tasks each, descriptive):**
  - sensor noise 46.7 vs. 13.3, light 100 vs. 80, layout 60 vs. 47, language 86.7 vs. 80;
  - robot init 53 vs. 73 and camera 27 vs. 33 go the other way.
- **Beyond success:** fewer failed lifts (16 vs. 20); after-lift failures equal (24).
- **Reading:** the augmentation recovers about half the tag cost measured by P-BENCH-IC on Spatial (+13), but 90 tasks cannot resolve +7. The test is underpowered at the size I registered. A replication on the Object / Goal / LIBERO-10 suites' 270 non-language tasks (same heads, per suite) would be needed before any claim.
[2026-11-28 16:59 UTC] **Q-Pi19 verdict (official LIBERO-Plus on the real Pi 5 + Hailo-8L; 120 tasks = 4 suites × 6 non-language categories × 5; per-suite dagger2 heads; hardware-in-the-loop):**
- **(a) Board 48.3 vs. simulated ours 44.2 on the same 120 tasks: +4.2 [−4.2, +12.5], within 10 → SUPPORTED.** The official robustness benchmark gives the same result on the hardware as in simulation.
- **(b) per category (board / sim, 20 tasks each):**
  - background 55 / 45, camera 30 / 30, light 70 / 70, layout 40 / 30, robot init 80 / 65, sensor noise 15 / 25.
  - Per suite: Spatial 53 / 50, Object 60 / 57, Goal 47 / 37, LIBERO-10 33 / 33.
- **Beyond success:**
  - Failure phases match (board / sim): no_close 8 / 9, no_lift 24 / 24, after_lift 30 / 34.
  - Decision delays: median 1 step, 30.3% two-step.
  - The sensor-noise category is the only one where the board is lower (15 vs. 25, n = 20): the int8 Hailo encoder may be less tolerant of noise than float. A candidate check, not a claim.
- **The board pattern continues:** board ≥ sim on every board-vs-sim test, except sensor noise here.
- Cleanup: the chain stopped the Pi servers and the tunnel and removed its logs (verified). The extended-text checkpoints stay on the Pi (small, reusable).
[2026-11-28 17:00 UTC] **Q-Pi20 (pre-registered now, board idle): official LIBERO-PRO on the real Pi + a sensor-noise check.**
- **Tasks (per suite, per-suite dagger2 heads):**
  - LIBERO-PRO `_object` (appearance) and `_lan` (paraphrase, BDDL instruction) suites, tasks 0-9, init state 0 → 80 episodes;
  - plus the 40 LIBERO-Plus Sensor-Noise tasks of the g256 sample not yet run on the board.
- Swap and unseen-task suites are skipped: our policy is at 0.8 / 5% there in sim, so the board would add no information.
- Extended text tables (`*_pro_pi_full.pt`, + 80 instructions); `PI_NAMES=g264_names.json`.
- **Rules (fixed before data):**
  - **(a)** board within 10 points of sim on the same LIBERO-PRO episodes (sim = g258 ours, init-0 rows);
  - **(b)** sensor noise: board − sim on all 60 noise tasks (20 from Q-Pi19 + 40 new) is reported. *Hypothesis:* CI < 0, i.e. the int8 Hailo encoder is less noise-tolerant than float (Q-Pi19: 15 vs. 25 at n = 20).
[2026-11-28 18:01 UTC] **P-TXT rule (b) (Spatial 10 cm/s, 400 episodes per arm): txt 62.8 vs. ctl 63.8, −1.0 [−4.0, +2.0]; lower bound > −5 → SUPPORTED (no harm).**
- With 400 episodes the CI half-width is ~3 points, as planned at review 40.
- **P-TXT overall:** (a) ✗ (+6.7 [−3.3, +17.8], underpowered), (b) ✓.
- **Side check:** the same-code control `t2_ours_dagger2r` reproduces `t2_ours_dagger2` exactly on the shared episodes (63.5 vs. 63.5, identical per cluster). Training is deterministic (seed 0), so the code changes since 2026-11-23 did not alter the default path.
[2026-11-28 18:20 UTC] **P-BENCH-PRO complete (160 cells = 4 perturbations × 4 suites × 10 tasks, 3 init states each; all three policies):**
- **Overall: ours 38.3, TurboVLA 37.5, π0.5 52.3.**
- **(a) ours − TurboVLA: +0.8 [−3.3, +4.8] → SUPPORTED** ("ours ≥ TurboVLA on LIBERO-PRO").
- **(b) ours − π0.5 by perturbation:**

| Perturbation | ours | TurboVLA | π0.5 | ours − π0.5 [95% CI] |
|---|---|---|---|---|
| swap | 0.8 | 5.0 | 22.5 | −21.7 [−32.5, −11.7] |
| object | 67.5 | 63.3 | 87.5 | −20.0 [−30.8, −10.0] |
| lan | 80.0 | 77.5 | 95.0 | −15.0 [−26.7, −4.2] |
| task | 5.0 | 4.2 | 4.2 | +0.8 [0, +2.5] |

- **Prediction check:** "largest gap on swap" ✓ (object is a close second); "task ≈ 0 for all" ✓.
- **Even π0.5 manages only 22.5% on swapped positions.** The whole LIBERO-trained family memorises layout; our student just more so.
- **Implication for P-SWAP (next):** π0.5 is a *weak but better* labeller under swaps (22.5 vs. 0.8). By the P-VP-L10 finding (a fragile teacher still lifts the student to its own level), swap-DAgger should lift the student toward ~20%, not beyond.
- Cleanup: TurboVLA 10610-17 and π0.5 10620-27 stopped by the chain (verified 0 running).
[2026-11-28 18:23 UTC] **P-SWAP (pre-registered now, g265): object-permutation DAgger, to decouple object identity from position.**
- **New harness option `--swappos 1`:** right after reset, the target exchanges its xy position with one other free object (seeded), and the frame is re-rendered without a sim step. g69 replay 282 / 280.
  - Smoke: dagger2 on Object, 2 / 2 episodes closed first on the *swapped-in* object (tomato sauce / cream cheese at the alphabet soup's old place), reproducing the LIBERO-PRO failure in our harness.
- **Collection:** the P-LR round-3 protocol and seeds (Object g240c, LIBERO-10 g250c), clean lines + `--swappos 1` → `dagger_obj_sw1` / `dagger_l10_sw1`, 400 episodes each, π0.5 labels (10650-57). Starts after P-APP's collection frees GPU memory.
- **Heads:** r1 + r2 + sw1; equal-data controls = the existing clean round-3 heads (`t2_obj_dagger3`, `t2_l10_dagger3`).
- **Eval:**
  - **(primary)** the *official* LIBERO-PRO `_swap` suites (10 tasks × 5 init states per suite; a held-out generator, since our swap moves one pair, theirs a fixed layout);
  - in-harness swap on the seeds 5000 / 6000 cells;
  - no-harm at 10 cm/s, 400 episodes.
- **Rules:**
  - **(a)** sw − d3 on official swap, CI > 0, per suite;
  - **(b)** no-harm, lower bound > −5;
  - **(c)** first-close object identity (target vs. swapped-in) reported.
- **Prediction:** gains are bounded by π0.5's own swap ability (22.5% official). Expect (a) small on official swap, larger in-harness.
[2026-11-28 18:51 UTC] **Repository reorganised and published (user request).** All write-ups moved to `docs/`: this notebook is now docs/QUEUE.md, plus REVIEW.md, PI_RESULTS.md, LOOP.md, and the old README as docs/CLAIMS.md. The root README is a follow-up guide. Pushed to the public GitHub repo dlwns147/CSED490FTeam6Project as dlwns147 only. Pi host / port / user / key were replaced by placeholders, with local values in the untracked `pi.env`. Future pushes: /SSD/dl_imp_vla/gitrepo/sync_push.sh.
[2026-11-28 18:52 UTC] **User re-set the 24-hour /goal with hourly checks** (window to ~2026-11-29 18:52 UTC). The 30-min cron was replaced by an hourly one (48d04c74). Running: Q-Pi20 (board LIBERO-PRO + noise), P-APP collection, P-SWAP queued.
[2026-11-28 20:31 UTC] **P-APP training fix:** the first training failed (KeyError). Rounds collected in LIBERO-Plus store the *benchmark* task id, not the suite-local one. New `train_t2.py --task_text` maps each recorded task id to its base instruction (longest training-instruction prefix of the benchmark language; mapping in turbo_ft/app_task_text.json, all 640 files resolved). The broken eval launch (heads missing) was stopped by PID and its outputs removed; g262b_chain.sh retrains and evaluates. Rules unchanged.
[2026-11-28 21:13 UTC] **Q-Pi20 verdict (real Pi 5 + Hailo-8L; per-suite dagger2 heads):**
- **(a) Official LIBERO-PRO object + language suites (80 episodes): board 73.8 vs. sim 73.8 on the same episodes, +0.0 [−8.8, +8.8] → SUPPORTED.**
  - Object appearance: board 67.5 / sim 65.0. Language paraphrase: 80.0 / 82.5.
- **(b) Sensor noise (all 60 LIBERO-Plus noise tasks on the board): board 21.7 vs. sim 21.7, +0.0 [−8.3, +8.3] → the int8-noise hypothesis is NOT supported.**
  - The Q-Pi19 dip (15 vs. 25 at n = 20) was sampling noise.
  - Failure phases match (board / sim): no_close 3 / 5, no_lift 21 / 22, after_lift 23 / 20.
- Decision delays: 25.6% two-step.
- **All official-benchmark board runs now match simulation:** LIBERO-Plus +4.2, LIBERO-PRO +0.0, noise +0.0.
- Cleanup: Pi servers / tunnel stopped and logs removed (verified). The extended-text checkpoints stay on the Pi.
[2026-11-28 21:14 UTC] **Q-Pi21 (pre-registered now, board idle): the LIBERO-10 viewpoint fix on the real Pi.**
- The viewpoint-randomised LIBERO-10 head (`t2_l10_dagger3vp`, P-VP-L10: sim 61 vs. 15 for the control) and dagger2 on the board, camera orbited 30°, the g253 / g255 cells (seeds 5000 / 6000, 100 episodes per arm), traced.
- **Rules:**
  - **(a)** board vp − board dagger2, CI > 0;
  - **(b)** board vp within 10 points of sim (61.0).
- Long-horizon episodes, about 8 h of board time.
[2026-11-28 21:28 UTC] **P-APP rule (a) (held-out odd-id LIBERO-Plus Sensor-Noise + Background tasks, 60 per suite, paired; appearance-DAgger head vs. equal-data clean round):**
- **Spatial: 81.7 vs. 45.0, +36.7 [+25.0, +48.3] → SUPPORTED.** Sensor noise **76.7 vs. 26.7**; Background 86.7 vs. 63.3.
- **Object: 86.7 vs. 73.3, +13.3 [+1.7, +25.0] → SUPPORTED.** Sensor noise 76.7 vs. 70.0; Background 96.7 vs. 76.7.
- **Beyond success:** the gain removes *failed lifts* (Spatial no_lift 18 → 2 of 60; Object 8 → 1). After-lift failures fall less (15 → 9; 8 → 7). The appearance shift was breaking grasp execution, not target finding (misses were ~0 in both arms).
- **For scale:** the student's LIBERO-Plus gap to π0.5 was −68 on sensor noise; on these held-out Spatial noise tasks it moves from 27 to 77 (π0.5 ~90).
- **Caveat (constructive):** held-out = disjoint task instances (odd ids) of the *same* perturbation generator. The noise types / texture pools can overlap between even and odd ids, so this is in-distribution for the generator, not a new perturbation family. That is the same scope as the viewpoint result.
- Rule (b) (10 cm/s no-harm, 400 episodes) is running.
[2026-11-28 23:28 UTC] **P-APP rule (b), Spatial (10 cm/s belt, 400 episodes per arm): app 63.5 vs. ctl 61.5, +2.0 [−1.5, +5.5] → SUPPORTED (no harm).** Object (b) waits for its last arms (30 / 40).
- **Q-Pi22 (pre-registered now; starts after Q-Pi21):** the appearance-DAgger fix on the real Pi.
  - Spatial app head vs. the clean-round control head on the 60 held-out LIBERO-Plus Sensor-Noise + Background tasks of P-APP; same tasks, init state 0, extended text tables for the exact benchmark instructions.
  - **Rules:** (a) board app − board ctl, paired CI > 0; (b) board app within 10 of sim (81.7).
[2026-11-28 23:30 UTC] **P-APP-X (pre-registered now, g267): does appearance DAgger generalise across benchmarks?** The app heads (trained on LIBERO-Plus noise / background) vs. their equal-data controls on **LIBERO-PRO's object-appearance suites** (a different generator: new object textures / shapes), Spatial + Object, 10 tasks × 5 init states.
- **Rule:** app − ctl, CI > 0 per suite (cluster bootstrap over tasks).
- **Prediction:** a smaller gain than in-generator (+37 / +13), because LIBERO-PRO changes the *object* appearance while LIBERO-Plus changes the scene / image.
[2026-11-28 23:44 UTC] **P-APP rule (b), Object (10 cm/s, 400 episodes per arm): app 82.8 vs. ctl 83.5, −0.7 [−3.5, +2.5] → SUPPORTED (no harm).** **P-APP complete: (a) ✓ on both suites, (b) ✓ on both suites.** Appearance-perturbation DAgger is the first fix that passes every pre-registered rule on two suites with no belt cost.
[2026-11-28 23:46 UTC] **P-MIX (pre-registered now, g268; queued after P-SWAP's collection): can one round fix several perturbations at once?**
- **Data:** one LIBERO-10 round-3 collection (the P-LR-L10 protocol and seeds, 400 episodes, π0.5 labels), split by job: 10 jobs viewpoint (`--campose rand30`), 10 layout (`--initpos rand8`), 10 disturbance (`--jump 6,8`), 10 clean. Equal **total** data to each single-factor round, so each factor gets a quarter of the perturbed states.
- **Head:** r1 + r2 + mix3 → `t2_l10_dagger3mix.pt`.
- **Comparisons (same cells):** vs. the single-factor heads (vp: 61.0 at 30°; lr: 59.0 at 8 cm) and vs. the clean control d3 (15.0 / 45.0).
- **Rules:**
  - **(a)** mix − d3, CI > 0 at both 30° and 8 cm ("one mixed round helps both");
  - **(b)** "composition costs nothing" if mix is within 5 points of the single-factor head on each (CI lower bound > −5 vs. vp / lr);
  - **(c)** no-harm at 10 cm/s vs. d3, lower bound > −5.
- **Prediction (from the jump dose-response, gain ∝ perturbed share):** (a) holds, (b) fails. Viewpoint gains are large even at a quarter dose, so a smaller loss is expected there than on layout.
[2026-11-28 23:52 UTC] **P-APP-X verdict (app heads vs. equal-data controls on LIBERO-PRO object-appearance suites, 10 tasks × 5 init states):**
- Spatial 84.0 vs. 86.0, −2.0 [−12, +6]; Object 92.0 vs. 94.0, −2.0 [−6, 0]. **NOT SUPPORTED on both: no transfer across generators.**
- **Beyond success:** both arms are near ceiling on LIBERO-PRO object (controls 86 / 94), and their failure kinds are the same (a few after-lift failures). There is little room, and the app head neither gains nor loses.
- **Reading:** LIBERO-PRO's object-appearance change (new object textures / shapes) costs our student little to begin with (controls 86-94 here, 67.5 on the full LIBERO-PRO object suite). The appearance weakness that P-APP fixes is *image-level* (noise / background), not object-level.
  - So "fixes are perturbation-specific" holds again, and the P-APP claim stays scoped to scene-level appearance (LIBERO-Plus noise / background).
[2026-11-28 23:53 UTC] **Prior-art check for the "text-conditioned spatial attention" candidate (identity grounding):**
- Compact-policy work (2610.08183) uses a tiny T5 + learned query tokens per view. HiRT (2410.05273) compares FiLM vs. cross-attention conditioning. A 2026 VLA (2606.21496, declarative / procedural decoupling) conditions the action expert on target-object heatmaps via FiLM, which is the closest to our idea.
- **Not found:** a measured FiLM-sentence-vector vs. text-to-patch attention comparison on *object-identity* tests (LIBERO-PRO swap) for an on-device policy.
- **Design implied for our candidate:**
  - word / sentence tokens attend over the 7 × 7 × 64 Hailo features and produce a target heatmap that re-weights the keypoint head;
  - the heatmap is supervised for free from the simulator (target object position), a privileged auxiliary loss;
  - baseline: the current FiLM-only head trained on the same P-SWAP data.
- Still a proposal: it waits for P-SWAP, which tests the data-only route first.
[2026-11-29 01:28 UTC] **P-SWAP rule (a) (official LIBERO-PRO swap, 10 tasks × 5 init states; object-permutation DAgger head vs. equal-data clean round):**
- Object 0.0 vs. 2.0 (−2.0 [−6, 0]); LIBERO-10 0.0 vs. 0.0. **NOT SUPPORTED on both suites.**
- **Beyond success: which object is grasped first.**
  - Object: 50 / 50 first closes on a non-target object for *both* heads.
  - LIBERO-10: the swap head closes on the target 16 / 50 vs. 5 / 50 for the control (its policy moves toward the right object more often) but never completes.
  - **In-harness swap (descriptive, 95 / 100 episodes):** success 0 vs. 0; first close on the target 3 vs. 0. Even on the perturbation it was trained on, the head barely changes where it grasps.
- **Why (teacher diagnostic, g258):**
  - On official swaps π0.5's first close is on the target in 59 / 120 episodes (49%; success 22.5%). Ours: 28 / 120, TurboVLA 18 / 120.
  - So π0.5's labels point to the right object only about half the time under swaps, and the student, which conditions on a pooled sentence vector, cannot learn identity from half-right labels at this dose.
- **Reading:** this is the first perturbation where perturbation DAgger fails outright, and the teacher-better-than-student condition holds (49% vs. 23% target-first). The failure points to **the student's architecture**, not the data. A single FiLM sentence vector cannot bind "alphabet soup" to an image region.
  - **The text-conditioned spatial attention candidate (23:53 entry) is now the principled next step.** It gets a privileged heatmap loss from the simulator's target position, so it does not depend on π0.5's half-right labels.
- Rules (b) (no-harm) and (c) are pending; the in-harness swap arms are finishing.
[2026-11-29 01:32 UTC] **P-TSA (pre-registered now, g269): an architecture fix for object identity, text-conditioned spatial attention.**
- **Method:** `SpPolicy(tsa=1)` (new; default 0 is unchanged, g69 replay 282 / 280).
  - The instruction embedding (after the text MLP) forms a query; each view / frame's 7×7×64 feature map forms keys / values; softmax attention over the 49 cells yields a 128-d feature per view / frame, appended to the head's input.
  - +0.55M parameters (12.1M → 12.6M); the extra CPU cost is one 49-way attention per view on the Pi.
  - Unlike FiLM, this lets the words select an image region.
- **2 × 2 design, Object, same seeds and protocol as P-SWAP:**
  - FiLM-clean = `t2_obj_dagger3` (exists); FiLM-swap = `t2_obj_dagger3sw` (exists);
  - **TSA-clean** = `t2_obj_dagger3tsa` (r1 + r2 + obj3); **TSA-swap** = `t2_obj_dagger3tsasw` (r1 + r2 + sw1).
- **Eval:** in-harness swap (seeds 5000 / 6000, 100 episodes), official LIBERO-PRO object swap (10 × 5), 10 cm/s no-harm for TSA-swap (400 episodes).
- **Rules:**
  - **(a)** TSA-swap − FiLM-swap on in-harness swap, CI > 0: the architecture lets the swap data teach identity;
  - **(b)** first-close-on-target share, TSA-swap vs. FiLM-swap (3 / 95 in-harness), reported with a bootstrap CI;
  - **(c)** official swap reported;
  - **(d)** no-harm vs. FiLM-swap at 10 cm/s, lower bound > −5.
- **Honest prior:** π0.5's labels point to the right object only ~49% of the time under swaps, so (a) may fail even with the right architecture. The planned privileged heatmap loss (simulator target position supervising the attention) is the follow-up if TSA alone does not move (b).
[2026-11-29 02:30 UTC] **P-TSA rule (a) (in-harness swap, Object, 100 episodes per arm): TSA-swap 1.0 vs. FiLM-swap 0.0 → NOT SUPPORTED** (one success; the CI includes 0).
- **(b) first close on the target:** TSA-swap **0 / 100** (99 on another object) vs. FiLM-swap 3 / 100. The attention head changes nothing about *where* the hand goes.
- **Reading:** an architecture that *could* bind words to regions does not learn to when its supervision is π0.5's action labels, which are right about the object only ~half the time under swaps. Neither data alone (P-SWAP) nor architecture alone (P-TSA) fixes identity.
- **The remaining principled lever is direct grounding supervision:** the simulator knows the target's position, so the attention map can be trained to point at it (a privileged auxiliary loss, available at training time only). This removes the dependence on half-right teacher labels.
- **P-SWAP rule (b), Object (10 cm/s, 400 episodes):** sw 82.8 vs. d3 83.5, −0.7 [−5.0, +3.7]; the lower bound sits exactly at −5 → NOT SUPPORTED by the strict rule (n.s.). LIBERO-10 (b) is pending.

[2026-11-29 03:00 UTC] **Mechanism probe on the P-TSA heads (before any P-GND data).**
- **Setup:** 20 held-out swap episodes (seed 31000; 5,640 frames). The simulator target position is projected into the 256×256 policy image (`--rec_tgt 1`). The projection was checked on every object of two scenes: robosuite's projection gives the row directly and the column mirrored, because the policy image is the render rotated 180°.
- **Attention mass on the target's 3×3 cells:** TSA-swap **0.083** and TSA-clean **0.077**, *below* the 0.184 that uniform attention would give. The heads look away from the target.
- **The attention barely depends on the words:** mean JS divergence across the 10 Object instructions is 0.020 / 0.017 nats on the same frames.
- **Where the mass sits:** on the bottom image row and the left/right borders (floor and table edge); objects in the centre get 0.2-0.5% per cell.
- **Reading:** trained only on π0.5 action labels, the text-conditioned attention became a fixed, word-independent background pool. The words already reach the head through FiLM, so imitation gives no gradient toward grounding. This explains P-TSA = FiLM on swaps.

**P-GND (pre-registered 2026-11-29 03:00 UTC, before data): privileged grounding loss.**
- **Data:** re-collect the P-SWAP Object round with the identical 40 job lines (same student t2_obj_dagger2, seeds, swaps, π0.5 labels) plus `--rec_tgt 1` → `dagger_obj_sw1g`.
- **Arms** (all TSA heads, data obj rounds 1-2 + sw1g):
  - **GND:** flow loss + λ·CE(true target map → agentview tsa attention, both frames). λ = 0.05, fixed, no sweep. The target map is a Gaussian of σ = 0.5 cells on the 7×7 grid, from the simulator; it is used at training time only.
  - **TSA-g:** the same data with λ = 0 (equal-data control).
  - **ORACLE:** the GND head with its agentview attention replaced at test time by the true target map (`--gnd_oracle 1`, sim only). It measures how much the action head *uses* the attended feature.
- **Manipulation check M** (offline, the seed-31000 probe set above): GND attention mass on the target 3×3 ≥ 0.5 and above TSA-g. If M fails, the loss did not take, and no behavioural verdict is drawn from (a)-(c).
- **Rules** (Object, in-harness swap = the P-TSA seeds 5000/6000, 100 episodes per arm; cluster bootstrap over tasks):
  - (a) first close on the target: GND − TSA-g CI > 0;
  - (b) swap success: GND − TSA-g CI > 0;
  - (c) official LIBERO-PRO object swap (50 episodes): GND − TSA-g, descriptive with CI;
  - (d) no harm at 10 cm/s (400 episodes): GND − d3 lower bound > −5.
- **Interpretation map, fixed now:**
  - M ✓, ORACLE ≈ TSA-g → the action head ignores the attended feature. Next: make the action *relative to* the attended location (target-relative keypoint input), not more grounding.
  - M ✓, ORACLE ✓, GND ✗ → test-time grounding is not accurate enough.
  - M ✓, GND ✓ → identity can be distilled from a privileged signal π0.5 does not have. Board follow-up (Q-Pi23): GND head vs. TSA-g on swaps on the Pi.
[2026-11-29 03:08 UTC] **Q-Pi22 launch details (rules unchanged from 2026-11-28 23:28):**
- **Board checkpoints:** written by the new `rt_gate/export_pi_full.py`, which exports a head plus an extended text table. Checked first: re-exporting `t2_ours_dagger2` with the g257 list reproduces the board file used in Q-Pi19 bit-for-bit (T max diff 0.0, weights equal).
- **Text table:** 40 + 60 exact held-out instructions (`g271_names.json`).
- **Order:** the arms alternate in four blocks of 15 tasks (app, ctl, app, ctl …), so board drift over the ~8 h cannot favour one arm.
- Starts automatically after Q-Pi21 (`g271.sh`).
[2026-11-29 03:29 UTC] **P-MIX partial verdicts (complete arms only; LIBERO-10):**
- **(a) at 30° (100 episodes): mix 49.0 vs. d3 15.0, +34.0 [+20, +48] → SUPPORTED.** The 8 cm arm is running (13 / 20).
- **(b) at 30°: mix 49.0 vs. vp 61.0, −12.0 [−25, 0] → NOT SUPPORTED** (as predicted). Composition at a quarter dose costs about a third of the viewpoint gain.
- **(c) no harm at 10 cm/s (200 episodes): mix 73.5 vs. d3 62.5, +11.0 [+4.5, +18.0] → SUPPORTED.** It is a gain, not just no harm.
- Unperturbed camera, descriptive: 93 vs. 94.
- **Beyond success:**
  - **At 30°, the whole mix−vp gap is in reaching:** no-close 28 vs. 11 of 100. No-lift (10 / 11), drop (4 / 4) and place (9 / 13) are equal. So a quarter dose of viewpoint states teaches grasping under rotation as well as a full dose, but not locating the object.
  - **Against d3,** mix removes 19 of 47 no-closes and 6 of 11 drops.
  - **At 10 cm/s, the gain is failed lifts:** 13.0% → 5.0% of episodes. Failures after the lift are unchanged (24.5 → 21.5) and timing is unchanged (median lift at step 97 vs. 94). This is consistent with the jump data teaching re-grasping of a displaced object.

**P-TSA rules (c) and (d), complete:**
- **(c) official LIBERO-PRO object swap (50 episodes):** TSA-swap 0 vs. FiLM-swap 0.
- **(d) no harm at 10 cm/s (400 episodes):** TSA-swap 80.5 vs. FiLM-swap 82.8, −2.2 [−6.5, +1.8] → **NOT SUPPORTED (strict)**.
  - The small loss is failed lifts (9.2 vs. 7.2%); after-lift failures (10.2 / 10.0) and timing (lift at step 63 / 65) match.
- TSA-clean in-harness swap: 0 / 100 (as FiLM-clean).
- **P-TSA is closed:** (a) ✗, (b) ✗, (c) 0 = 0, (d) ✗ strict. The attention probe (03:00) gives the mechanism. P-GND is the follow-up.
[2026-11-29 04:12 UTC] **P-SWAP complete (g265 done). LIBERO-10:**
- **(a) official LIBERO-PRO swap (50 episodes): sw 0 vs. d3 0 → NOT SUPPORTED** (Object: 0 vs. 2, also ✗).
- **(b) no harm at 10 cm/s (400 episodes): sw 68.2 vs. d3 65.2, +3.0 [−2.5, +8.7] → SUPPORTED.**
- **In-harness swap:** 20 vs. 17, +3 [−2, +8], n.s.
- **(c) identity at the first close** (hand nearer the moved target than the swapped-in object; a two-way split of the traces, coarser than the 02:30 nearest-object count):
  - LIBERO-10: sw 35 / 100 on target vs. d3 29 / 100;
  - Object: 7 vs. 0 (the 02:30 nearest-object count was 3 vs. 0).
- **Beyond success, LIBERO-10 in-harness swap:** sw cuts never-closing from 79 to 61 of 100. Most of that becomes failed lifts (3 → 12), not successes. The swap data makes the hand commit to *an* object more often, but not to the right one.
- **P-SWAP overall:** ✗ on the primary rule on both suites; ✓ no harm on both (Object strict ✗ at −5.0 exactly). The teacher-ceiling reading stands, and P-GND tests a non-teacher signal.
[2026-11-29 04:14 UTC] **Board server prepared for attention heads (for the planned Q-Pi23, only if P-GND passes).**
- `pi_policy_server.py` now runs `tsa` heads (detected from the checkpoint); the attention query is computed from the instruction in the text table.
- **Check** (`rt_gate/analysis/board_head_check.py`): the NumPy board head vs. the training model on random inputs with the same flow noise, max |Δaction| = 9.5e-7 for a TSA head and for an existing non-TSA board file (unchanged).
- Not yet copied to the Pi, so Q-Pi21 / Q-Pi22 run the file they were registered with.
[2026-11-29 04:15 UTC] **P-MIX complete (8 cm and unshifted arms in):**
- **(a) 8 cm: mix 58 vs. d3 45, +13 [+4, +22] → SUPPORTED.** With 30° (+34), **(a) holds on both.**
- **(b) 8 cm: mix 58 vs. lr 59, −1 [−13, +12]** → NOT SUPPORTED by the strict bound (the CI is wide; the point estimate is equal). With 30° (−12), **(b) ✗.**
- **Unshifted:** 93 vs. 91.
- **Beyond success at 8 cm:** mix ≈ lr in every failure phase (no-close 12 / 11, no-lift 19 / 16, drop 7 / 6, place 4 / 8). A quarter dose of layout states is as good as a full dose, while a quarter dose of viewpoint states loses a third of the gain, all in reaching.
- **Reading:** the layout correction saturates with little data; viewpoint needs dose. A mixed round is a good default, with extra viewpoint data where cameras move.
- **P-MIX overall:** (a) ✓, (b) ✗, (c) ✓ (+11 at 10 cm/s). Added to PI_RESULTS section 5 with the identity results.
- **P-GND collection check:** 16 / 40 files so far reproduce the P-SWAP scenes exactly (first frame identical 16 / 16, 45,120 frames each). π0.5's labels differ (max |Δ| 0.06-0.11 on the same first frame), because its flow sampling is stochastic. So the TSA-g equal-data control is needed (it is in the chain).
[2026-11-29 04:16 UTC] **Q-Pi21 verdict (board, LIBERO-10, 30° camera orbit, 100 episodes per arm, hardware-in-the-loop):**
- **(a) board vp 61.0 vs. board dagger2 6.0, +55.0 [+39, +71] → SUPPORTED.**
- **(b) board vp 61.0 vs. sim 61.0, +0.0 [−11, +11] → SUPPORTED.**
- **Beyond success:**
  - The board failure phases match the simulation (vp board / sim: no-close 13 / 11, no-lift 8 / 11, drop 3 / 4, place 15 / 13).
  - Against dagger2, vp removes never-closing (58 → 13) and failed lifts (24 → 8).
  - **Board timing** (vp / dagger2): median encode 15.8 ms, head 30.3 / 30.7 ms, round trip 73.5 / 74.6 ms. Delay of 1 step in 80.7 / 78.5% of decisions, 2 steps otherwise, so equal latency in both arms.
- Unlike Spatial's Q-Pi10 (board 19 points *above* simulation at 30°), LIBERO-10 shows **no board-sim gap**. The Spatial gap stays specific to that head and suite.
- Q-Pi22 started on the board at 03:49 (9 / 120 so far).
[2026-11-29 04:18 UTC] **P-BCVP (pre-registered now, g272): the proper baseline for our perturbation fixes. Is it the *DAgger* part, or just perturbed data?**
- **Why:** every perturbation fix so far (viewpoint, layout, jump, appearance) was compared with an equal-data *clean* round. The textbook alternative is domain-randomised behaviour cloning: the teacher drives under the same perturbation, and the student copies it. Without this arm we cannot say that on-policy (student-state) labelling is what fixes the policy.
- **Collection:** the identical 40 P-VP-L10 job lines (`g255c`: same seeds, rand30 camera, belt) with `--takeover 0,0`. π0.5 drives every step and labels every frame (`dagger_l10_bcvp3`), with the same deployment delay.
- **Head:** `t2_l10_dagger3bcvp` = r1 + r2 + bcvp3 with `--tk_filter 0` (all teacher-driven frames kept: equal data, no success filter).
- **Eval:** the g255 cells: 30° orbit (100 episodes), unshifted, 10 cm/s (200).
- **Rules:**
  - **(a)** vp − BCvp at 30°, CI > 0: student-state labelling matters for viewpoint;
  - **(b)** BCvp − d3 at 30° reported: what perturbed teacher data alone buys;
  - **(c)** BCvp − d3 at 10 cm/s reported.
- **Mechanism measure (fixed now): covariate shift.** For 30° test frames of each head, the distance from each frame's agentview feature to its nearest training frame (vp3 vs. bcvp3 rounds, same feature space) is reported. DAgger's claim is that its training states cover the student's test states; BC's do not.
- **Prediction:** (a) holds. π0.5 is fragile at 30° on LIBERO-10, so its own rollouts leave the states where the student fails under-covered.
[2026-11-29 05:10 UTC] **Teacher-label analysis on swaps (`rt_gate/analysis/teacher_identity.py`).**
- **Setup:**
  - The P-GND re-collection (sw1g) visits bit-identical states to the P-SWAP round (sw1): same student, seeds and scenes; F and st are identical. So every frame carries **two independent π0.5 label samples**.
  - On discriminative pre-grasp frames (hand ≥ 4 cm from both objects, the two objects ≥ 30° apart as seen from the hand), the direction of the label's first 8 xy actions is classified as toward the target, toward the swapped-in object (which sits at the target's *original* place), or neither.
  - Action xy = world xy, checked against hand motion: corr .82 / .98.
- **Results (31 files, 307 episodes, 10,686 frames):**
  - Labels point to the target in **13.9%** of frames, to the swapped-in object in **69.2%**. In the first 40 steps: 7.8% vs. **76.8%**.
  - **The two samples agree:** T/O split in 1.3% of frames. ICC of "toward target" = 0.84 (first 40 steps: 0.94). Per-episode T shares of the two samples correlate at 1.00.
  - **Even when the target is nearer the hand, the label goes to the target's original place in 96.7% of frames** (toward target: 0.2%).
- **Reading:**
  - On the student's states, π0.5's labels are **location-anchored and deterministic**: they send the hand to where the target was during training, whatever the instruction names and whatever is nearer.
  - This is not sampling noise, so consensus over several teacher samples cannot fix it.
  - It explains P-SWAP exactly: the swap round taught the student the target's old place.
  - (π0.5 driving its own episodes picks the target first in 49%; on the student's states it is far worse.)
- **Prediction for P-GND, written before its training finishes** (rules unchanged): the grounding loss may move the attention (M ✓), but rules (a) and (b) are expected to fail. ~70-97% of the action labels on these states point to the wrong object, so the action head is trained *against* the grounded feature. The ORACLE arm will show whether the head can use a correct attention map at all.
- **Consequence for the next method:** identity needs an action-label source that knows the target. Distillation from this teacher cannot provide it. Candidate (to be pre-registered after P-GND): privileged relabelling of the approach phase from the simulator's target position, with π0.5 kept for the grasp.
[2026-11-29 05:16 UTC] **P-CFQ (pre-registered now, g273): counterfactual teacher queries, an identity-correct label source from the same teacher.**
- **Motivation:** π0.5's labels on swaps are location-anchored and deterministic (teacher-label analysis above). Neither more teacher data (P-SWAP) nor architecture (P-TSA) nor attention supervision alone (P-GND, predicted) can undo that.
- **Method** (`rt_gate/cf_query.py`; harness `--cf_teacher` / `--cf_label`): before the first grasp, the teacher is queried on a **counterfactual of the current state**:
  - the swap is undone, so the layout is the one π0.5 was trained on;
  - the hand is moved by the same offset (damped-least-squares IK, orientation kept; residual ≤ 0.1 mm in the smokes), so the hand-to-target vector equals the real one;
  - the simulator state is restored exactly afterwards (checked: 0.0 difference).
  - Assumption to test: π0.5's approach motion is translation-equivariant in the hand-target offset. The action then points at the real target.
- **Related approach:** object-centric re-targeting of demonstrations (MimicGen transforms demo segments into new object frames). Here it is applied to *teacher queries inside DAgger*, to cancel a teacher bias, not to generate demos.
- **Step H (headroom, teacher level; decides whether to continue):** π0.5 with counterfactual queries (CF-π0.5) vs. plain π0.5, both driving, on the in-harness swap (Object, seeds 5000 / 6000, 10 tasks × 5 × 2 = 100 episodes each; π0.5 protocol E 5, d 0, sync).
  - **Rule H:** CF-π0.5 − π0.5 swap success, CI > 0. Also reported: first close on the target, failure phases, IK residuals.
  - **If H fails:** the equivariance assumption is false; P-CFQ stops (no student round).
  - **If H passes:** a cf-labelled DAgger round (P-SWAP jobs + `--cf_label 1`) trains the student, with the P-SWAP rules (official swap, in-harness swap, no harm).
[2026-11-29 06:21 UTC] **P-GND manipulation check M (held-out probe set, seed 31000, 5,640 frames): SUPPORTED.**
- **Attention mass on the target's 3×3 cells:** GND **0.852** vs. TSA-g 0.084 (uniform 0.184; old TSA-swap 0.083).
- **Attention centroid to target:** 0.42 vs. 1.55 cells. **Entropy:** 1.80 vs. 3.40 nats.
- **The attention now depends on the words:** mean JS divergence across the 10 instructions on the same frames is **0.71** nats (TSA-g 0.019). The average map moved from the image border to the object area in the centre.
- **Training:** grounding cross-entropy 3.86 → 1.76 (target-map entropy 1.46); the attention mass on the target in training batches is 0.81.
- **Re-collection:** sw1g reproduces sw1 in all 40 / 40 files (112,442 frames identical).
- **What this means:** the grounding loss took. The behavioural rules (a)-(d) and the ORACLE arm are being evaluated now (g270, 120 jobs). The 04:3x prediction stands: on these states most action labels point the other way.
[2026-11-29 06:29 UTC] **P-GND rules (a), (b) and the ORACLE arm (in-harness swap, Object, 100 episodes per arm; complete):**
- **(b) swap success:** GND 0 vs. TSA-g 1, −1 [−3, 0] → **NOT SUPPORTED**. ORACLE (true target map at test time) 0.
- **(a) first close on the target:** GND 4 / 100 vs. TSA-g 5 / 100, −0.01 [−0.06, +0.03] → **NOT SUPPORTED**. ORACLE 4; P-SWAP FiLM 7.
- **Failure phases are the same in all three arms:** never closing on the target 93-94, failed lift 5-7.
- **Per the pre-registered map, M ✓ and ORACLE ≈ TSA-g mean the action head ignores the attended feature.**
- **Direct check** (`rt_gate/analysis/gnd_att_use.py`, held-out probe frames, same flow noise): moving the GND head's attention from the target to a mirrored location changes its 8-step xy motion by only **1.44×** the spread between flow-noise samples. The head learned to act without the grounded feature. (The TSA-g head reacts 8.1×, because a centred map is out of distribution for it.)
- **Reading:** a correct attention map is available to the GND head and unused. Its action labels (70% toward the target's old place; teacher-label analysis) train it to ignore exactly that feature.
- **What the map's next step became:** the pre-registered next step was a target-relative keypoint input. It is superseded by the label finding, since any input is ignored if the labels contradict it. The label-side fix P-CFQ is the live test.
- Rules (c) official swap and (d) no harm are still running.
[2026-11-29 06:46 UTC] **P-GND rule (d), no harm at 10 cm/s (400 episodes): GND 82.5 vs. d3 83.5, −1.0 [−5.2, +3.5] → NOT SUPPORTED by the strict bound** (lower bound −5.2). Descriptively no detectable harm:
- failures without a lift 8.8 vs. 8.5%, after a lift 8.8 vs. 8.0%;
- median lift at step 64 in both;
- vs. TSA-swap +2.0 [−1.8, +5.8].
- **(c) official swap: a chain error.** g270 ran its official-swap lines with the plain LIBERO wrapper instead of the LIBERO-PRO one; all 20 failed at env creation, no data. They are rerunning now with `rt_run_pro.sh` (`g270p`), same lines. Launch-checklist lesson: a chain mixing benchmark suites must route each line by its suite (g269 did; g270 did not).
[2026-11-29 07:30 UTC] **P-GND rule (c), official LIBERO-PRO object swap (rerun, 50 episodes): GND 0 vs. TSA-g 0.** P-GND is complete:
- M ✓;
- (a) ✗, (b) ✗, (c) 0 = 0;
- (d) ✗ by the strict bound (−1.0, no detectable harm);
- ORACLE 0. The head ignores its grounded attention.

**P-CFQ step H verdict (in-harness swap, Object, 100 episodes per arm): CF-π0.5 13.0 vs. π0.5 13.0, +0.0 [−9, +9] → NOT SUPPORTED. Per the rule, P-CFQ (student round) stops.** Beyond success, the counterfactual did change the teacher's choice:
- **First close on the target:** 51 / 100 vs. 27 / 100. Among the 72 episodes with a clean IK (residual < 1 mm): **50 / 72 = 69%**.
- **IK failed in 25 / 100 episodes** (residual up to 2.2 m, a diverged solve). These were the far swaps: median swap distance 38.5 vs. 22.4 cm. All 25 failed.
- **Choosing the target did not turn into success:**
  - CF-π0.5 succeeded in 13 of its 50 target-first episodes (26%), plain π0.5 in 13 of 27 (48%);
  - median hand-object offset at the first rise 2.05 vs. 0.91 cm;
  - more failed lifts, drops and place failures (7 / 6 / 16 vs. 4 / 2 / 10).
- **Reading:** the translation-equivariance assumption holds for the *coarse direction*: the counterfactual fixes which object π0.5 heads for. It fails for *fine alignment*: grasp precision depends on the absolute arm configuration, which the hand shift changes. Unreachable shifts are a second, separate failure.

**P-CFQ2 (pre-registered now, g274): counterfactual queries for the identity decision only.**
- **Design:**
  - the counterfactual is used only while the hand is > 6 cm (xy) from the target (`--cf_near 6`); final alignment and the grasp use the real observation;
  - when the IK residual > 1 mm, the real observation is used for that query.
- **Why 6 cm:** fixed now, no sweep. Identity is decided at ≥ 4 cm (the discriminative frames of the teacher-label analysis), and the offset at the first rise is ≤ 2 cm.
- **Fresh seeds** 7000 / 8000 (Object, 10 tasks × 5 × 2 = 100 episodes per arm), both arms re-run: CF2-π0.5 vs. π0.5.
- **Rule H2:** CF2-π0.5 − π0.5 swap success, CI > 0. Also reported: first close on the target, offset at the first rise, fallbacks.
- **If H2 passes:** a student round with `--cf_label 1 --cf_near 6` under the P-SWAP rules. **If it fails:** the counterfactual route to identity is closed.
- [07:31] **g273 chain bug:** its bare `wait` also waited for the two π0.5 servers it had started, so it hung after the last job. I stopped them by PID (the data were complete, 40 / 40). g274 now waits only for its job streams. It runs on 4 servers on GPU 0.
[2026-11-29 07:33 UTC] **Q-Pi22 verdict (real Pi 5 + Hailo-8L, 60 held-out LIBERO-Plus Spatial tasks: 30 sensor noise + 30 background; paired by task):**
- **(a) board app 85.0 vs. board ctl 45.0, +40.0 [+28.3, +51.7] → SUPPORTED.**
- **(b) board app vs. sim app (81.7): +3.3 [−3.3, +10.0] → SUPPORTED** (within 10). Board ctl = sim ctl (45.0 / 45.0).
- **Per category** (board app / ctl, sim app / ctl): background 90 / 53, 87 / 63; sensor noise **80 / 37**, 77 / 27.
- **Beyond success:**
  - **Failure kinds:** board app 3 no-lift + 6 after-lift; board ctl 15 + 18; sim app 2 + 9; sim ctl 18 + 15. The fix removes failures in both phases on the board, as in simulation.
  - **Timing:** median time to success 105 vs. 103 steps.
  - **Board compute:** encode 15.9 ms, head 33.3 ms, round trip 76.9 ms. 42 / 37% of decisions took 2 steps (vs. ~20% on plain LIBERO-10). The LIBERO-Plus renders carry more per-step work, and the delay was equal across arms.
- **The int8 Hailo encoder does not erase the appearance fix:** on sensor noise the board gain (+43) matches simulation (+50).
[2026-11-29 07:34 UTC] **Q-Pi23 (pre-registered now, g275; the Pi is free after Q-Pi22): one mixed-perturbation head on the board, LIBERO-10.** The deployment question: can a single head carry several fixes on the real board?
- **Head:** `t2_l10_dagger3mix` (P-MIX), exported with `export_pi_full.py`.
- **Cells:** the Q-Pi21 30° orbit cells (100 episodes) and the Q-Pi18 8 cm shift cells (100 episodes), same seeds. Hardware-in-the-loop, `--dauto 1`, serial; Pi servers started and stopped by the chain.
- **Comparators:** the existing board runs on the same cells:
  - board dagger2: 6.0 at 30° (Q-Pi21), 48.0 at 8 cm (Q-Pi18);
  - board single-factor heads: vp 61.0, lr 66.0.
  They are earlier in time; Q-Pi21 / Q-Pi22 showed board = sim within CI.
- **Rules:**
  - **(a)** board mix − board dagger2, CI > 0 at both 30° and 8 cm;
  - **(b)** board mix within 10 of sim mix (49 / 58) on each;
  - **(c)** board mix vs. the board single-factor heads, reported (sim: −12 at 30°, −1 at 8 cm).
[2026-11-29 07:38 UTC] **P-BCLR (pre-registered now, g276): the same proper baseline for the layout fix (Object; board-confirmed in Q-Pi16, 78 vs. 45).** GPUs 2 / 3 are idle.
- **Collection:** the identical 40 P-LR Object job lines (`g240c`, `--initpos rand8`) with `--takeover 0,0` (π0.5 drives and labels) → `dagger_objbclr1`.
- **Head:** `t2_obj_dagger3bclr` = r1 + r2 + bclr1, `--tk_filter 0` (equal data, all frames).
- **Eval:** the g240 cells: 8 cm shift (100 episodes), unshifted, 10 cm/s (400).
- **Rules:**
  - **(a)** lr − BClr at 8 cm, CI > 0;
  - **(b)** BClr − d3 at 8 cm reported;
  - **(c)** BClr − d3 at 10 cm/s reported;
  - mechanism: first grasp at the object's *old* position (lr 23%, d3 64%) reported for BClr.
- **Prediction:** smaller DAgger advantage than for viewpoint. π0.5 is robust to position shifts on Object (78 at 8 cm; old-position first grasps 6%), so its own rollouts cover the shifted states fairly well.
[2026-11-29 08:28 UTC] **P-BCVP verdicts (LIBERO-10, 30° orbit, 100 episodes per arm):**
- **(a) vp (DAgger) 61.0 vs. BCvp (π0.5 drives, student copies) 68.0, −7.0 [−19, +5] → NOT SUPPORTED.** On-policy labelling is *not* what makes the viewpoint fix work. Perturbed teacher rollouts do at least as well.
- **(b) BCvp − d3: 68.0 vs. 15.0, +53.0 [+38, +68].** Unrotated: 95 vs. 94.
- **Beyond success:**
  - BCvp's failure phases are like vp's (no-close 10 / 11, no-lift 6 / 11, drop 5 / 4, place 11 / 13), with the same offset at the first rise (2.80 / 2.81 cm).
  - **BC had less data:** 140,640 vs. 174,620 frames (π0.5 finishes faster: it succeeded in 69.2% of its rand30 rollouts vs. the student's 36.8%). The baseline wins with ~20% fewer frames.
- **Consequence for our claims (constructive, and it matters):** "perturbation DAgger fixes viewpoint" has to become **"distillation from perturbed teacher data fixes viewpoint; collecting it on-policy adds nothing measurable here."** DAgger's advantage needs states the teacher does not visit. Under rotation, π0.5 is robust enough (69%) that its own rollouts already cover them.
- **Running:**
  - the pre-registered covariate-shift measure (test frames recorded, `cshift/`);
  - (c) at 10 cm/s;
  - the layout version P-BCLR, where π0.5's own robustness differs.
[2026-11-29 08:38 UTC] **P-CFQ2 rule H2 (fresh seeds 7000 / 8000, in-harness swap, Object, 100 episodes per arm): CF2-π0.5 17.0 vs. π0.5 7.0, +10.0 [+4, +16] → SUPPORTED.**
- **First close on the target:** 55 vs. 22. Every success came from a target-first episode (17 / 55 vs. 7 / 22).
- **Counterfactual use:** median 29 queries per episode; on average 10.3 queries per episode (30 episodes) fell back to the real observation because of IK.
- **Offset at the first rise:** 1.51 vs. 1.28 cm. Keeping the counterfactual away from the final 6 cm fixed most of P-CFQ's alignment loss (2.05 cm).
- **Remaining failure kind:** place failures (23 vs. 8). The target is grasped and lifted, but the task check fails.
- **By the pre-registration, the student round runs next.**

**P-CFQ2 student round (launched now, g277; rules fixed before data):**
- **Collection:** the P-SWAP Object job lines (`g265c`: same student, seeds, swaps) with `--cf_label 1 --cf_near 6` → `dagger_obj_cfq1`. The student drives, so the states are identical to `dagger_obj_sw1`; **only the labels differ.** This is the cleanest control we can have: same states, real vs. counterfactual teacher queries.
- **Head:** `t2_obj_dagger3cfq` (FiLM, r1 + r2 + cfq1); control `t2_obj_dagger3sw` (r1 + r2 + sw1).
- **Rules:**
  - **(a)** cfq − sw on the in-harness swap (seeds 5000 / 6000, 100 episodes), CI > 0;
  - **(b)** cfq − sw on the official LIBERO-PRO object swap (50 episodes), CI reported (the primary of P-SWAP, a held-out generator);
  - **(c)** no harm at 10 cm/s vs. d3, lower bound > −5;
  - **(d)** label check: share of the cfq1 labels pointing at the target on the discriminative pre-grasp frames, vs. 12.7% for sw1 (`teacher_identity.py`).

**P-BCVP rule (c) (10 cm/s, 200 episodes):** BCvp 64.0 vs. d3 62.5, +1.5 [−6.5, +9.5]; vp +5.5.
- **Mechanism, covariate shift** (`rt_gate/analysis/cov_shift.py`; median nearest-training-frame distance of 30° test frames, agentview features):

  | Test frames from | to vp3 (DAgger) | to bcvp3 (π0.5-driven) | to clean round 3 |
  |---|---|---|---|
  | vp head | 65.5 | 53.7 | 149.3 |
  | BCvp head | 60.9 | 51.4 | 150.6 |
  | d3 head | 57.1 | 61.7 | 151.1 |

- The teacher-driven round covers the trained heads' test states **better** than the student-driven round, even the DAgger head's own. Rotation itself (distance ~150 to clean data) is the shift that matters, not who drives.
- **This is why on-policy collection adds nothing here.** DAgger's student-driven states include many failing states (63% failures) that a trained head no longer visits.
[2026-11-29 09:29 UTC] **Correction and interim check for the P-CFQ2 student round (g277).**
- **Correction:** the cfq1 round does **not** visit bit-identical states to sw1, as I claimed at 08:3x.
  - `restore()` puts qpos / qvel back exactly, but the trajectories differ from step 1 on (state differences 0.005 at step 50, 0.04-0.34 by step 150). Likely cause: solver warm-start / controller internals that a counterfactual query disturbs.
  - The comparison stays equal-distribution (same student, seeds, swaps, protocol), not paired.
  - The 03:00 / 07:3x "exact restore" checks were of positions only.
- **Interim label check, rule (d)** (12 / 40 files, per-round on each round's own discriminative pre-grasp frames, `label_identity_round.py`): labels toward the target **17.5%** (cfq1) vs. 15.9% (sw1); toward the target's old place 61.1% vs. 66.9%.
  - The counterfactual was used in ~195 of 282 steps per episode, with no IK fallbacks.
  - **So, as labels on the student's states, the counterfactual queries barely move π0.5's direction**, unlike when π0.5 drives (first grasp on the target 55 vs. 22).
- **Paired probe started** (`cfprobe/`, 6 episodes, own π0.5 server on GPU 3, `CFQ_BOTH=1`): on each labelled state the real and the counterfactual label are recorded together. This separates "the counterfactual does not change π0.5's label on student states" from "the student's states differ".
[2026-11-29 09:46 UTC] **Paired probe, real vs. counterfactual π0.5 label on the same student states** (6 episodes, 421 discriminative pre-grasp frames, `cfprobe/`):

| Real label → | cf toward target | cf toward old place | cf neither |
|---|---|---|---|
| toward target (28%) | 25.2% | 0.7% | 2.4% |
| toward old place (49%) | 9.5% | 17.8% | 21.9% |
| neither (23%) | 4.5% | 8.1% | 10.0% |

- **Net effect:** toward-target 28 → 39%, toward-old-place 49 → 27%.
- **Yet the two labels point the same way:** median cosine **0.97**; 55% of pairs have cos > 0.9.
- **Reading:**
  - On the student's states, π0.5's next motion depends mostly on its current arm state and motion, and much less on where the objects are. Moving the scene and the hand together changes the direction only modestly.
  - So the counterfactual relabels about a fifth of the wrong labels toward the target, and turns many more into "neither".
  - That is far weaker than when π0.5 drives from the start (first grasp on the target 55 vs. 22). There, the counterfactual acts from the first step, before the arm has committed to a motion.
- **Prediction for the student round** (rules unchanged): a small shift at most; the label signal moves only ~10 points toward the target.
- **What it implies for future work:** a counterfactual label source for DAgger must act where the teacher is still deciding, i.e. early in the approach. One option is cf queries only for t < the teacher's commitment time. This is only a note for now, to pre-register if the student round shows a partial effect.
- The probe server was stopped.
[2026-11-29 10:03 UTC] **P-BCLR verdicts (Object, 8 cm shift, 100 episodes per arm):**
- **(a) lr (DAgger) 76.0 vs. BClr (π0.5 drives) 65.0, +11.0 [−2, +23] → NOT SUPPORTED** (CI includes 0; the point estimate favours DAgger).
- **(b) BClr − d3: 65.0 vs. 46.0, +19.0 [+8, +30].**
- **(c) 10 cm/s:** BClr 84.0 vs. d3 85.5, −1.5 [−4.5, +1.0]. Unshifted: 100 / 100.
- **Beyond success, where the two heads differ:**
  - **The layout memorisation is fixed equally:** first close nearer the *old* position 20% (BClr) vs. 23% (lr) vs. 64% (d3); median hand-new-position distance at first close 3.1 / 2.8 / 5.4 cm. So the perceptual part of the fix comes from perturbed teacher data alone, as for viewpoint.
  - **The gap is in grasp execution:** failed lifts 11 vs. 5, drops 14 vs. 4 (25 vs. 9 grasp failures); offset at the first rise 1.98 vs. 1.52 cm.
  - **The data differ in success:** BC data come from successful-looking teacher rollouts (π0.5 succeeded 84.5%; student-driven lr round 74.2%), with fewer frames (68,758 vs. 76,604). They contain fewer of the student's own imperfect grasps, and those are where on-policy labels teach recovery.
- **Joint reading of P-BCVP and P-BCLR (two perturbations):**
  - The perception part of each fix (finding the object under rotation or shift) comes from perturbed teacher data; on-policy collection adds nothing measurable there.
  - What on-policy (DAgger) labels may add is **grasp-execution recovery**: −16 grasp failures here, n.s. overall. Under rotation the student's grasp failures were similar in both arms.
  - **For the report:** the claim is now "perturbed-teacher distillation", and DAgger is an optional extra for execution robustness.
[2026-11-29 10:04 UTC] **P-PHASE (pre-registered now, g278; existing data only, GPUs 2 / 3 idle): which phase needs on-policy labels?** A 2 × 2 split of the two Object layout rounds at each episode's first gripper-close command (`train_t2.py --phase_keep`).
- **PHASE-A:** BC approach states + DAgger execution states = bclr1 pre-close (20,780) + lr1 post-close (56,135) = 76,915 frames (≈ lr1's 76,604).
- **PHASE-B (reverse):** lr1 pre-close (20,469) + bclr1 post-close (47,978) = 68,447 frames (≈ bclr1's 68,758).
- Both on r1 + r2, same recipe; eval at 8 cm (100 episodes) and 10 cm/s (400).
- **Rules:**
  - **(a)** A − B at 8 cm, CI > 0;
  - **(b)** grasp failures (no-lift + drop) A < B, reported with counts;
  - **(c)** A vs. lr and B vs. bclr reported (prediction: A ≈ lr 76, B ≈ bclr 65);
  - first close at the old position reported (prediction: equal, ~20%).
- **What it decides:** if (a) holds, on-policy teacher queries are only needed after the first close, and the approach can come from cheap teacher rollouts. That would cut teacher queries by ~27% per round (pre-close share). If (a) fails, the DAgger edge is not phase-local.
[2026-11-29 10:55 UTC] **P-PHASE verdicts (Object, 8 cm shift, 100 episodes per arm):**
- **(a) A (BC approach + DAgger execution) 75.0 vs. B (DAgger approach + BC execution) 66.0, +9.0 [+0.0, +19.0] → NOT SUPPORTED by the strict rule** (the lower bound is exactly 0, not > 0).
- **(b) grasp failures** (no-lift + drop): A 16 vs. B 23. A < B as predicted (descriptive).
- **(c) predictions confirmed to the point:** A = 75 vs. lr 76 (−1 [−10, +9]); B = 66 vs. bclr 65 (+1 [−9, +11]).
  - Swapping the approach frames between the two rounds changes nothing. Swapping the execution frames moves the result from one round's level to the other's.
  - First close at the old position: A 23%, B 19% (both fixed equally); offset at the first rise 1.59 / 1.61 cm.
- **10 cm/s:** A 84.5, B 83.5 vs. d3 85.5 (no harm, −1.0 / −2.0).
- **Reading:**
  - Both contrasts show the same ~10-point DAgger edge, and in both it sits in the execution phase: lr − bclr = +11 [−2, +23], A − B = +9 [0, +19].
  - Neither alone clears the pre-registered CI bar. The point estimates are consistent with "on-policy labels matter only after the first close" (not pooled; pooling was not pre-registered).
  - Practical implication, to be confirmed: teacher queries before the first close (27% of a round's frames) can be replaced by cheap teacher rollouts.
[2026-11-29 10:55 UTC] **P-CFBC (pre-registered now, g279; GPUs 2 / 3 idle): identity-correct teacher rollouts as BC data.**
- **Why:** three results point the same way.
  - P-BCVP / P-BCLR: perturbed *teacher* rollouts suffice for the perceptual part of a fix.
  - P-CFQ2 H2: π0.5 *driving* with counterfactual queries picks the target first 55 vs. 22.
  - Paired probe: on *student* states the counterfactual moves labels only modestly.
  - So the identity signal is strongest in counterfactual-driven teacher rollouts. This arm tests it as data. It does not wait for the cfq student round; it is an independent arm.
- **Collections** (the P-SWAP Object job lines `g265c`, student t2_obj_dagger2 recorded, π0.5 drives from the first decision via `--takeover 0,0`):
  - **cfbc1:** + `--cf_teacher 1 --cf_label 1 --cf_near 6` (driving and labels both from counterfactual queries beyond 6 cm);
  - **bcsw1:** the same without the counterfactual (equal-data control: plain π0.5 rollouts on swaps).
- **Heads:** r1 + r2 + each, `--tk_filter 0`.
- **Rules:**
  - **(a)** cfbc − bcsw on the in-harness swap (seeds 5000 / 6000, 100 episodes), CI > 0;
  - **(b)** official LIBERO-PRO object swap, cfbc − bcsw, CI reported;
  - **(c)** no harm at 10 cm/s vs. d3, lower bound > −5;
  - **(d)** reported: first close on the target; label identity of cfbc1 vs. bcsw1 (`label_identity_round.py`); π0.5's own success in each collection.
[2026-11-29 11:28 UTC] **P-CFQ2 student round, rule (d), label check (complete, 40 / 40 files; per-round, each on its own discriminative pre-grasp frames):**
- Labels toward the target: cfq1 **17.8%** vs. sw1 11.5%.
- Toward the target's old place: 60.1% vs. 71.8%.
- Neither: 22.2% vs. 16.7%.
- The counterfactual shifts the label mix toward the target by +6 points and away from the old place by −12. That matches the paired probe, and is far from an identity-correct label set. The head `t2_obj_dagger3cfq` is trained (val L1 0.097); its evaluation (70 jobs) runs now.
- [11:29] **P-CFBC speed-up, no design change:**
  - Collection was ~6 h with 6 servers. A second launcher (`g279_rev.sh`: 6 more π0.5 servers on GPUs 0 / 1) runs the not-yet-started jobs in reverse order.
  - The job wrapper now takes an atomic per-output lock for `--takeover` jobs, so each job runs once.
  - The original chain shell was stopped (its running jobs continue). `g279_tail.sh` waits for both launchers before reruns, training and evaluation, so no head trains on partial data.
[2026-11-29 12:12 UTC] **P-CFQ2 student round verdicts (Object; cfq = counterfactual labels on student states, vs. sw = real labels):**
- **(a) in-harness swap (100 episodes): 1.0 vs. 0.0, +1 [0, +3] → NOT SUPPORTED.**
- **(b) official LIBERO-PRO swap (50 episodes):** 0 vs. 0.
- **(c) no harm at 10 cm/s (400 episodes): cfq 80.0 vs. d3 83.5, −3.5 [−7.5, +0.2] → NOT SUPPORTED** (strict bound).
- **(d) labels:** toward the target 17.8 vs. 11.5% (above).
- **Beyond success, the label shift does transfer, in proportion:**
  - first close on the target **15 / 100 vs. 7 / 100** (d3: 0);
  - failed lifts 11 vs. 6;
  - median closest hand-target distance 13.3 vs. 13.4 cm.
  - The student copies the identity mix of its labels: ~+6 points of target-directed labels gave ~+8 points of target-first grasps. That is far too little to turn into successes.
- **Reading:**
  - Label-side correction on student states is capped by how much the teacher can be moved there. The paired probe showed the cap: cosine 0.97 between real and counterfactual labels.
  - The remaining identity test is P-CFBC, counterfactual teacher *rollouts*. There, π0.5 picks the target first 55 vs. 22 as a driver.
[2026-11-29 12:13 UTC] **Q-Pi24 (pre-registered now, g280; starts automatically after Q-Pi23): the domain-randomised BC viewpoint head on the real Pi.** The report's viewpoint claim now rests on P-BCVP (teacher-driven BC 68 ≥ DAgger 61, sim), so the board has to confirm it.
- **Head:** `t2_l10_dagger3bcvp`.
- **Cells:** the Q-Pi21 30° cells (100 episodes), hardware-in-the-loop.
- **Rules:**
  - **(a)** board BCvp − board dagger2 (6.0, Q-Pi21), CI > 0;
  - **(b)** board BCvp within 10 of sim (68.0);
  - **(c)** board BCvp − board vp (61.0, Q-Pi21) reported, the board version of P-BCVP (a).
[2026-11-29 12:50 UTC] **Q-Pi23 verdict (real Pi, LIBERO-10, mixed-perturbation head, 100 episodes per cell):**
- **(a) board mix − board dagger2:** 30°: **47 vs. 6, +41 [+25, +57]** ✓; 8 cm: 50 vs. 48, +2 [−11, +15] ✗ → **NOT SUPPORTED** (rule needs both cells).
- **(b) board vs. sim:** 30°: 47 vs. 49, −2 [−11, +7]; 8 cm: 50 vs. 58, −8 [−19, +4]. Both point estimates are within 10 → **SUPPORTED** (same reading as Q-Pi21 (b)). The 8 cm CI is wide.
- **(c) vs. the single-factor heads on the board:** 30°: −14 [−30, 0] vs. vp; 8 cm: −16 [−28, −4] vs. lr.
- **Beyond success:**
  - **At 30° the board matches the sim's failure profile:** no-close 23 vs. 28, place 15 vs. 9. The mixed head's reaching deficit under rotation (vs. vp) is reproduced.
  - **At 8 cm the layout memorisation is only partly fixed,** on the board and in sim alike: first close nearer the old position 38% (board) / 37% (sim), vs. 23% for the full-dose lr head and 64% for d3. The board's lower 8 cm score is in failed lifts (21 vs. 19) and place (9 vs. 4).
  - **Timing:** encode 15.7 ms, head 30.2 ms, round trip 73.6 ms; 18% of decisions took 2 steps, same as Q-Pi21.
- **Reading:** a quarter dose of layout data, which looked sufficient in simulation (58 vs. lr 59), is **not** sufficient on the board (50 vs. lr 66). On the board the mixed head's layout gain over dagger2 vanishes. The composition cost is larger on hardware than in simulation. Deploy single-factor heads, or a mixed round with more layout data. P-MIX (b) "composition costs a third of the viewpoint gain" understates the board cost for layout.
[2026-11-29 13:28 UTC] **P-PHASE-VP (pre-registered now, g281; GPUs 0 / 1 idle; existing data): does the phase result replicate under rotation (LIBERO-10)?**
- **Arms:**
  - A = bcvp3 pre-close + vp3 post-close;
  - B = vp3 pre-close + bcvp3 post-close;
  - both on r1 + r2, `--phase_keep`, same recipe.
- **Eval:** 30° (100 episodes) and 10 cm/s (200 episodes).
- **Rules:**
  - **(a)** A − B at 30°, CI > 0;
  - **(b)** grasp failures (no-lift + drop) A vs. B, reported.
- **Prediction:** A ≈ B (rule (a) fails). Under rotation the DAgger head had no execution advantage: grasp failures vp 15 vs. BCvp 11 (P-BCVP), and BC ≥ DAgger overall. So the Object finding ("on-policy labels matter after the first close") is expected to be suite- and perturbation-specific: it shows up where the student's grasps differ from the teacher's.
[2026-11-29 15:19 UTC] **Q-Pi24 verdict (real Pi, LIBERO-10, 30° orbit, 100 episodes): the domain-randomised BC viewpoint head.**
- **(a) board BCvp 66.0 vs. board dagger2 6.0, +60.0 [+47, +73] → SUPPORTED.**
- **(b) board 66.0 vs. sim 68.0, −2.0 [−10, +6] → SUPPORTED.**
- **(c) board BCvp − board vp (DAgger, Q-Pi21):** 66 vs. 61, +5 [−5, +15]. The board reproduces P-BCVP: teacher-driven BC is at least as good as DAgger for viewpoint, on hardware.
- **Beyond success:**
  - **Failure phases** (board BCvp / board vp / sim BCvp): no-close 13 / 13 / 10, no-lift 5 / 8 / 6, drop 4 / 3 / 5, place 12 / 15 / 11.
  - **Board timing:** encode 15.7 ms, head 30.2 ms, round trip 73.5 ms; 18.5% two-step decisions, as in Q-Pi21 / Q-Pi23.
- **The restated viewpoint claim ("perturbed-teacher distillation") is now board-confirmed.**

**Q-Pi25 (pre-registered now, g282; the Pi is free): the appearance fix on a second suite on the board.** Object app head `t2_obj_dagger3app` vs. its equal-data control `t2_obj_dagger3` on the 60 held-out LIBERO-Plus Object sensor-noise + background tasks of P-APP.
- **Sim:** 86.7 vs. 73.3.
- **Setup:** extended text table (`g282_names.json`, 40 + 60); the arms alternate in blocks of 15 tasks; hardware-in-the-loop.
- **Rules:**
  - **(a)** board app − board ctl, paired CI > 0;
  - **(b)** board app within 10 of sim (86.7);
  - per-category and failure-kind breakdown reported.
- About 3.5 h; it will end after the 24 h window, and its verdict is recorded when complete.
[2026-11-29 15:22 UTC] **P-CFBC verdicts (Object; cfbc = π0.5-driven rollouts with counterfactual queries, bcsw = plain π0.5-driven rollouts; equal episodes):**
- **(a) in-harness swap (100 episodes): 2 vs. 2, +0 [−3, +3] → NOT SUPPORTED.**
- **(b) official LIBERO-PRO object swap (50 episodes): 2 vs. 0, +2 [0, +6].** This is the first non-zero official-swap success of any of our students (P-SWAP 0, P-GND 0, P-CFQ2 0), but not significant.
- **(c) no harm at 10 cm/s (400 episodes): cfbc 79.8 vs. d3 83.5, −3.7 [−7.8, +0.2] → NOT SUPPORTED (strict).** bcsw shows the same drop (−3.7 [−8.0, +0.3]), so swap-round data, not the counterfactual, costs a few belt points.
- **(d) beyond success:**
  - **The counterfactual-driven teacher data are clearly more identity-correct:** labels toward the target 31.4% vs. 20.0%, toward the old place 35.1% vs. 55.8%. π0.5's own success while collecting 19.2% vs. 7.2%.
  - **The student moves in the same direction:** first close on the target 22 vs. 16 / 100. But it converts no more of those into successes. No-lift failures are higher, 8 vs. 4.
- **Reading:** the strongest identity signal we produced, π0.5 driving with counterfactual queries, is itself only 19% successful on swaps. A student distilled from it reaches the target first more often but stays at ~2%.

**P-PHASE-VP verdict (LIBERO-10, 30°, 100 episodes per arm): A 67 vs. B 69, −2 [−15, +12] → NOT SUPPORTED, as predicted.**
- Both phase splits score like both parents (vp 61, BCvp 68).
- Failure kinds differ: A has more no-lift (17 vs. 9), B more place (11 vs. 3).
- At 10 cm/s: A +7.0 [+1, +14] vs. d3, B +3.5.
- **So the Object result ("on-policy labels matter after the first close") does not generalise to rotation.** It holds where the student's grasps differ from the teacher's (Object layout), not as a general rule.

**Identity under position swaps, summary of six methods:**
- data: P-SWAP;
- architecture: P-TSA;
- attention supervision: P-GND;
- teacher labels on student states: P-CFQ2;
- counterfactual teacher rollouts: P-CFBC;
- plus the teacher-level counterfactual (P-CFQ2 H2 ✓).

None gives a Pi-scale student significant swap success. The diagnosed cause is the teacher: π0.5's swap behaviour is location-anchored. Its best corrected version reaches 17-19%. A student distilled from it inherits the direction (target-first grasps up to 22%) but not the success. **For the report: identity under swaps is bounded by the teacher with every label source we tried. A real fix needs a teacher with identity grounding, e.g. a stronger VLA or an RL-trained privileged expert, outside this project's budget.**
[2026-11-29 15:23 UTC] **P-BCAPP (pre-registered now, g283; all 4 GPUs idle): the proper baseline for the third fix, appearance** (Spatial; board-confirmed in Q-Pi22, 85 vs. 45).
- **Collection:** the identical 305 P-APP Spatial job lines (`g262c`, LIBERO-Plus even-id noise / background tasks, 2 episodes each) with `--takeover 0,0` (π0.5 drives and labels) → `dagger_bcapp_Sp`. LIBERO-Plus env via `rt_run_plus.sh`.
- **Head:** `t2_ours_dagger3bcapp` = r1 + r2 + bcapp, `--tk_filter 0`, `--task_text` (same map as P-APP).
- **Eval:** the 60 held-out odd-id noise / background tasks (as P-APP / Q-Pi22) and 10 cm/s (400 episodes).
- **Rules:**
  - **(a)** app − BCapp on the 60 held-out tasks, paired CI > 0;
  - **(b)** BCapp − ctl (45.0) reported;
  - **(c)** no harm at 10 cm/s vs. ctl, lower bound > −5;
  - failure kinds (no-lift vs. after-lift) reported. P-APP's gain was mostly removed failed lifts, an *execution* failure, so the P-PHASE logic predicts a DAgger edge here.
- **Prediction:** app > BCapp, because the appearance fix acts on grasp execution, where on-policy labels mattered for Object layout. This would make appearance the case where the DAgger part is needed.
- **Timing:** ~5 h; ends after the 24 h window, and the verdict is recorded when complete.
[2026-11-29 16:40 UTC] **User re-set the 24-hour goal** (window to ~2026-11-30 16:40 UTC), adding: "keep testing on harder benchmarks and tasks in pi board". Hourly checks continue (cron 81140984).
- **Board plan, in order, each pre-registered before launch:**
  1. Q-Pi25 (running): appearance fix on Object.
  2. Q-Pi26: the official LIBERO-Plus benchmark on the board with the *fixed* heads instead of dagger2 (Q-Pi19 baseline 48.3 on the same 120 tasks).
  3. Harder board tasks beyond LIBERO-Plus / PRO categories: combined perturbations (camera + noise), LIBERO-10 long-horizon under the moving belt.
[2026-11-29 16:41 UTC] **Q-Pi26 (pre-registered now, g284; starts after Q-Pi25): the official LIBERO-Plus benchmark on the real Pi with the fixed deployment heads.**
- **Tasks:** the Q-Pi19 tasks (6 non-language categories × 5 × suite) for Spatial, Object and LIBERO-10, same seed / init state / extended text table.
- **Heads, one per suite (the best board-confirmed fix):**
  - Spatial: `t2_ours_dagger3app` (appearance);
  - Object: `t2_obj_dagger3app` (appearance);
  - LIBERO-10: `t2_l10_dagger3bcvp` (viewpoint, BC).
  - Goal has no fix and is not re-run.
- **Comparator:** the Q-Pi19 board dagger2 heads on the same tasks (paired by task).
- **Contamination check, done before data:** 1 Spatial and 7 Object Q-Pi19 tasks are among the P-APP training tasks (same task id). **The primary analysis excludes these 8 (82 tasks)**; all 90 are reported too.
- **Rules:**
  - **(a)** board fixed − board dagger2 over the 82 tasks, paired CI > 0;
  - **(b)** per category, reported. Prediction: gains on sensor noise and background (Spatial / Object), and camera (LIBERO-10); no change on light / robot initial state.
  - **(c)** failure kinds and decision delays vs. Q-Pi19.
[2026-11-29 16:42 UTC] **P-CSHIFT-PH (pre-registered now; analysis only, light sim jobs): a coverage account of when DAgger beats teacher-driven BC.**
- **Claim to test:** DAgger's advantage equals how much of the student's *test-time* state mass lies outside the teacher-driven data's support. Our results suggest that mass sits in the execution phase for Object layout, and nowhere for viewpoint.
- **Measure:** `cov_shift.py`, extended to split frames at the first gripper-close: test frames recorded from the lr and BClr heads at the 8 cm cells (20 episodes each, seed 9100) vs. the training rounds lr1 (DAgger) and bclr1 (BC). Median nearest-training-frame distance, pre-close and post-close separately.
- **Predictions (fixed now):**
  - **(i)** post-close test frames are closer to lr1 than to bclr1, by more than pre-close frames are (Object; P-PHASE located the gain there);
  - **(ii)** for LIBERO-10 viewpoint (existing `cshift/` frames), no phase shows lr-side (vp3) advantage. Pre-close already favoured bcvp3, 51-54 vs. 61-66.
- **If (i) fails,** the coverage account does not explain the Object DAgger edge, and the edge would be about label *quality* on student states rather than coverage.
[2026-11-29 16:47 UTC] **P-CSHIFT-PH result** (`cov_shift_phase.py`; median nearest-training-frame distance, agentview features; test frames from 20 episodes per head):

| Test frames | pre-close → DAgger round | pre-close → BC round | post-close → DAgger round | post-close → BC round |
|---|---|---|---|---|
| Object 8 cm, lr head | 22.5 | 22.7 | **23.8** | 25.1 |
| Object 8 cm, BClr head | 22.2 | 22.4 | **24.2** | 25.9 |
| LIBERO-10 30°, vp head | 54.7 | **47.2** | 71.1 | **56.9** |
| LIBERO-10 30°, BCvp head | 58.2 | **50.3** | 71.7 | **54.3** |

- **(i) supported (descriptive; no CI was pre-registered).** On Object, the DAgger round's extra coverage is confined to the execution phase: post-close gap 1.3-1.7 vs. pre-close 0.2. This holds for test frames of *either* head.
- **(ii) supported.** Under rotation, the teacher-driven round covers test states better in *both* phases, most of all after the close (14-17).
- **Mechanism, now consistent across five results** (P-BCVP, P-BCLR, P-PHASE, P-PHASE-VP, this): on-policy (DAgger) collection helps exactly where the student's test states fall outside the teacher's own rollouts. On Object layout that is grasp execution; under rotation it is nowhere, because the robust teacher's rotated rollouts already cover the student.
- **A usable decision rule:** measure test-to-training coverage per phase *before* paying for DAgger queries.
- **Limit:** the distances are in the student's own encoder space, and the post-close effect is small (~6%). A CI over episodes is the next check if this goes into the report.
- [16:47] **Episode-level CI for P-CSHIFT-PH (i)** (`cov_shift_phase_ci.py`, 20 test episodes per head, cluster bootstrap).
  - Post-close minus pre-close coverage gap: lr head +0.18 [−1.57, +1.89]; BClr head +0.58 [−1.44, +2.43].
  - The direction holds for both heads, **but the CI includes 0**. The frame-pooled medians overstated the precision. The coverage account stays a *descriptive* mechanism, not an established one; it is kept out of PI_RESULTS.
[2026-11-29 17:28 UTC] **P-BCAPP rule (a), complete (60 held-out LIBERO-Plus Spatial noise / background tasks, paired by task): app (DAgger) 81.7 vs. BCapp (π0.5 drives, student copies) 91.7, −10.0 [−20.0, −1.7] → NOT SUPPORTED, and reversed: teacher-driven BC is significantly *better*.**
- **(b) BCapp − ctl: 91.7 vs. 45.0, +46.7 [+35, +58].**
  - background: app 87, BCapp 97, ctl 63;
  - sensor noise: 77 / 87 / 27.
- **Beyond success:**
  - **Failures** (no-lift / after-lift): app 2 / 9, BCapp 1 / 4, ctl 18 / 15. BC removes after-lift failures more completely.
  - **BC used 35% fewer frames:** 65,289 vs. 99,716. π0.5 finishes faster; it succeeded in 70.8% of its own perturbed rollouts.
- **My prediction (a DAgger edge, because the fix acts on grasp execution) was wrong.** The P-PHASE logic does not transfer: under appearance perturbations, π0.5's own rollouts contain *better-executed* grasps to copy, and the student's own states add nothing.
- **Across all three fixes the proper baseline now reads:**

  | Fix | DAgger | BC from perturbed teacher | DAgger − BC |
  |---|---|---|---|
  | viewpoint | 61 | 68 | −7 [−19, +5] |
  | layout | 76 | 65 | +11 [−2, +23] |
  | appearance | 81.7 | 91.7 | **−10 [−20, −2]** |

- **For the report:** the method is **distillation from perturbed teacher rollouts**. On-policy DAgger collection is never significantly better and is significantly worse once. It also costs more teacher queries, and BC data are 20-35% smaller.
- (c) no harm at 10 cm/s is running (12 / 40).

**Q-Pi27 (pre-registered now; starts after Q-Pi26): the BCapp head on the real Pi.**
- Same 60 tasks, extended text table and block alternation as Q-Pi22.
- Arms: BCapp vs. the board app head (DAgger); the Q-Pi22 board ctl stays the reference.
- **Rules:**
  - **(a)** board BCapp − board app, paired CI reported (the board version of P-BCAPP (a));
  - **(b)** board BCapp within 10 of sim (91.7).
- [17:29] Q-Pi27 runs the BCapp head only (60 board episodes, `g285.sh`, queued behind Q-Pi26). Its comparator for (a) is the Q-Pi22 board app arm on the same tasks (time-separated, as in Q-Pi24).
[2026-11-29 17:51 UTC] **Q-Pi25 verdict (real Pi, 60 held-out LIBERO-Plus Object tasks, 30 noise + 30 background, paired by task):**
- **(a) board app 86.7 vs. board ctl 71.7, +15.0 [+5.0, +26.7] → SUPPORTED.**
- **(b) board app vs. sim app: 86.7 vs. 86.7, +0.0 [−8.3, +8.3] → SUPPORTED.** Board ctl vs. sim ctl −1.7.
- **Per category** (board app / ctl, sim app / ctl): background 93 / 67, 97 / 77; sensor noise 80 / 77, 77 / 70. On Object the gain is mostly background.
- **Beyond success:**
  - failures (no-lift / after-lift): board app 2 / 6, board ctl 5 / 12; sim app 1 / 7, sim ctl 8 / 8;
  - board compute: encode 15.8 ms, head 31.1 ms, round trip 74.5 ms; 25-27% two-step decisions (LIBERO-Plus scenes), equal across arms.
- **The appearance fix is now board-confirmed on two suites** (Spatial +40, Object +15). Q-Pi26 (official LIBERO-Plus with the fixed heads) starts now.
[2026-11-29 17:53 UTC] **P-BCMIX (pre-registered now, g286; GPUs idle): does the better method (teacher-driven BC) fix the board-confirmed composition failure?**
- **Background:** the mixed DAgger head lost its layout gain on the board (Q-Pi23: 50 vs. 48 at 8 cm). Teacher-driven BC matched or beat DAgger for each single fix (P-BCVP / P-BCLR / P-BCAPP).
- **Collection:** the identical 40 P-MIX LIBERO-10 job lines (`g268c`: 10 viewpoint, 10 layout, 10 jump, 10 clean) with `--takeover 0,0` (π0.5 drives and labels) → `dagger_l10_bcmix3`.
- **Head:** `t2_l10_dagger3bcmix` = r1 + r2 + bcmix3, `--tk_filter 0`.
- **Eval:** the g268 cells (30°, 8 cm, unshifted, 10 cm/s).
- **Rules:**
  - **(a)** BCmix − mix (DAgger) at 8 cm, CI > 0 (layout is where the mixed DAgger head failed on the board);
  - **(b)** BCmix − mix at 30°, CI reported;
  - **(c)** no harm at 10 cm/s vs. d3, lower bound > −5;
  - first close at the old position (mix 37%) reported.
- **If (a) holds,** Q-Pi28 puts BCmix on the board at both cells.
[2026-11-29 17:55 UTC] **P-BCAPP rule (c), no harm at 10 cm/s (400 episodes): BCapp 65.0 vs. ctl 61.5, +3.5 [0.0, +7.3] → SUPPORTED** (app DAgger +2.0). P-BCAPP complete: (a) reversed (BC significantly better), (b) +46.7, (c) ✓.
[2026-11-29 19:28 UTC] **P-BCSCALE (pre-registered now, g287; GPUs 1-3 idle; existing data): how few teacher rollouts does perturbed-teacher distillation need?** The method claim now includes "cheaper than DAgger"; this measures it.
- **Arms:** BC appearance heads (Spatial) trained on r1 + r2 + a seeded 25% (76 jobs) or 50% (152 jobs) subset of the 305 bcapp jobs; same recipe, `--tk_filter 0`.
- **Eval:** the same 60 held-out tasks.
- **Reference points** (same tasks): BCapp 100% = 91.7 (65,289 frames, 610 teacher rollouts); app DAgger 81.7 (99,716 frames); ctl 45.0.
- **Rules:**
  - **(a)** BC-25% − app DAgger, CI reported: "a quarter of the teacher rollouts matches DAgger" if the lower bound is > −5;
  - **(b)** BC-50% − BC-100%, CI reported;
  - both reported with teacher queries per percentage point gained over ctl.
[2026-11-29 20:28 UTC] **Q-Pi26 verdict (real Pi, official LIBERO-Plus, Q-Pi19 tasks for Spatial / Object / LIBERO-10, fixed heads vs. Q-Pi19 dagger2, paired by task):**
- **(a) primary, 82 tasks not used in training: fixed 65.9 vs. dagger2 50.0, +15.9 [+6.1, +26.8] → SUPPORTED.** All 90 tasks: 67.8 vs. 48.9, +18.9 [+8.9, +28.9].
- **(b) per category** (fixed / dagger2 successes on the primary tasks):

  | Suite | Background | Camera | Light | Objects | Robot init | Sensor noise |
  |---|---|---|---|---|---|---|
  | Spatial | 4/4 | **4/1** | 5/4 | 3/3 | 4/4 | **2/0** (n 4) |
  | Object | 1/0 (n 1) | **5/3** | 5/5 | 2/2 | 3/3 | 2/2 (n 2) |
  | LIBERO-10 | 1/1 | **3/1** | 2/2 | 3/2 | 5/4 | 0/0 |

  - The largest gain is the **camera category in all three suites** (12 vs. 5).
  - My prediction placed camera gains only on LIBERO-10 (the viewpoint head). The Spatial and Object *appearance* heads also gained on camera, so appearance-perturbed training transfers to LIBERO-Plus's camera shifts.
  - Sensor-noise and background gains are partly hidden: the contamination exclusion removed 7 of the Object noise / background tasks.
  - Light and robot-init: unchanged, as predicted.
- **(c) failures:** no-lift 12 vs. 18, after-lift 16 vs. 23. Board compute is equal: head 31.4 vs. 32.0 ms, round trip 74.5 vs. 75.2 ms.
- **On the hardest public benchmark, on the real Pi, the deployable fixed heads gain +16 points over the distilled baseline.** Q-Pi27 (BC appearance head on the board) starts now.
[2026-11-29 20:30 UTC] **Q-Pi28 (pre-registered now, g288; starts after Q-Pi27): the LIBERO-Plus *language* category on the real Pi**, the one category never run on the board.
- **Tasks:** the 15 language tasks per suite of the g256 sample (60 tasks). Instructions are paraphrased or extended, e.g. "could you put the black bowl thats next to the ramekin onto the plate".
- **Setup:** dagger2 heads with an extended text table: 40 + the 60 exact instructions, embedded on GS11 with the same CLIP RN50 (`g288_names.json`).
- **Sim reference** (same tasks, ours / π0.5): Spatial 12 / 15, Object 13 / 13, Goal 8 / 12, LIBERO-10 8 / 14 of 15; ours 41 / 60 in total.
- **Rules:**
  - **(a)** board − sim (ours), paired, within 10;
  - **(b)** board vs. sim π0.5 (54 / 60) reported per suite;
  - **(c)** failure kinds.
- **Deployment caveat (stated now):** the board looks up precomputed sentence embeddings, so a truly *new* instruction needs the CLIP text encoder on the Pi CPU. Its cost is not measured. Measuring it needs open_clip on the Pi, which needs the user's OK to install.
[2026-11-29 20:31 UTC] **P-BCSCALE verdicts (60 held-out LIBERO-Plus Spatial tasks, paired):**

| Head | Score |
|---|---|
| ctl | 45.0 |
| DAgger app (99,716 labelled frames) | 81.7 |
| BC 25% (76 jobs, ~15.6k frames) | 73.3 |
| **BC 50% (152 jobs, ~32.0k frames)** | **91.7** |
| BC 100% (305 jobs, 65.3k frames) | 91.7 |

- **(a) BC-25% − DAgger: −8.3 [−16.7, 0.0] → NOT SUPPORTED** (lower bound below −5): a quarter is not enough.
- **(b) BC-50% − BC-100%: 0.0 [−8.3, +8.3].** Saturated at half. BC-25% − BC-100% = −18.3 [−30, −8].
- **Failures** (no-lift / after-lift): BC-25% 7 / 9; BC-50% 0 / 5.
- **Cost reading:** half the teacher rollouts (~32k teacher-labelled frames, about a third of DAgger's 100k) give the full BC result, which is 10 points above DAgger. The curve rises steeply between 25% and 50%, then is flat.
- **For the report:** perturbed-teacher distillation reaches its plateau with ~3× fewer teacher queries than the DAgger round it replaces (one data set, one suite).
[2026-11-29 20:33 UTC] **P-BCMIX verdicts (LIBERO-10; BCmix = teacher-driven BC on the P-MIX jobs vs. mix = DAgger on the same jobs):**
- **(a) 8 cm: BCmix 49 vs. mix 58, −9 [−22, +3] → NOT SUPPORTED.** The layout memorisation is the same: first close nearer the old position 37.4 vs. 37.0%. BC does not fix the composition failure for layout. As a single fix, layout was the one where DAgger led (+11).
- **(b) 30°: BCmix 64 vs. mix 49, +15 [+3, +27].** The mixed BC head reaches the full single-factor viewpoint level (vp 61, +3 [−14, +19]): the never-closing failures drop from 28 to 12.
- **(c) 10 cm/s: +4.0 [−3, +11] vs. d3 → SUPPORTED.** Unshifted: 96 vs. 93.
- **Reading:** composition follows the single-factor pattern. Perceptual factors (viewpoint) compose under BC at a quarter dose. Layout needs on-policy labels (or more dose) in both BC and DAgger form.
- **A principled hybrid follows from the evidence:** teacher rollouts for perceptual factors plus student-driven labels for layout, in one round. Proposal only, to be pre-registered with its own rule.
- No board run follows, since (a) gated Q-Pi28-BCmix. The board slot goes to the language category (Q-Pi28, queued).
[2026-11-29 20:34 UTC] **P-HYB (pre-registered now, g289; GPUs idle; existing data): a factor-wise hybrid round.** The evidence says perceptual factors are best learned from teacher rollouts (BC) and layout from student-driven labels (DAgger).
- **Data:** the same 40 P-MIX jobs, taking for each job the file from the matching source: the 10 layout jobs from the DAgger round (mix3); the 10 viewpoint, 10 jump and 10 clean jobs from the BC round (bcmix3). Equal jobs, no new teacher queries.
- **Head:** `t2_l10_dagger3hyb` (r1 + r2 + hyb3, `--tk_filter 0`); g268 cells.
- **Rules (both needed for "the hybrid composes"):**
  - **(a)** hyb − mix at 30°, CI > 0 (keeps BC's viewpoint gain);
  - **(b)** hyb − BCmix at 8 cm, CI > 0 (keeps DAgger's layout edge);
  - **(c)** no harm at 10 cm/s vs. d3, lower bound > −5.
- **If (a) and (b) hold,** Q-Pi29 puts it on the board at both cells.
[2026-11-29 21:36 UTC] **P-HYB verdicts (LIBERO-10; hybrid = layout jobs from the DAgger round + the rest from the BC round):**
- **(a) 30°: hyb 63 vs. mix 49, +14 [+1, +28] → SUPPORTED.** It equals BCmix (64).
- **(b) 8 cm: hyb 57 vs. BCmix 49, +8 [−5, +22] → NOT SUPPORTED** (CI includes 0). It equals mix (58).
- **(c) 10 cm/s: +4.0 [−3.5, +12] vs. d3 → SUPPORTED.** Unshifted 96 / 95.
- **"The hybrid composes" needed (a) and (b): NOT SUPPORTED by the strict rule.**
- **Descriptively the hybrid takes the better point estimate of the two parents on each cell** (63 ≈ 64 at 30°, 57 ≈ 58 at 8 cm), with failure profiles to match:
  - at 30°, no-close 16 (BCmix 12, mix 28);
  - at 8 cm, first close at the old position 38% (both parents 37%).
- **What it means:** the factor-wise source choice is free, needing no extra teacher queries, and loses nothing on either cell. But the layout cell itself stays at ~57 for every mixed round, against the full-dose single-factor 76 (sim) / 66 (board). So layout needs *dose*, not a different source.
- No board run follows (gated by (b)).
[2026-11-29 21:36 UTC] **P-HYB2 (pre-registered now, g290; GPUs idle; existing data): does layout need dose inside a single mixed round?**
- **Data:** like P-HYB (layout from DAgger, viewpoint + jump from BC), but the 10 *clean* jobs are replaced by 10 layout-DAgger jobs from the P-LR-L10 round (`dagger_l10_lr3`, same seeds / tasks as the replaced jobs). The layout dose goes from 25% to 50% of the round, with equal total jobs (40).
- **Head:** `t2_l10_dagger3hyb2`; g268 cells.
- **Rules:**
  - **(a)** hyb2 − hyb at 8 cm, CI > 0;
  - **(b)** at 30°, hyb2 − hyb lower bound > −5 (no viewpoint loss);
  - **(c)** no harm at 10 cm/s vs. d3.
- **If (a) and (b) hold,** hyb2 is the single-head candidate for the board (Q-Pi29, both cells).
[2026-11-29 21:53 UTC] **Q-Pi27 verdict (real Pi, 60 held-out LIBERO-Plus Spatial tasks): the teacher-driven BC appearance head.**
- **(a) board BCapp 90.0 vs. board app (DAgger, Q-Pi22) 85.0, +5.0 [0.0, +11.7]** (reported; point estimate in BC's favour, as in sim).
- **(b) board 90.0 vs. sim 91.7, −1.7 [−8.3, +3.3] → SUPPORTED.**
- **Board BCapp − board ctl: +45.0 [+31.7, +58.3].**
- **Per category** (board BCapp / app / ctl): background 97 / 90 / 53; sensor noise 83 / 80 / 37.
- **Failures:** no-lift 3, after-lift 3 (board app: 3 / 6).
- **Board compute:** encode 15.8 ms, head 32.6 ms, round trip 75.7 ms; 34% two-step decisions (LIBERO-Plus scenes).
- **All three proper-baseline heads are now on the board:** viewpoint BC 66 (vs. DAgger 61), appearance BC 90 (vs. DAgger 85), layout DAgger 66 (BC not run on the board). **The restated method is board-confirmed on two of three fixes.** The board is free for Q-Pi28 (language), which starts now.
[2026-11-29 22:39 UTC] **P-HYB2 verdicts (LIBERO-10, 50% layout dose):**
- **(a) 8 cm: hyb2 60 vs. hyb 57, +3 [−9, +14] → NOT SUPPORTED.** The interim at 80 episodes, +7.5, regressed.
- **(b) 30°: 59 vs. 63, −4 [−14, +6] → NOT SUPPORTED.**
- **(c) 10 cm/s: +9.5 [+3, +16.5] vs. d3 → SUPPORTED.**
- First close at the old position: 34% (hyb 38%).

**Correction to my reasoning (progress review 51 and the P-HYB note):** I compared the mixed rounds' 8 cm score (~57) with **Object's** single-factor layout head (76). The right comparator is **LIBERO-10's** single-factor layout head at 8 cm: **59** (g250 lr). Against it:
- mix 58, BCmix 49, hyb 57, hyb2 60 (hyb2 − lr = +1 [−9, +11]);
- in simulation, every DAgger-based mixed round already matches the single-factor layout head on LIBERO-10.

So there is **no layout composition loss in simulation on LIBERO-10**, and "layout needs dose" was a misreading. P-HYB2 tested a non-problem, and its (a) result is consistent with that. The composition loss that remains real is the board one: Q-Pi23, board mix 50 vs. board lr 66 at 8 cm. That is a *board-vs-sim* gap for the mixed head at 8 cm (−8 vs. sim) that the single-factor lr head did not show (Q-Pi18 board +7 vs. sim). The next useful board test is the hybrid (hyb, best sim on both cells) at 8 cm on the board, to see whether the gap is specific to the DAgger mix. Pre-registered as Q-Pi29 after Q-Pi28.
[2026-11-29 22:39 UTC] **Q-Pi29 (pre-registered now, g291; starts after Q-Pi28): the P-HYB head on the real Pi** (LIBERO-10, the Q-Pi23 cells, 100 episodes each, cells alternating).
- **Rules:**
  - **(a)** board hyb at 8 cm within 10 of sim hyb (57). This tests whether the Q-Pi23 board-vs-sim gap (−8) is specific to the DAgger mix.
  - **(b)** board hyb − board mix at 30° (Q-Pi23: 47), CI > 0.
  - **(c)** reported: vs. the board single-factor heads (lr 66, vp 61, BCvp 66).
[2026-11-29 22:41 UTC] **P-COMB (pre-registered now, g292; GPUs idle): harder combined perturbations, and whether failure modes compose independently.** LIBERO-10.
- **Cells:**
  - **C1:** 30° camera orbit + moving belt at 10 cm/s;
  - **C2:** C1 + camera pixel noise σ = 0.03.
- **Heads:** dagger2, d3, vp (DAgger viewpoint), BCvp, mix, BCmix, hyb. 100 episodes per head and cell (seeds 5000-8000 × 10 tasks × ...).
- **Rules:**
  - **(a)** BCvp − dagger2 at C1 and at C2, CI > 0 (the board-confirmed fix survives the harder combination).
  - **(b) Independence test**, per head: predicted C1 success under independent failure modes = s(30°) × s(10 cm/s) / s(unperturbed), from the existing single-perturbation cells. Reported: observed − predicted, with CI. A negative interaction means the perturbations compound beyond independence.
  - **(c)** reported: the ranking of the seven heads at C2, and failure phases.
- **Prediction:** viewpoint heads keep most of their gain at C1. The interaction is negative for heads trained without the belt in their perturbed data (vp and BCvp collections did include belt speeds 0 / 5 / 10, so near-independence is expected for them).
[2026-11-29 23:16 UTC] **Q-Pi28 verdict (real Pi, LIBERO-Plus *language* category, 60 tasks = 15 per suite, dagger2 heads, exact paraphrased instructions via the extended text table):**
- **(a) board 65.0 vs. sim 68.3, −3.3 [−10.0, +3.3] → SUPPORTED** (within 10). Per-task outcome agreement board / sim: 93%.
- **(b) board vs. sim π0.5: 65.0 vs. 90.0, −25.0 [−36.7, −13.3].** Per suite (board / sim ours / π0.5, of 15): Spatial 11 / 12 / 15, Object 13 / 13 / 13, Goal 8 / 8 / 12, LIBERO-10 7 / 8 / 14.
- **(c) failures:** board no-lift 7, after-lift 14 (sim 9 / 10). Compute: head 30.7 ms, round trip 73.8 ms.
- **Reading:**
  - The board reproduces the simulator on language too. **All seven LIBERO-Plus categories have now been run on the Pi.**
  - Language is where π0.5's 3B VLM helps most on Goal and LIBERO-10 (−4 / −7 tasks), not on Object. The student's frozen CLIP sentence vector + FiLM handles object-noun paraphrases but not multi-step or goal rewordings.
  - The board still needs the text encoder offline (caveat in Q-Pi28's pre-registration).
- Q-Pi29 (hybrid head) starts now.
[2026-11-29 23:17 UTC] **P-BCLANG (pre-registered now, g293; GPUs mostly idle): can perturbed-teacher distillation close the language gap that Q-Pi28 found on the board** (Goal −4, LIBERO-10 −7 tasks vs. π0.5)?
- **Collection:** π0.5 drives (`--takeover 0,0`) on 150 even-id LIBERO-Plus *language* tasks per suite (Goal, LIBERO-10; seeded; none of the 30 evaluation tasks), 2 episodes each, LIBERO-Plus env. π0.5 sees the paraphrased instruction.
- **Two heads per suite on the identical data:**
  - **BClang:** conditioned on the exact paraphrase (new `--task_text_raw 1`; paraphrases embedded with the same CLIP RN50);
  - **BCbase:** conditioned on the base instruction.
  - This isolates the effect of training on paraphrased *text* from the effect of more teacher data.
- **Eval:** the 30 Q-Pi28 language tasks (Goal 15 + LIBERO-10 15), 3 init states each (90 episodes per head).
- **Rules:**
  - **(a)** BClang − BCbase, paired by task / init, CI > 0;
  - **(b)** BClang vs. the sim dagger2 heads on the same tasks (8 / 15, 8 / 15 at init 0) and π0.5 (12 / 15, 14 / 15), reported.
- **Prediction:** a modest (a). The frozen CLIP sentence vector limits how much paraphrase training can teach. If (a) fails, the language gap is in the text encoder, not in the data.
- **If (a) holds,** a board run with the extended text table follows (Q-Pi30).
[2026-11-30 01:07 UTC] **P-COMB verdicts (LIBERO-10; C1 = 30° camera + 10 cm/s belt, C2 = C1 + pixel noise 0.03; 100 episodes per head and cell):**
- **(a) BCvp − dagger2: C1 50 vs. 14, +36 [+19, +52]; C2 49 vs. 11, +38 [+25, +51] → SUPPORTED.** The board-confirmed viewpoint fix survives the harder combination.
- **(b) independence test** (observed C1 − s(30°) × s(10 cm/s) / s(unperturbed), bootstrap over all four cells):

  | Head | C1 | C2 | Predicted C1 | Observed − predicted |
  |---|---|---|---|---|
  | dagger2* | 14 | 11 | 4.0 | +10.0 [+2.9, +18.1] |
  | d3 | 14 | 10 | 10.0 | +4.0 [−4.0, +12.8] |
  | vp | 52 | 51 | 44.1 | +7.9 [−5.6, +21.0] |
  | BCvp | 50 | 49 | 45.8 | +4.2 [−9.2, +16.5] |
  | mix | 34 | 39 | 38.7 | −4.7 [−17.3, +7.8] |
  | BCmix | 42 | 44 | 43.0 | −1.0 [−13.5, +11.0] |
  | hyb | 37 | 40 | 44.1 | −7.1 [−19.5, +5.1] |

  \*dagger2's s(30°) is its board value (Q-Pi21, 6), and its s(10 cm/s) and s(0) are d3's cells, so that row is approximate.
  - **Rotation and belt motion compose as independent failure sources**, with no significant compounding for any properly measured head. Each head's combined success is predictable from its single-perturbation successes.
  - **Pixel noise 0.03 adds nothing on top** (C2 ≈ C1 for every head).
- **(c) ranking at C2:** vp 51, BCvp 49, BCmix 44, hyb 40, mix 39, dagger2 11, d3 10. The single-factor viewpoint heads beat every mixed head under the combination: the mixed heads' smaller viewpoint dose costs more than their jump / layout data buys here.
- **Failure phases at C1:**
  - BCvp: no-close 16, no-lift 17, drop 5, place 12;
  - vp: 11 / 19 / 11 / 7;
  - hyb: 27 / 25 / 8 / 3;
  - dagger2: 54 / 23 / 4 / 5.
  - The viewpoint fix removes the never-closing failures (54 → 11-16). The remaining failures are grasp execution on a moving object under rotation.
- **Practical rule:** for a known deployment, predict combined-perturbation success as the product of single-perturbation success ratios, and pick the head with the best product.
[2026-11-30 01:08 UTC] **Q-Pi30 (pre-registered now, g294; starts after Q-Pi29): a harder combined task on the real Pi.** The BC viewpoint head at C1 (30° camera + moving belt 10 cm/s), LIBERO-10, the P-COMB cells, 100 episodes, hardware-in-the-loop.
- **Rules:**
  - **(a)** board within 10 of sim (50);
  - **(b)** board − the independence prediction from the *board* single-perturbation values (BCvp 30° = 66 on the board; 10 cm/s and unperturbed from sim), reported.
- This tests whether the multiplicative rule transfers to hardware, where the moving belt also stresses the board's decision delay.
[2026-11-30 02:05 UTC] **P-BCLANG verdict (30 held-out LIBERO-Plus language tasks, Goal + LIBERO-10, 3 init states each; task-cluster bootstrap):**
- **(a) BClang 81.1 vs. BCbase 61.1, +20.0 [+5.6, +35.6] → SUPPORTED.**
  - Goal: 80.0 vs. 55.6 (+24.4);
  - LIBERO-10: 82.2 vs. 66.7 (+15.6).
  - Same teacher rollouts in both heads; only the instruction text used in training differs.
- **(b) init state 0 vs. the earlier references** (of 15): Goal BClang 14, BCbase 9, dagger2 8, **π0.5 12**; LIBERO-10 BClang 12, BCbase 9, dagger2 8, π0.5 14. **On Goal the 12M student now exceeds its 3B teacher on paraphrased instructions** (n 15, descriptive).
- **Generalisation check:** none of the 30 evaluation instructions appears verbatim among the 294 training paraphrases, so the gain is on *unseen* phrasings.
- **Failures:** BClang no-lift 5, after-lift 12; BCbase 16 / 19 (90 episodes each). Paraphrase conditioning removes failed lifts, i.e. the student now executes the intended task instead of a wrong one.
- **My prediction (small effect, frozen CLIP limits it) was wrong.** The frozen sentence embedding carries enough of the paraphrase; what was missing was training on paraphrased *text* with teacher actions. This is perturbed-teacher distillation applied to the language channel.

**Q-Pi31 (pre-registered now, g295; starts after Q-Pi30): the BClang heads on the real Pi**, the same 30 tasks × 3 init states (90 episodes), extended text table (40 + 30 evaluation instructions, `g295_names.json`).
- **Rules:**
  - **(a)** board within 10 of sim (81.1);
  - **(b)** board BClang − board dagger2 (Q-Pi28, init state 0), CI reported.
[2026-11-30 02:06 UTC] **P-BCLANG rule (c), added now and pre-registered before data (g296): no harm on the standard instructions.** Paraphrase training could weaken the base-instruction behaviour.
- **Cells:** standard LIBERO Goal and LIBERO-10 with the base instruction, 10 cm/s belt, seeds 5000-8000 × 10 tasks × 5 = 200 episodes per head and suite.
- **Rule (c):** BClang − BCbase, lower bound > −5, per suite. The DAgger round-3 heads are a reference (Goal d3 / LIBERO-10 d3 = 62.5).
[2026-11-30 03:03 UTC] **P-BCLANG rule (c), no harm on standard instructions (10 cm/s):**
- **Goal: BClang 65.6 vs. BCbase 63.8, +1.9 [−2.5, +6.9] → SUPPORTED.** n = 160: Goal tasks 0 and 7 have no free object for the belt and fail at env setup for every head, as in all earlier Goal belt runs.
- **LIBERO-10: BClang 68.0 vs. BCbase 70.0, −2.0 [−9.5, +5.0] → NOT SUPPORTED by the strict bound.**
  - Failure kinds are equal: no-lift 11 / 11, after-lift 53 / 49.
  - Both are above the DAgger round-3 head (BClang vs. d3: +5.5 [+0.5, +10.5]).
- **Reading:** paraphrase training costs nothing detectable on Goal. On LIBERO-10 a small cost cannot be excluded (−2, CI to −9.5), while the paraphrase gain there was +15.6.
[2026-11-30 03:04 UTC] **P-BCALL (pre-registered now, g297; GPUs idle): one deployable Spatial head distilled from π0.5's rollouts under all seven LIBERO-Plus perturbation families**, with the exact benchmark instructions as text. This is the product version of the recipe.
- **Collection:** 40 even-id tasks per category × 7 categories = 280 jobs × 2 episodes, none of the 105 g256 evaluation tasks; π0.5 drives (`--takeover 0,0`), LIBERO-Plus env.
- **Head:** `t2_ours_dagger3bcall` = r1 + r2 + bcall, `--tk_filter 0 --task_text_raw 1` (exact instruction per task, recorded by each job).
- **Eval:** the 105 g256 Spatial tasks (15 per category, init state 0), paired with the existing sim results of dagger2 (ours) and π0.5 on the same tasks.
- **Rules:**
  - **(a)** BCall − dagger2 over the 105 tasks, CI > 0;
  - **(b)** BCall − π0.5, CI reported. "Approaches the teacher" if the lower bound is > −10;
  - **(c)** per category, reported.
  - Prediction: gains on camera, noise, background and language; little on light and robot init.
[2026-11-30 04:25 UTC] **Q-Pi29 verdicts (real Pi, LIBERO-10, the P-HYB head, 100 episodes per cell):**
- **(a) 8 cm: board 46 vs. sim 57, −11 [−21, −2] → NOT SUPPORTED** (outside 10). The board deficit at 8 cm reproduces for the hybrid (board mix −8 in Q-Pi23). It is therefore not specific to the DAgger mix.
- **(b) 30°: board hyb 61 vs. board mix 47, +14 [+3, +26] → SUPPORTED.** Board = sim at 30° (−2).
- **(c) vs. board single-factor heads:** 8 cm −20 [−30, −10] vs. lr (66); 30° −5 [−21, +10] vs. BCvp (66).
- **Beyond success, 8 cm, board vs. sim:**
  - failed lifts 21 vs. 13, place 10 vs. 5; no-close 17 vs. 18; first close at the old position 36% vs. 38%;
  - so the extra board failures happen *after* the hand reaches the right object, in grasp execution.
  - Board timing does not differ between the heads: 2-step decisions 22% (hyb), 18% (mix), 21% (lr); round trip 73 ms for all three.
- **Reading:**
  - Mixed heads lose ~10 points at 8 cm on the board, in grasping, while the single-factor lr head *gains* on the board (+7). With equal latency, the difference is in the heads, not the board path.
  - One hypothesis: the int8 encoder's small feature shifts matter more for a head whose layout behaviour rests on a quarter of the data. Not tested; it would need the board-vs-sim feature-shift probe of Q-Pi12/13.
- **For deployment:** at layout shifts, use the single-factor lr head; at rotation, the hybrid and BC heads hold on the board.
[2026-11-30 04:26 UTC] **P-BOARDGAP (pre-registered now, g298; GPUs partly free): why do mixed heads lose ~10 points at 8 cm on the board while the lr head gains?** Two candidate causes, separable in simulation.
- **Timing:** the board's measured delays are 1 step (78-82%) or 2 steps, while the sim runs used a fixed 2.
  - Arm T: hyb and lr at 8 cm in sim with `--dauto 1 --dd_mix 0.22` (board-like delays, float encoder), 100 episodes each, the Q-Pi29 / Q-Pi18 cells.
- **Encoder numerics:** the real Hailo HEF features in the sim loop (`--npu 1`, fixed delay 2), as in Q-Pi12.
  - Arm N: hyb and lr at 8 cm. It needs the Pi's NPU, so it runs after Q-Pi31 (pre-registered here, launched then).
- **Rules:**
  - **(a)** if hyb_T ≤ 49 (within 3 of board 46) while lr_T ≥ 59, timing explains the gap;
  - **(b)** the same reading for arm N, numerics.
  - Both are reported, with failure phases (board excess was failed lifts).
[2026-11-30 04:53 UTC] **P-BOARDGAP arm T (board-like delays in sim, 8 cm, 100 episodes each):**
- **hyb_T 61** (sim fixed-delay 57; board 46); **lr_T 60** (sim 59; board 66).
- **(a) "timing explains the gap" required hyb_T ≤ 49 → NOT SUPPORTED.** With the board's delay distribution the hybrid scores 61, still +15 [+5, +26] above its board result.
- **Failure profile unchanged by timing:** hyb_T failed lifts 13 (board 21).
- **So the board's shorter, variable delays do not cause the mixed heads' layout loss.** The remaining candidate is the encoder numerics (int8 HEF features), arm N.
- Arm N starts after Q-Pi31, when the Pi's NPU is free; its jobs are pre-registered here (hyb and lr, 8 cm, `--npu 1`, fixed delay 2).
[2026-11-30 05:18 UTC] **P-BCALL verdicts (105 LIBERO-Plus Spatial tasks, 15 per category, init 0, paired with the g256 sim results):**
- **(a) BCall 82.9 vs. dagger2 52.4, +30.5 [+20.0, +41.0] → SUPPORTED.**
- **(b) BCall vs. π0.5 90.5: −7.6 [−13.3, −1.9]** → "approaches the teacher" (lower bound > −10) **NOT SUPPORTED by the strict bound**; the point estimate is within 8. TurboVLA (216M) on the same tasks: 57.1.
- **(c) per category** (BCall / dagger2 / π0.5, of 15):

  | Background | Camera | Language | Light | Layout | Robot init | Sensor noise |
  |---|---|---|---|---|---|---|
  | 12 / 6 / 15 | 8 / 5 / 10 | 13 / 12 / 15 | 15 / 12 / 15 | **14 / 7 / 14** | 11 / 11 / 11 | **14 / 2 / 15** |

  - The gains are where predicted (noise, background, camera, layout).
  - Robot init is unchanged for all three policies.
  - BCall equals π0.5 on layout and robot init, and is within one task on light and sensor noise.
- **Failures:** no-lift BCall 4 / dagger2 22 / π0.5 4; after-lift 14 / 28 / 6. BCall matches the teacher on reaching / grasping; its remaining gap is after the lift.
- **One 12M head, trained once on π0.5's perturbed rollouts with exact instructions (199k frames), goes from 52 to 83 on the hardest public benchmark sample, against 90.5 for the 3B teacher.**

**Q-Pi32 (pre-registered now, g300; starts after P-BOARDGAP arm N): the BCall head on the real Pi**, the same 105 tasks, with an extended text table of the exact instructions.
- **Rules:**
  - **(a)** board within 10 of sim (82.9);
  - **(b)** board BCall − board dagger2 on the overlapping Q-Pi19 Spatial tasks, reported.
[2026-11-30 05:18 UTC] **P-BCALL-2 (pre-registered now, g301; GPUs idle): the same all-family recipe on Object and LIBERO-10** (replication on two more suites before it becomes the deployment recipe).
- **Collection:** 40 even-id tasks per category × 7 per suite, none in g256 (560 jobs × 2 episodes); π0.5 drives.
- **Heads:** `t2_obj_dagger3bcall`, `t2_l10_dagger3bcall` (exact instructions).
- **Eval:** the 105 g256 tasks per suite.
- **Rules, per suite:**
  - **(a)** BCall − dagger2, CI > 0;
  - **(b)** BCall − π0.5, CI reported (lower bound > −10 = "approaches the teacher");
  - **(c)** per category.
[2026-11-30 06:51 UTC] **Q-Pi30 verdict (real Pi, LIBERO-10 C1 = 30° camera + 10 cm/s belt, BCvp head, 100 episodes):**
- **(a) board 48 vs. sim 50, −2 [−13, +8] → SUPPORTED.**
- **(b) independence on hardware:** predicted from board s(30°) 66 × sim s(10 cm/s) 64 / sim s(0) 95 = 44.5; observed 48, **+3.5 [−9.0, +16.1]**. The multiplicative rule holds on the board, so a combined failure can be predicted from single-perturbation results there too.
- **Beyond success:**
  - failure phases no-close 15, no-lift 20, drop 6, place 11 (sim 16 / 17 / 5 / 12);
  - timing: head 30.0 ms, round trip 72.9 ms, 20% two-step decisions (as in the still-scene runs; the belt adds no compute).
- [07:29] **Feasibility note for the proposed TurboVLA-on-BCall-data baseline** (progress review 54):
  - `ft_turbovla.py` trains on raw images (`--rec_raw` episodes), while our BC rounds store only our encoder's features. So the baseline needs a re-collection with `--rec_raw` under `--takeover 0,0` (π0.5 drives; successful episodes are kept, as in TurboVLA's own self-imitation fine-tuning).
  - That is the same 280 Spatial jobs, with raw frames at about 2.5 MB per episode (≈1.4 GB).
  - To be pre-registered when the GPUs free up after P-BCALL-2.
[2026-11-30 07:39 UTC] **User re-sent the 24-hour goal** (same text). The window is now to ~2026-12-01 07:39 UTC. The board queue and hourly checks continue unchanged (running: Q-Pi31, P-BCALL-2; queued: arm N, Q-Pi32; proposed: TurboVLA-on-BC-data baseline).
[2026-11-30 08:23 UTC] **Q-Pi31 verdict (real Pi, paraphrase-conditioned BC heads, 30 LIBERO-Plus language tasks × 3 init states = 90 episodes):**
- **(a) board 77.8 vs. sim 81.1, −3.3 [−11.1, +3.3] → SUPPORTED** (within 10). Goal 82.2 (sim 80.0); LIBERO-10 73.3 (sim 82.2).
- **(b) init state 0, board BClang vs. board dagger2 (Q-Pi28): 25 vs. 15 of 30, +33.3 [+13.3, +53.3].**
- **Beyond success:** failures no-lift 4, after-lift 16 (sim 5 / 12); compute head 30.2 ms, round trip 74.1 ms.
- **The language fix is board-confirmed:** paraphrase-conditioned distillation from π0.5's rollouts lifts the Pi policy on reworded instructions by a third of the tasks.
[2026-11-30 10:13 UTC] **P-BCALL-2 verdicts (105 LIBERO-Plus tasks per suite, init 0):**

| Suite | BCall | dagger2 | π0.5 | TurboVLA | (a) BCall − dagger2 | (b) BCall − π0.5 |
|---|---|---|---|---|---|---|
| Object | **79.0** | 63.8 | 88.6 | 60.0 | **+15.2 [+6.7, +23.8] ✓** | −9.5 [−17.1, −2.9] (strict ✗) |
| LIBERO-10 | **57.1** | 32.4 | 81.0 | 44.8 | **+24.8 [+14.3, +35.2] ✓** | −23.8 [−34.3, −13.3] ✗ |
| Spatial (P-BCALL) | 82.9 | 52.4 | 90.5 | 57.1 | +30.5 [+20, +41] ✓ | −7.6 [−13, −2] (strict ✗) |

- **(a) holds on all three suites.** One all-family BC head per suite beats the distilled baseline by +15 to +31 points and TurboVLA (216M) by +12 to +26 on the same tasks.
- **(b) the gap to the 3B teacher:** ~8-10 points on Spatial / Object, 24 on LIBERO-10.
- **(c) per category** (BCall / dagger2 / π0.5):
  - **Object:** background 15 / 11 / 15, camera 11 / 7 / 13, language 12 / 13 / 13, light 15 / 12 / 15, layout 8 / 5 / 13, robot 8 / 10 / 11, noise 14 / 9 / 13.
  - **LIBERO-10:** background 6 / 4 / 12, camera 5 / 2 / 8, language 8 / 8 / 14, light 12 / 7 / 14, layout 11 / 6 / 13, robot 7 / 7 / 11, noise 11 / 0 / 13.
- **Beyond success:** LIBERO-10's remaining gap is mostly *no-lift* failures (BCall 26 vs. π0.5 6, dagger2 39). The long-horizon student does not reach or secure the first object as reliably. On Object the gap is after the lift (14 vs. 5).
- **Reading:** the recipe generalises across suites (consistent large gains over the baseline). The limit is task horizon: LIBERO-10 multi-step tasks keep a 24-point gap. That is the next research target, and not a data-volume problem: the LIBERO-10 head already had the largest data, 465k frames.
[2026-11-30 10:13 UTC] **P-TURBO-BC (pre-registered now, g302; GPUs idle): the external baseline trained the same way.** Is the BCall gain the data, or does the 12M student use it well?
- **Collection:** the identical 280 P-BCALL Spatial jobs (π0.5 drives, `--takeover 0,0`), recording raw frames (`--rec_raw`, successful episodes up to 10 cm/s; TurboVLA's own fine-tuning keeps successful episodes).
- **Fine-tune:** the official TurboVLA LIBERO checkpoint with `ft_turbovla.py` (its own loss / normalisation / preprocessing, 50 / 50 with the Spatial demos, 3,000 steps, the C23 recipe) → `turbo_bcall.pth`.
- **Eval:** the same 105 LIBERO-Plus Spatial tasks, TurboVLA's protocol (E 12, d 0, sync), as for g256.
- **Rules:**
  - **(a)** BCall (12M, 82.9) − TurboVLA-BC (216M), CI reported. ≥ 0: the small student uses the data at least as well; ≤ −10: the 216M model gains much more from the same data.
  - **(b)** TurboVLA-BC − TurboVLA (57.1), CI > 0: the perturbed-teacher data also helps an external model.
- **Fairness note:** our student also trains on our DAgger rounds 1-2; TurboVLA on the LIBERO demos. Each keeps its own base data.
[2026-11-30 10:44 UTC] **P-BOARDGAP arm N verdict (real Hailo HEF features in the sim loop, fixed delay 2, 8 cm, 100 episodes each):**
- **hyb_N 48** (float sim 57, −9 [−18, −1]; board 46, +2 [−7, +11]); **lr_N 63** (float sim 59, +4 [−7, +14]; board 66, −3 [−14, +7]).
- **(b) "numerics explain the gap" (hyb_N ≤ 49 and lr_N ≥ 59) → SUPPORTED.** With the chip's int8 features and no other board factor, the hybrid falls to its board level and the lr head does not.
- **Failure profile:** hyb_N reproduces the board's: failed lifts 19 (board 21, float sim 13), place 9 (board 10).
- **Mechanism, combining both arms:** the mixed heads' layout behaviour is sensitive to the int8 encoder's feature error; the single-factor lr head's is not. Timing plays no role (arm T).
- **Board-vs-sim discrepancies are now explained:** sim with HEF features reproduces the board within 3 points for both heads.

**P-QAT (pre-registered now; runs after Q-Pi32, when the NPU is free): train the mixed head on the board's own feature error.**
- **Step 1, measurement (~30 min of NPU):** record paired float / HEF features for the same frames (sim LIBERO-10 frames, 30 episodes), with a new harness flag to save both. Fit the residual distribution r = HEF − float (per-channel mean and covariance per cell).
- **Step 2:** retrain the hyb head on the same data with r-noise injected into the training features (`--aug_feat`-style; noise drawn from the fitted distribution).
- **Rules:**
  - **(a)** hyb_QAT with HEF features in the sim loop at 8 cm ≥ hyb_N + 8 (i.e. ≥ 56), CI on the difference > 0;
  - **(b)** float-sim no harm (lower bound > −5 vs. hyb);
  - **(c)** if (a) holds, the board run.
[2026-11-30 12:19 UTC] **P-TURBO-BC verdicts (105 LIBERO-Plus Spatial tasks):** TurboVLA (216M) fine-tuned with its own recipe on π0.5's perturbed rollouts from the same 280 jobs (401 successful episodes, 43k frames; 50 / 50 with demos).

| Policy | Score |
|---|---|
| TurboVLA original | 57.1 |
| **TurboVLA-BC** | **85.7** |
| BCall (ours, 12M) | 82.9 |
| π0.5 | 90.5 |

- **(a) BCall − TurboVLA-BC: −2.9 [−11.4, +5.7].** Neither registered outcome (≥ 0 or ≤ −10) is reached. Given the same perturbed-teacher data, the 12M student lands within 3 points of the 216M model, inconclusive between the two readings.
- **(b) TurboVLA-BC − TurboVLA: +28.6 [+18.1, +39.0] → SUPPORTED.** The perturbed-teacher data lifts an external architecture by the same amount as ours (+30.5).
- **Per category** (TurboVLA-BC / TurboVLA / BCall, of 15): background 10 / 9 / 12, camera 11 / 4 / 8, language 14 / 11 / 13, light 15 / 13 / 15, layout 13 / 8 / 14, robot 13 / 7 / 11, noise 14 / 8 / 14. The larger model is stronger on camera and robot-init, ours on background.
- **Failures** (no-lift / after-lift): TurboVLA-BC 4 / 11, BCall 4 / 14, TurboVLA 22 / 23.
- **Reading, a constructive revision of the claim:**
  - The +30 points are a property of the **data recipe** (perturbed teacher rollouts with exact instructions), not of our architecture. Any student gains about the same.
  - Our architecture's contribution is **efficiency**: 18× fewer parameters for −3 points, and it runs on the Pi at 30 ms per head call. TurboVLA on the Pi CPU was board-measured far slower and lost 30 points on Object for that reason (earlier board baseline).
  - This is the honest framing for the report.
- **Cleanup:** the 6 GB of raw frames were deleted after the fine-tune; they are regenerable from `g302c.jobs`. The checkpoint `turbo_bcall.pth` is kept.
[2026-11-30 12:22 UTC] **Q-Pi33 (pre-registered now, g304; starts after P-QAT step 1): the external baseline on the real Pi.** TurboVLA-BC (216M, fine-tuned on the same rollouts) runs its decision graph on the Pi 5 CPU (onnxruntime, Q-Pi9 path), hardware-in-the-loop timing (`--dauto`), on the 105 LIBERO-Plus Spatial tasks.
- **Export check:** ONNX vs. torch max |Δaction| ≤ 9.5e-7 on three LIBERO-Plus-style instructions. TurboVLA pads text to 21 tokens, so the length is fixed.
- `export_turbovla_pi.py` / `serve_turbovla_pi.py` now take `TV_CK` / `TV_OUT` (defaults unchanged). onnxruntime was added to the project venv on GS11 for the check.
- **Rules:**
  - **(a)** board BCall (Q-Pi32) − board TurboVLA-BC, paired by task, CI reported (sim: −2.9);
  - **(b)** board TurboVLA-BC vs. its sim (85.7), reported;
  - **(c)** board decision time of each policy (Pi ms per decision).
- **The deployment question:** on the actual board, does the 18× smaller student keep pace with the 216M model trained on the same data?
- The chain removes its ONNX copy from the Pi at the end.
[2026-11-30 12:23 UTC] **P-CAP (pre-registered now, g305; GPUs idle; existing data): is the LIBERO-10 teacher gap (BCall 57.1 vs. π0.5 81.0) a capacity limit of the 12M head?**
- **Arms**, same data as `t2_l10_dagger3bcall` (r1 + r2 + all-family BC, exact instructions):
  - head width 2048 (`--w 2048`);
  - 8 blocks (`--blocks 8`).
  - Encoder unchanged.
- **Eval:** the 105 LIBERO-10 g256 tasks (init 0).
- **Rules:**
  - **(a)** the better of the two − BCall (12M), CI > 0 → capacity limits the long-horizon suite;
  - **(b)** reported: board-relevant cost (head parameters, GS11 head ms as a proxy for the Pi's ~30 ms), and failure phases (no-lift was the gap).
- **If (a) fails,** the gap is not head capacity. Then the encoder or the information (stage / history) is the next suspect, and the stage-signal input from the related work is the next candidate.
[2026-11-30 13:01 UTC] **Q-Pi32 verdict (real Pi 5 + Hailo-8L, the BCall Spatial head, 105 LIBERO-Plus tasks, hardware-in-the-loop):**
- **(a) board 86.7 vs. sim 82.9, +3.8 [−2.9, +10.5] → SUPPORTED.**
- **(b)** on the 30 tasks shared with Q-Pi19: board BCall 26 vs. board dagger2 16.
- **Against the references on the same 105 tasks** (sim): π0.5 90.5 (**board BCall − π0.5 = −3.8 [−9.5, +1.9]**, CI includes 0); TurboVLA-BC 85.7; TurboVLA 57.1; dagger2 52.4.
- **Per category** (board / sim / π0.5, of 15): background 14 / 12 / 15, camera 6 / 8 / 10, language 15 / 13 / 15, light 15 / 15 / 15, layout 14 / 14 / 14, robot 13 / 11 / 11, noise 14 / 14 / 15. Camera is the one category with a clear remaining gap.
- **Beyond success:**
  - failures no-lift 2, after-lift 12;
  - board compute: encode 15.8 ms, head 32.4 ms, round trip 78.9 ms; 35% two-step decisions (LIBERO-Plus scenes).
- **Headline:** a 12M policy running entirely on a Raspberry Pi 5 + Hailo-8L scores 86.7 on a 105-task LIBERO-Plus Spatial sample. That is statistically indistinguishable from its 3B teacher π0.5 in simulation (90.5) and above TurboVLA (57.1). One distillation round from π0.5's perturbed rollouts with exact instructions did it.
[2026-11-30 13:10 UTC] **P-CAP verdicts (105 LIBERO-10 LIBERO-Plus tasks, same data):**
- BCall 12.1M 57.1; **width 2048 (40.6M) 63.8**, +6.7 [−1.9, +15.2]; **8 blocks (22.6M) 62.9**, +5.7 [−1.9, +13.3]. π0.5 81.0.
- **(a) "capacity limits the long-horizon suite" (better arm − BCall, CI > 0) → NOT SUPPORTED.** Both bigger heads gain ~6 points (point estimates), and both CIs include 0.
- **(b) failures:** no-lift 26 → 19 (width), 24 (depth); after-lift 19 → 19 / 15.
- **Reading:**
  - 2-3.4× the head parameters recovers at most a quarter of the 24-point teacher gap, not significantly. Head capacity is not the main limit.
  - With the encoder unchanged, the information hypothesis (the stage / progress signal of the related work, or a longer history than 2 frames) is next. The student sees 2 frames; π0.5 sees 1 frame but has a 3B VLM.
- **Next (proposal, to pre-register):** a stage-conditioned student. Subtask index from the BC rollouts (gripper open → close → open segments) as an extra input token, with π0.5's segmentation as the target. Training only; at test time the student predicts its own stage.
- [13:11] **P-QAT step 1 check:** paired HEF / float features (first file): the int8 feature error has sd 0.059 vs. feature sd 0.93 (6%), correlation 0.998, mean |bias| 0.016. It is small, yet enough to cost the mixed head 9 points at 8 cm. Step 2 is queued (`g306.sh`): fit a per-view, per-channel Gaussian; retrain the hybrid with `--feat_noise` (p 0.5); float no-harm cells now; HEF-in-the-loop 8 cm after Q-Pi33.
[2026-11-30 13:12 UTC] **Diagnosis of the LIBERO-10 gap (BCall vs. π0.5, 105 tasks, traces):**
- **BCall's 26 no-lift failures are grasp-retry loops:** 11.7 gripper closes per episode, against 2.7 in BCall's successes and 3.2 in π0.5's own (6) no-lift failures.
- **The closes happen far from the tracked object:** median xy 21 cm, 92% beyond 4 cm. In multi-object LIBERO-10 tasks the tracked object is not always the one being grasped, so this is a coarse measure.
- **Reading:** the student falls into closed-loop retry states that π0.5's own rollouts never visit. That is a coverage problem, which is the textbook case for on-policy data. It fits P-CAP: capacity did not help.

**P-BCDAG (pre-registered now, g307; GPUs idle): one DAgger round on top of the BC head, for LIBERO-10.**
- **Arms (equal data):**
  - **BCDAG:** 140 jobs driven by the BCall L10 head (no takeover), all-family LIBERO-Plus tasks (even ids, new seeds), π0.5 labels;
  - **BCMORE (control):** the same 140 jobs, π0.5-driven (more BC).
  - Each is added to BCall's data (r1 + r2 + bcall_L10) and trained with exact instructions.
- **Eval:** the 105 LIBERO-10 tasks.
- **Rules:**
  - **(a)** BCDAG − BCMORE, CI > 0 (on-policy labels beat the same amount of teacher data);
  - **(b)** BCDAG − BCall, CI reported;
  - **(c)** grasp-retry loops: mean closes in no-lift failures, BCDAG vs. BCMORE.
- **Prediction:** (a) holds. Unlike viewpoint / appearance, here the student's own failure states are off the teacher's distribution.
- [13:23] **P-QAT step 1 complete:** 2,448 paired frames (10 LIBERO-10 tasks × 3 episodes, rand 8 cm shifts). int8 − float residual: per-channel sd mean 0.057 (feature sd 0.966, i.e. 5.9%), |bias| mean 0.005. Noise model saved (`turbo_ft/hef_noise.npz`); the hybqat head is training. Q-Pi33 (TurboVLA-BC on the Pi CPU) has started on the board.
[2026-11-30 14:21 UTC] **P-QAT rule (b), float-sim no harm** (hybqat vs. hyb, same data, measured int8 noise on half the samples):
- 8 cm: 52 vs. 57, −5 [−17, +7];
- 30°: 53 vs. 63, −10 [−23, +2];
- 10 cm/s: 67.5 vs. 66.5, +1 [−6, +8.5].
- **→ NOT SUPPORTED** (lower bounds below −5 on two cells; point estimates lower). The injected noise costs float performance on the perturbed cells.
- Rule (a) (HEF features in the loop at 8 cm, ≥ 56) runs after Q-Pi33, as registered. If (a) fails too, Gaussian per-channel noise is the wrong error model: the int8 error is structured, correlation 0.998 but spatially patterned. The principled next step would then be training directly on HEF-encoded features rather than a noise surrogate.
[2026-11-30 16:40 UTC] **P-BCDAG verdicts (105 LIBERO-10 LIBERO-Plus tasks):**
- **(a) BCDAG 61.9 vs. BCMORE 61.9, +0.0 [−9.5, +8.6] → NOT SUPPORTED.** On-policy labels did no better than the same amount of extra teacher data.
- **(b)** BCDAG − BCall +4.8 [−3.8, +13.3]; BCMORE − BCall +4.8 [−4.8, +14.3]. More data of either kind gives about +5, n.s.
- **(c) retry loops:** both cut no-lift failures 26 → 21 and closes per no-lift failure 11.7 → 9.8, identically.
- **Coincidence check:** the identical totals and failure counts were checked. Only 32 / 105 tasks have the same outcome and episode length in both arms; the checkpoints differ (md5); the data size differs (566,660 vs. 563,315 frames). Per category they differ: background 8 vs. 10, camera 7 vs. 5, layout 11 vs. 14.
- **My prediction was wrong again:** the retry-loop states are not fixed by labelling them. One reading is that π0.5's labels in those states are not good recoveries. The other is that the loops come from ambiguity the 2-frame student cannot resolve (which object, which stage), not from missing data.
- **Across six DAgger-vs-BC comparisons** (viewpoint, layout, appearance, two phase splits, LIBERO-10), on-policy collection was never significantly better than teacher rollouts.
- **The LIBERO-10 gap is not data, not capacity and not on-policy coverage.** The remaining suspect is information: history / stage. Proposal: stage-conditioned student. Pre-register after checking that a stage signal is recoverable from 2 frames + proprioception.
[2026-11-30 17:28 UTC] **P-STAGE-PROBE (pre-registered now; analysis only, GPUs idle): is the LIBERO-10 subtask stage recoverable from what the student sees?**
- **Data:** π0.5-driven LIBERO-10 rollouts (`dagger_bcall_L10`, 280 jobs). Stage label per frame = number of completed grasp-release cycles in the episode so far (from π0.5's executed gripper commands), clipped to 0 / 1 / 2+.
- **Probe:** an MLP on exactly the student's inputs (2 frames × 2 views of 7×7×64 features + 2 × 8-dim state) → stage. Split by episode (80 / 20). Report held-out accuracy and the majority-class baseline.
- **Rules:**
  - **(a)** accuracy ≥ 0.90 → the stage is in the inputs. A stage-conditioned student would add nothing; the gap is elsewhere.
  - **(b)** accuracy ≤ 0.75 → stage ambiguity is real. Pre-register a stage-memory student next.
  - Between the two: report only.
[2026-11-30 17:30 UTC] **P-STAGE-PROBE result:** held-out stage accuracy from the student's own inputs **0.643** (majority baseline 0.463; 195,613 frames, 560 episodes). Per-stage recall: 0 → 0.886, **1 → 0.318**, 2+ → 0.616.
- **→ rule (b) (≤ 0.75): stage ambiguity is real.** After the first grasp-release cycle, the 2-frame inputs mostly cannot tell that the first object is done.
- Caveat: the label counts gripper cycles, including teacher retries, so it is a noisy stage proxy.

**P-MEM (pre-registered now, g308; GPUs idle): give the student the stage as memory.**
- **Input:** the count of completed grasp-release cycles in the episode (one-hot 0 / 1 / 2+), appended to the state input. In training it comes from the executed gripper commands; at test time the harness counts the student's own executed releases. So it is proprioceptive memory, observable on the robot at no cost.
- New `train_t2.py --stage 1` and the harness counter; smoke-tested.
- **Head:** `t2_l10_dagger3mem` on BCall's data (r1 + r2 + bcall_L10, exact instructions).
- **Eval:** the 105 LIBERO-10 tasks.
- **Rules:**
  - **(a)** MEM − BCall, CI > 0;
  - **(b)** closes per no-lift failure (BCall 11.7) and no-lift count, reported;
  - **(c)** no harm at 10 cm/s on standard LIBERO-10 vs. BCall, lower bound > −5.
[2026-11-30 18:28 UTC] **P-MEM rule (a) (105 LIBERO-10 tasks): MEM 61.9 vs. BCall 57.1, +4.8 [−3.8, +13.3] → NOT SUPPORTED.**
- **(b):** no-lift 24 vs. 26; closes per no-lift failure 9.1 vs. 11.7; after-lift failures 16 vs. 19.
- (c) (10 cm/s) is finishing.
- **Pattern across four LIBERO-10 interventions:** a 2-3× head (+6 / +7), DAgger (+5), more BC (+5) and a stage memory (+5) each give about +5, none significant, and none touches the 24-point gap to π0.5.
- **Most likely cause:** the student's perception of LIBERO-10's scenes (two-object, long-horizon kitchens / living rooms), i.e. the 9.5M x4dn3 encoder's 7×7 grid. Not the head, the data or the memory.
- **Principled test, proposed:** the encoder-upgrade arm with the same BCall data and the 14×14 grid (`--feat rn50l3`). It requires re-encoding the BC frames, so the raw frames would have to be re-collected. Cost: ~3 h of π0.5. To pre-register when the board / GPU queue allows.
[2026-11-30 18:37 UTC] **P-MEM rule (c), no harm at 10 cm/s on standard LIBERO-10 (200 episodes): MEM 62.5 vs. BCall 65.0, −2.5 [−11.5, +6.5] → NOT SUPPORTED by the strict bound.** BCall itself vs. the round-3 DAgger head: +2.5 [−4.5, +10.0]. P-MEM is closed: (a) ✗, (c) ✗ strict.
[2026-11-30 18:38 UTC] **Q-Pi34 (pre-registered now, g309; starts after the P-QAT board check): the all-perturbation BC Object head on the real Pi**, 105 LIBERO-Plus Object tasks, extended text table. It extends the headline to a second suite.
- **Rules:**
  - **(a)** board within 10 of sim (79.0);
  - **(b)** board − sim π0.5 (88.6), CI reported.

**Proposal, not yet registered: a perception oracle for LIBERO-10.** Train the same small head on π0.5's own vision features (`--feat pi05`) with BCall's LIBERO-10 data. If it closes most of the 24-point gap, the bottleneck is the 9.5M encoder; if not, it is elsewhere.
- **Blocker:** π0.5 features exist only for the Spatial demos. LIBERO-10 demos and the BC rollouts would need π0.5-feature extraction or re-collection, and `train_t2.py` currently blocks DAgger rounds with `--feat pi05`.
[2026-11-30 19:44 UTC] **Q-Pi33 verdict (real Pi 5 CPU, TurboVLA-BC 216M via onnxruntime, 105 LIBERO-Plus Spatial tasks, board timing):**
- **(a) board BCall (12M, NPU + CPU) 86.7 vs. board TurboVLA-BC 81.0, +5.7 [−2.9, +14.3]** (reported; the point estimate favours the small model).
- **(b) board TurboVLA-BC vs. its sim (85.7): −4.8 [−12.4, +2.9].**
- **(c) decision time:**
  - TurboVLA-BC: median delay 25 control steps (~1.25 s per decision);
  - BCall: median 1 step (79 ms round trip).
  - Median episode length 336 vs. 106 steps: TurboVLA's synchronous waits triple the wall time of every task.
- **Per category** (TurboVLA-BC / BCall): background 13 / 14, camera 9 / 6, language 14 / 15, light 13 / 15, layout 11 / 14, robot 13 / 13, noise 12 / 14.
- **Failures:** no-lift 8 vs. 2, after-lift 12 / 12.
- **Reading:** on the actual board, with the same perturbed-teacher data, the 12M student is at least as successful as the 216M model on static LIBERO-Plus scenes, at 1 / 16 of the decision latency and a third of the episode time. The large model's only category lead is camera, which is also the student's weakest.
- Its slow decisions matter little here because LIBERO-Plus scenes are static. The moving-belt comparison (proposed) is where the latency would decide.
[2026-11-30 20:55 UTC] **P-QAT rule (a), HEF features in the sim loop at 8 cm (100 episodes): hybqat 46 vs. hyb 48, −2 [−12, +7] → NOT SUPPORTED** (needed ≥ 56 with a CI > 0). It also loses −6 vs. its own float result (52).
- **Failures:** no-lift 23 vs. 19.
- **P-QAT is closed:** (a) ✗, (b) ✗. A per-channel Gaussian surrogate of the int8 error neither protects against the real error nor keeps float performance.
- **Reading:** the int8 error that hurts the mixed head is structured (spatially patterned, input-dependent), not iid noise. Two principled options remain:
  - train on HEF-encoded frames directly (needs raw frames + NPU encoding of a training subset);
  - deploy single-factor heads, which are already int8-robust (lr: board 66 ≥ sim 59).
- For the report: "mixed heads are int8-sensitive; use per-perturbation heads on the board."
- Q-Pi34 (BCall Object on the board) starts now.
[2026-11-30 21:28 UTC] **P-DYN (pre-registered now, g310; GPUs idle): does the board latency gap decide a dynamic task?** Same training data, the two policies at their board-measured latencies (Q-Pi33).
- **Task:** LIBERO Spatial, moving belt 10 cm/s (rel 0.03, grel 0.06), seeds 5000-8000 × 10 tasks × 5 = 200 episodes each.
- **Arms:**
  - BCall (12M), async, delay 2 steps, as on the board;
  - TurboVLA-BC (216M), TurboVLA's sync protocol with delay 25 steps (its Q-Pi33 median), the world moving during the wait;
  - TurboVLA-BC at delay 0 (a server-GPU reference).
- **Rules:**
  - **(a)** BCall − TurboVLA-BC (d 25), CI > 0: at board latency the large model loses on a moving target;
  - **(b)** TurboVLA-BC d 0 − d 25, CI reported (the cost of latency itself).
- **Beyond success:** final hand-target offset at close, reaction lag.
[2026-11-30 22:47 UTC] **Q-Pi34 verdict (real Pi, BCall Object head, 105 LIBERO-Plus Object tasks):**
- **(a) board 81.0 vs. sim 79.0, +1.9 [−4.8, +8.6] → SUPPORTED.**
- **(b) board − sim π0.5 (88.6): −7.6 [−14.3, −1.0].** Below the teacher on Object, unlike Spatial; dagger2 63.8, TurboVLA 60.0 (sim) on the same tasks.
- **Per category** (board / sim / π0.5, of 15): background 13 / 15 / 15, camera 12 / 11 / 13, language 12 / 12 / 13, light 14 / 15 / 15, **layout 9 / 8 / 13**, robot 10 / 8 / 11, noise 15 / 14 / 13. Most of the teacher gap is in layout (added distractors).
- **Failures:** no-lift 12, after-lift 8. Compute: head 31.0 ms, round trip 75.7 ms; 25% two-step decisions.
- **The recipe holds on the board on two suites:** Spatial 86.7 (teacher 90.5, n.s.) and Object 81.0 (teacher 88.6, −7.6).
[2026-11-30 22:48 UTC] **Q-Pi35 (pre-registered now, g311; the Pi is free): the BCall LIBERO-10 head on the real Pi**, 105 LIBERO-Plus LIBERO-10 tasks. This completes the three suites on the board.
- **Rules:**
  - **(a)** board within 10 of sim (57.1);
  - **(b)** board − sim π0.5 (81.0), CI reported;
  - **(c)** grasp-retry loops (closes per no-lift failure) on the board vs. sim (11.7).
[2026-11-30 23:34 UTC] **P-DYN verdicts (LIBERO Spatial, moving belt 10 cm/s, 200 episodes per arm):**

| Arm | Success | Median lift time | Median steps | Never-close failures |
|---|---|---|---|---|
| BCall 12M, async, delay 2 | 64.5 | step 49 | 119 | 24 |
| TurboVLA-BC 216M, sync, delay 25 (its board latency) | 61.0 | step 144 | 396 (275 hold steps) | 33.5 |
| TurboVLA-BC, sync, delay 0 (server GPU) | 69.5 | step 51 | 116 | 22 |

- **(a) BCall − TurboVLA-BC d 25: +3.5 [−4.0, +11.5] → NOT SUPPORTED.**
- **(b) TurboVLA-BC d 0 − d 25: +8.5 [+1.0, +17.0].** Its own latency costs it 8.5 points on the moving belt, all in never-closing failures (22 → 33.5) on a target that moved during the waits.
- **Reading, honest:**
  - At board latency the large model loses its server-side 5-point edge and lands level with the 12M student. Our student keeps its success at 1 / 16 the latency, and a 3× shorter wall time (lift at step 49 vs. 144).
  - Latency does matter: it costs the large model significantly.
  - But at 10 cm/s, with TurboVLA's sync protocol (the arm holds while computing), the cost is not big enough to make the small model better.
- **For the report:** efficiency at equal success, not a capability win, on dynamic tasks at this speed.
- The TurboVLA servers were stopped by the chain.
[2026-12-01 00:29 UTC] **P-PERC (pre-registered now, g312; GPUs idle): a perception oracle for the LIBERO-10 gap.** Four head-side interventions each gave ~+5 n.s.; the encoder is the last untested part.
- **Data:** 140 LIBERO-10 all-family jobs (seeded subset of the BCall collection, same seeds), π0.5 drives (`--takeover 0,0`). The recorded student features are **π0.5's own vision features** (SigLIP + projector, 7×7-pooled, PCA-64; via a π0.5-feature student checkpoint and `--feat_rport`).
- **Arms, same recipe, rollouts only** (new `train_t2.py --no_demo 1`), exact instructions:
  - **ORACLE:** π0.5 features (`--feat pi05`), the new rollouts;
  - **OURS:** x4dn3 features, the BCall rollouts of the same 140 jobs.
- **Eval:** the 105 LIBERO-10 tasks (ORACLE with π0.5 features served at test time).
- **Rules:**
  - **(a)** ORACLE − OURS, CI > 0 → perception limits the long-horizon suite;
  - **(b)** the share of the gap to π0.5 (81.0) closed, reported;
  - **(c)** grasp-retry loops in both arms.
- **Caveat:** the ORACLE features come from the teacher and cannot run on the Pi. This is a headroom diagnosis, not a deployable arm.
[2026-12-01 01:28 UTC] **Q-Pi36 (pre-registered now, g313; starts after Q-Pi35): reproducibility of the board headline.** The BCall Spatial head on the real Pi, the same 105 LIBERO-Plus tasks at **init state 1** (Q-Pi32 used init state 0).
- **Rules:**
  - **(a)** board init 1 within 10 of board init 0 (86.7);
  - **(b)** pooled board result (210 episodes) − sim π0.5 (90.5, init 0), CI reported;
  - **(c)** per-task agreement init 0 / init 1.
[2026-12-01 02:06 UTC] **Q-Pi35 verdict (real Pi, BCall LIBERO-10 head, 105 LIBERO-Plus LIBERO-10 tasks):**
- **(a) board 62.9 vs. sim 57.1, +5.7 [−1.9, +13.3] → SUPPORTED.**
- **(b) board − sim π0.5 (81.0): −18.1 [−27.6, −8.6].** dagger2 (sim) 32.4.
- **(c) grasp-retry loops reproduce on the board:** 13.3 closes per no-lift failure (sim 11.7); no-lift 24, after-lift 15.
- **Per category** (board / sim / π0.5, of 15): background 7 / 6 / 12, camera 6 / 5 / 8, **language 8 / 8 / 14**, light 14 / 12 / 14, layout 13 / 11 / 13, robot 8 / 7 / 11, noise 10 / 11 / 13. The largest gaps are language and background on the long-horizon suite.
- **Compute:** head 30.9 ms, round trip 76.2 ms; 23% two-step decisions.
- **All three suites are now board-confirmed:** Spatial 86.7, Object 81.0, LIBERO-10 62.9 (π0.5 sim 90.5 / 88.6 / 81.0). The long-horizon gap is the open problem (P-PERC tests perception).
[2026-12-01 03:19 UTC] **P-PERC verdicts (105 LIBERO-10 LIBERO-Plus tasks; rollouts-only heads on the same 140 π0.5-driven jobs, 96.5k vs. 97.0k frames):**
- **(a) ORACLE (π0.5 vision features) 65.7 vs. OURS (x4dn3) 61.0, +4.8 [−4.8, +15.2] → NOT SUPPORTED.**
- **(b)** the oracle closes 24% of OURS → π0.5 (81.0).
- **(c)** retry loops in both: closes per no-lift failure 9.2 vs. 8.2; no-lift 17 vs. 19.
- **Per category** (ORACLE / OURS / π0.5, of 15): background 8 / 10 / 12, camera 7 / 7 / 8, **language 13 / 9 / 14**, light 11 / 14 / 14, layout 13 / 10 / 13, robot 7 / 4 / 11, noise 10 / 10 / 13. π0.5's features help most on language, i.e. their alignment with the instruction.
- **Reading, after five LIBERO-10 interventions:**
  - capacity +6 / +7, DAgger +5, more BC +5, stage memory +5, teacher-grade vision features +5;
  - none significant, each closing ≤ a quarter of the gap.
  - The long-horizon gap of a small flow head with a frozen-CLIP sentence embedding is not explained by any one component. A side observation: the rollouts-only head (OURS 61.0) is as good as BCall with demos and DAgger rounds (57.1), so the earlier rounds add nothing on LIBERO-10.
  - **For the report:** the gap to a 3B VLA on long-horizon tasks persists across data, capacity, memory and perception. The one untried factor is the policy family itself (π0.5's flow expert jointly trained with a 3B VLM).
- The servers were stopped by the chain.
[2026-12-01 03:28 UTC] **P-HEADSIM (pre-registered now, g314; GPUs idle): firm up the "level with the teacher" comparison.** It rests on 105 tasks at init 0 for π0.5. Add init states 1 and 2 in sim for both BCall (Spatial) and π0.5 on the same 105 tasks (210 more paired episodes each).
- **Rules:**
  - **(a)** pooled BCall − π0.5 over init 0-2 (315 pairs, task-cluster bootstrap), CI reported. "Statistically level" stands if the CI includes 0; otherwise the claim is revised to the measured gap.
  - **(b)** per-category gaps reported.
- Runs alongside Q-Pi36 (board init 1).
[2026-12-01 04:28 UTC] **Q-Pi36 verdict (real Pi, BCall Spatial head, the same 105 LIBERO-Plus tasks at init state 1):**
- **(a) board init 1 82.9 vs. board init 0 86.7, −3.8 [−10.5, +2.9] → SUPPORTED** (within 10).
- **(b) pooled board (210 episodes) 84.8 vs. sim π0.5 (init 0) 90.5: −5.7 [−11.0, −0.5].** With the larger board sample the gap to the teacher is significant but small. The headline is restated as "84.8 on the Pi across two init states, 6 points below its 3B teacher" rather than "level with the teacher".
- **(c)** per-task agreement between the init states 0.89.
- Per category (init 1 / init 0): background 12 / 14, camera 7 / 6, language 13 / 15, light 15 / 15, layout 13 / 14, robot 12 / 13, noise 15 / 14.
- P-HEADSIM (π0.5 at init 1-2) will make the teacher side paired too.
[2026-12-01 04:29 UTC] **Q-Pi37 (pre-registered now, g315; the Pi is free): a harder benchmark on the board with the product head.** BCall Spatial on official LIBERO-PRO Spatial (object / lan / swap / task suites, 10 tasks × 3 init states = 120 episodes), on the real Pi.
- **Sim references, same cells** (P-BENCH-PRO, g258): dagger2 ours, π0.5, TurboVLA.
- **Rules:**
  - **(a)** board BCall − sim dagger2 per suite, CI reported. Prediction: gains on object and lan (appearance / language in BCall's data), none on swap (identity is teacher-bounded) or task (unseen tasks).
  - **(b)** board BCall vs. sim π0.5 per suite, reported.
[2026-12-01 04:30 UTC] **P-HEADSIM verdict (sim, 105 LIBERO-Plus Spatial tasks × init 0-2, paired, task-cluster bootstrap):**
- BCall 82.9 / 85.7 / 86.7 vs. π0.5 90.5 / 88.6 / 90.5 per init state.
- **(a) pooled BCall − π0.5 (315 pairs): −4.8 [−10.2, 0.0].** The CI upper bound touches 0: borderline. With teacher-side variance included, the gap is ~5 points and marginally significant. That is consistent with the board's −5.7 [−11, −0.5]. The headline stays as restated: "~5-6 points below the 3B teacher".
- **(b) per category** (pooled over 3 init states, BCall / π0.5, %):

  | Category | BCall | π0.5 |
  |---|---|---|
  | background | **80** | **100** |
  | camera | **53** | **69** |
  | language | 91 | 98 |
  | light | 100 | 100 |
  | layout | 93 | 93 |
  | robot init | 80 | 76 |
  | sensor noise | 98 | 93 |

  The whole remaining gap is background and camera. The student is at or above the teacher on noise, robot init, layout and light.
- These are the two targets for a next round: camera / background robustness of a 9.5M int8 encoder.
- The servers were stopped by the chain.
[2026-12-01 05:28 UTC] **Q-Pi37, the language-paraphrase suite complete** (LIBERO-PRO `libero_spatial_lan`, 10 tasks × 3 init states, board):
- **(a) board BCall 80.0 vs. sim dagger2 46.7, +33.3 [+6.7, +60.0].** Supports the predicted gain on language.
- **(b) vs. sim π0.5 100.0: −20.0 [−40, −3].**
- **Note:** the BCall Spatial head was trained with LIBERO-Plus's exact instructions, which include paraphrases. The gain transfers to LIBERO-PRO's independently written paraphrases.
- The object, swap and task suites are still running; the per-suite verdict comes when each completes.
[2026-12-01 06:35 UTC] **Q-Pi37, the object-appearance suite complete** (LIBERO-PRO `libero_spatial_object`, 10 tasks × 3 init states, board, paired with g258 cells, task-cluster bootstrap):
- **(a) board BCall 90.0 vs. sim dagger2 86.7, +3.3 [−6.7, +13.3].** The predicted gain on object is **not supported** (n.s.): unlike language, the dagger2 head was already near the ceiling here.
- **(b) vs. sim π0.5 96.7: −6.7.** Sim TurboVLA 76.7 on the same cells (for reference).
- **Beyond accuracy:** board failures 3 / 30 (2 without a lift = wrong or missed grasp), sim dagger2 4 / 30 (1 without a lift). Median steps of successes 99 (board) vs. 107 (sim).
- **Swap suite running: 0 / 21 so far** (sim dagger2 0 / 30, π0.5 46.7, TurboVLA 16.7). The verdict comes when it completes.
- **Note on the sim reference split:** the g258 "remote" rows are π0.5 (ports 10620-27) and TurboVLA (10610-17); per-suite Spatial: π0.5 lan 100 / object 96.7 / swap 46.7 / task 0; TurboVLA 70 / 76.7 / 16.7 / 0.
[2026-12-01 06:45 UTC] **Corrections after Codex's audit (docs/agents/AUDIT_codex_2026-12-01.md, reply in AUDIT_codex_2026-12-01_reply.md):**
- **P-HEADSIM, rule-literal:** −4.8 [−10.2, +0.3] (20k draws); the CI includes 0, so the pre-registered superiority test fails: **no detected difference** (not equivalence; no margin was pre-registered). My "marginally significant" is withdrawn.
- **Board headline, now fully paired:** board BCall 84.8 vs. π0.5 89.5 on the same 210 cells (105 tasks × init 0-1), **−4.8 [−10.5, +1.0]**, n.s. (Q-Pi36 (b) compared with π0.5 at init 0 only). Board failures after the lift 25 vs. π0.5 12; before the lift 7 vs. 10. Board vs. sim BCall on the same cells +0.5 [−4.3, +5.2].
- **Scope of LIBERO-10 nulls** (P-CAP, P-BCDAG, P-MEM, P-PERC): "criterion not met", not "component ruled out". Readings such as "head capacity is not the main limit" are withdrawn.
- **Comparator check (Codex's main objection, rejected with evidence):** all cross-policy arms share the same 105 task ids per suite and init state (pack artifact); collection vs. evaluation (suite, task) overlap is 0 / 420.
- **Fix to implement:** board JSONs do not record the checkpoint (`ckpt: ''` for `--policy pi`); the next board runs record the Pi server's model name.
[2026-12-01 06:55 UTC] **Two-agent gate, round 2** (docs/agents/REVIEW_codex_r2.md; table in docs/agents/GATE_r2.md). Both agents ACCEPT: codex-4 diagnostic, codex-3 headroom gate, the merged camera card (codex-2 + claude-1), codex-1 (revised). claude-2 (sub-goal relabelling) is REVISE (Codex: close prior work CoTinyVLA / ECoT / H-VLA; relabelling teacher segments does not reach the student's retry states) and is parked. Codex withdrew the cell-mismatch objection after the fingerprints; wording "statistically level" → "no detected difference" accepted.
[2026-12-01 06:55 UTC] **P-NFE (pre-registered now, g316; GPUs idle; Codex card 3 as signed in round 2): is there headroom for state-dependent flow-step scheduling on our head?**
- **Cells:** BCall Spatial head, LIBERO Spatial tasks 0-9 × 5 episodes, random belt 10 cm/s (`--belt rand --v 10 --rel 0.03 --grel 0.06`), async E8, seed 7100 (fresh), 50 paired cells per arm.
- **Arms:** nine fixed arms NFE {1, 2, 4} × delay d {0, 2, 4} (450 episodes); one privileged scheduler at d2 (`--nfe_set 1,2,4 --sel oracle`): at each replan the same start noise is integrated with 1, 2 and 4 Euler steps and the candidate nearest π0.5's first 5 actions on that frame is executed, ties to fewer steps (50 episodes). Reference = NFE4 d2.
- **Gate (task-cluster bootstrap, 20k draws, seed 20261201):** proceed to a non-oracle scheduler only if (i) scheduler − NFE4 d2 ≥ +5 with CI lower bound > 0, or (ii) its CI lower bound ≥ −5, mean selected NFE ≤ 2.0 and ≤ half NFE4's flow evaluations. Otherwise adaptive NFE is withdrawn for this platform; no board run.
- **Reported beyond success:** the NFE × d success surface; selected-NFE distribution by phase (before / after first close, carrying); failures before / after lift; success-only steps; flow evaluations per episode. Head wall-clock is reported separately (half the evaluations ≠ half the loop).
- **Code:** `--nfe_set` in rt_eval_exp.py (smoke: 1 episode, NFE4 candidate, success, 76 steps).
[2026-12-01 07:10 UTC] **P-CAMF (pre-registered now, g317; merged camera card codex-2 + claude-1, oracle gate): is the camera residual a coordinate gauge?**
- **Heads (equal data, same seed and iterations):** B = `t2_l10_dagger3bcvp` (base frame, existing); O = `t2_l10_dagger3bcvpcf` = the same r1 + r2 + bcvp3 data with `--camframe 1`: each bcvp3 episode's labels, executed actions and state are expressed in the camera-relative frame of its own orbit (R = Rz(θ) from the collection's recorded θ; rotation about the default camera's look-at point; clean rounds unchanged). At test, O receives the true θ and its chunk is rotated back exactly (rt_gate/camframe.py, self-tested round trip and gauge invariance).
- **Cells per arm (70):** 40 compound cells (30° orbit + random belt 10 cm/s, LIBERO-10 tasks 0-9 × 4, seed 7200); 20 static random-orbit cells (θ ~ U[−30°, 30°], tasks 0-9 × 2, seed 7300); 10 nominal cells (seed 7400).
- **Deviation from the signed card:** the 15 LIBERO-Plus camera cells are replaced by the 20 random-orbit cells, because the oracle needs each LIBERO-Plus scene's default camera pose, which the harness does not have. Codex to confirm in round 3.
- **Gate (task-cluster bootstrap, 20k draws, seed 20261201):** over the 60 shifted cells, O − B ≥ +15 with CI lower bound > 0; on the 10 nominal cells O loses at most one success vs. B. If it fails: the coordinate-gauge explanation is rejected and self-identification (arm S) is not built.
- **Reported beyond success:** per cell type; failures before / after the lift; first-close position error; for the compound cells, the direction error of the first 16 executed xy actions w.r.t. the hand→target vector (does O move toward the right place earlier?).
[2026-12-01 07:14 UTC] **Q-Pi37, the position-swap suite complete** (LIBERO-PRO `libero_spatial_swap`, 10 tasks × 3 init states, board):
- **(a) board BCall 0 / 30 vs. sim dagger2 0 / 30: 0.** The prediction "no gain on swap" holds. **(b) vs. sim π0.5 46.7: −46.7.** TurboVLA (sim) 16.7.
- **Beyond success: the failure is the destination, not the object.** From the object traces:

  | | lifted the target bowl | median final distance of the bowl to the plate | median distance carried |
  |---|---|---|---|
  | board BCall | 83% | 23.7 cm | 25.9 cm |
  | sim dagger2 | 80% | 22.5 cm | 27.5 cm |
  | sim π0.5 | 87% | **4.5 cm** | 28.2 cm |

  Our heads pick the right bowl as often as π0.5 and carry it as far, but put it down ~23 cm from the (moved) plate; π0.5 follows the plate. So on LIBERO-PRO Spatial swaps the binding that fails is the destination role. That is direct evidence for the destination half of Codex's role-equivariant card (codex-1), whose source-binding evidence came from Object swaps.
- Task suite running (3 / 30).
[2026-12-01 07:43 UTC] **P-NFE verdict (g316 complete; BCall Spatial, random belt 10 cm/s, 50 paired cells per arm, task-cluster bootstrap, 20k draws, seed 20261201):**

| d \ NFE | 1 | 2 | 4 |
|---|---|---|---|
| 0 | 72 | 72 | 74 |
| 2 | 64 | 64 | **66 (ref)** |
| 4 | 64 | 64 | 60 |

- **Privileged scheduler (d2): 68.0, +2.0 [−10, +14] vs. NFE4 d2.** Gate (i) needs ≥ +5 with CI > 0: ✗. Gate (ii) needs CI lower bound ≥ −5 and mean selected NFE ≤ 2.0: ✗ (−10; 2.49). **Adaptive flow-step scheduling is withdrawn for this platform**, as Codex's signed card specifies.
- **Beyond success:**
  - The oracle's choices are close to uniform: NFE 1 / 2 / 4 chosen 32 / 28 / 40% of 1,076 decisions; 25 / 32 / 43% before the first close, 34 / 27 / 39% after. No phase where more integration brings the action closer to π0.5.
  - **NFE barely matters on this head:** NFE1 is within 2 points of NFE4 at every delay (d2: 64 vs. 66; n2d2 − n4d2 −2 [−6, 0]). First close at the same step (44-45) and the same hand-object distance (4.2-4.4 cm). The older head lost 6.5 points at 2 steps (g93); the BCall head's flow is near-straight.
  - **Delay matters more than solver depth:** NFE4 d0 vs. d2 +8 [0, +16]; failures are almost all after the lift (12-20 per arm vs. 0-3 before).
- **Consequence (deployment, not a new method):** 1 flow step cuts the head's CPU matmuls 4× at no detected cost here. Whether that shortens the board's decision delay enough to move d2 → d1 is a board timing question, logged as a candidate for Q-Pi38, not run.
[2026-12-01 07:44 UTC] **P-ROLE (pre-registered now, g318 data → g319 eval; codex-1 as signed in round 2, gate arm only): is the manipulation primitive portable across object positions once the role is bound?**
- **Data (g318):** nominal LIBERO-Object (no swap, still objects), π0.5 drives every step (`--takeover 0,0`), 10 tasks × 4 seeds × 10 episodes from init state 20 on, with object-pose traces (`dagger_obj_nomtr`). No swap rollout and no π0.5 swap label is used.
- **Heads (equal data, rollouts only, `--no_demo 1`, same seed / iterations):**
  - C′ = monolithic head, state = world-frame hand pose (the card's C, made equal-data);
  - O = role-local head: the hand position in the state is replaced by the hand position relative to the active role object, the target object until it is lifted (z > its start + 2 cm), the basket afterwards; poses from the simulator (oracle poses and oracle binding). Action deltas are translation-invariant, so no action transform is needed. State normalisation is refitted on the rollouts for both heads.
- **Cells per arm:** 40 Object position-swap cells (`--swappos 1`, tasks 0-9 × 4, seed 5000 as g265) + 10 nominal cells (seed 7500).
- **Gate (task-cluster bootstrap, 20k draws, seed 20261201):** O − C′ ≥ +30 on the swap cells with CI lower bound > 0, and O loses at most one nominal success vs. C′. Fail → the primitive is not portable even with correct roles; the learned binder (arm I) is not built. Pass → arm I (instruction × object-slot binding, no oracle) is pre-registered next.
- **Reported beyond success:** first-close object identity (target vs. swapped-in), hand-to-target distance at first close, destination error after the lift; d3 (g265) on the same swap cells for reference (0 / 100 there).
[2026-12-01 07:52 UTC] **P-CAMF verdict (g317 complete; LIBERO-10, B = base-frame BCVP head, O = true-extrinsic camera-frame head, equal data; task-cluster bootstrap, 20k draws, seed 20261201):**

| cells | B | O | O − B [95% CI] |
|---|---|---|---|
| 30° orbit + random belt (40) | 47.5 | 52.5 | +5.0 [−12.5, +25.0] |
| random orbit ±30°, still (20) | 80.0 | 75.0 | −5.0 [−20, +10] |
| **shifted, pooled (60)** | | | **+1.7 [−11.7, +16.7]** |
| nominal (10) | 100 | 100 | 0 losses |

- **Gate ✗** (needs ≥ +15 with CI > 0). The coordinate-gauge explanation of the camera residual is **rejected**: even with the true camera rotation, camera-frame actions and state do not help. Arm S (self-identification from arm motion) is not built; the merged camera card is closed.
- **Beyond success:**
  - The base-frame head already compensates most of the 30° rotation on approach: median direction error of the first 16 steps of hand motion vs. the hand→object vector 18.4° (O 14.8°), against 12° on nominal cells. A head that ignored the rotation would be ~30° off.
  - Hand-object distance at the first close is the same (3.9 vs. 4.4 cm), and the first close comes at the same step (48-49).
  - Failures are mostly after the lift (B 14, O 12 of 40 compound cells; 7 / 7 before the lift).
- **Reading:** the remaining camera loss happens in grasp execution and transport, not in the approach geometry. Consistent with P-HEADSIM (camera 53 vs. 69 for π0.5) and the board headline, where the student's extra failures are also after the lift.
[2026-12-01 07:54 UTC] **P-JAC (pre-registered now; data g320 on the Pi's NPU after Q-Pi37; codex-4 diagnostic as signed in round 2): does int8 change the heads' feedback response rather than their mean action?**
- **Data (g320):** the g303 cells again (LIBERO-10 tasks 0-9 × 3 episodes, 8 cm random shifts, hyb drives with real HEF features in the loop), now saving robot state with each (HEF, float) feature pair. ~2,400 frames.
- **Offline, five heads** (hyb, mix, hybqat, lr, BCvp), the same flow start noise per frame (seeded), actions normalised by each head's range:
  - e_A = ‖π(z_q,t) − π(z_f,t)‖ (mean-action error);
  - e_J = ‖[π(z_q,t+1) − π(z_q,t)] − [π(z_f,t+1) − π(z_f,t)]‖ / (‖z_f,t+1 − z_f,t‖ + ε) on adjacent frames (feedback-response error);
  - head score = median over tasks of each task's 90th percentile.
- **Hardware loss (fixed now, from QUEUE):** hyb 9 (float sim 57 → HEF-in-loop 48), mix 8 (sim 58 → board 50, Q-Pi23), hybqat 6 (float 52 → HEF 46), BCvp 2 (sim 68 → board 66 at 30°), lr 0 (59 → 63, clipped).
- **Gate:** Spearman(e_J, loss) ≥ 0.8 across the five heads, every affected head {hyb, mix, hybqat} has larger e_J than both stable heads {lr, BCvp}, and e_A fails at least one of these two conditions. If it fails, no feedback-calibrated compile is attempted.
- **Code:** `--feat_pair` now saves state (rt_eval_exp.py).
[2026-12-01 07:58 UTC] **User re-set the 24-hour goal** (window to ~2026-12-02 08:00 UTC): same aims plus "use Codex independently with Claude" (already running, docs/agents/) and a fixed format for every topic / idea: **Observation → Research Gap → Hypothesis → Falsification → Minimal PoC**. The idea-card template in docs/agents/README.md is changed to that format; Codex prompts from round 4 on require it.
[2026-12-01 08:02 UTC] **Codex round 3** (docs/agents/ROUND3_codex.md): P-NFE accepted with reporting fixes; P-CAMF scope narrowed; Q-Pi37 swap explanation corrected; **P-ROLE stopped before training** (g319 chain killed; g318 data collection continues), revision below; the broad "post-lift" pattern must be re-tested with a semantic pickup marker.
[2026-12-01 08:02 UTC] **P-PHASE-SEM (pre-registered now, existing traces; Codex round 3): is the student's excess failure really after pickup?**
- **Locked semantic pickup marker** (traces hold object xyz, hand xyz, gripper command, finger joint positions): pickup at the first step that starts ≥ 5 consecutive steps with gripper command closed, finger gap between 0.004 and 0.070 m (closed on something, not empty), hand-object distance < 0.08 m and object z ≥ start + 1 cm. Episodes without such a run are "pre-pickup".
- **Cells:** the 210 paired board BCall vs. sim π0.5 cells (105 LIBERO-Plus Spatial tasks × init 0-1).
- **Rule (task-cluster bootstrap, 20k, seed 20261201):** the broad pattern is confirmed only if the BCall − π0.5 difference in pre-pickup failure rate has its 95% CI wholly inside ±5 points **and** the post-pickup failure difference has CI lower bound > 0. Otherwise only the narrower Spatial-swap destination claim stands.
[2026-12-01 08:02 UTC] **P-PHASE-SEM verdict (210 paired board-vs-π0.5 cells, locked marker):** board failures pre-pickup 11, post-pickup 21; π0.5 10 / 12.
- **Pre-pickup difference +0.5 [−3.3, +4.3]**: inside ±5 ✓ (the student matches π0.5 up to the pickup).
- **Post-pickup difference +4.3 [−1.4, +10.0]**: lower bound not > 0 ✗.
- **The broad "the student loses after pickup" pattern is NOT confirmed by its rule.** Only the narrow claim stands: on LIBERO-PRO Spatial swaps the destination binding fails (bowl set down 23.7 vs. 4.5 cm from the plate). Marker check: 16 board and 18 π0.5 successes never meet the locked pickup run (fast grasps or finger readings outside the band), so the marker is conservative; it was locked before computing and is kept.
- Corrections from round 3 applied here: P-NFE's "NFE1 within 2 points at every delay" is wrong at d4 (64 vs. 60, NFE1 higher); the oracle cost 7 Euler evaluations per decision (1 + 2 + 4), selected-NFE 2.49 is not runtime; "no detected cost" of NFE1 is not an equivalence claim. P-CAMF closes only the *known-yaw* gauge for this orbit family, not LIBERO-Plus camera residuals in general. Q-Pi37 swap: 0 [0, 0]; the prediction's reason ("identity teacher-bounded") is replaced by "destination-binding failure".
[2026-12-01 08:20 UTC] **Codex round 4** (docs/agents/ROUND4_codex.md): P-ROLE-D's split and the M / C / O merge accepted with contrast-specific claims (C − M = value of exact role poses; O − C = role-centred coding; neither shows learned binding); teacher-prefix starts are valid only for "continuation from π0.5-reached states", so both a π0.5 and a student prefix stratum are required, with contact-certified pickup; P-ROLE-S as I wrote it was not a binding test (ordered s, d supply the binding) and is renamed P-ROLE-S-CODE / replaced by a causal source intervention. New: **P-DID** (run first) and P-TANGENT (conditional). Codex also listed where my wording ran ahead of the estimand; accepted (reply in docs/agents/ROUND4_reply_claude.md).
[2026-12-01 08:20 UTC] **P-DID (pre-registered now; Codex round-4 card, agreed): does the policy's post-pickup action respond causally to where the destination is?**
- **Observation:** on LIBERO-PRO Spatial swaps the student lifts the right bowl (83% vs. π0.5 87%) but sets it down 23.7 cm from the plate (π0.5 4.5 cm).
- **Research Gap:** success and endpoint error cannot separate "destination not seen / not bound" from "seen but weakly coupled to the action". Closest prior work: FOCI (2609.08743), ReKep, Persistent Object Tokenization (2607.18016) use explicit relational / role representations; none tests a paired destination intervention for compact-VLA distillation (scoped novelty).
- **Hypothesis:** with the bowl held, moving only the plate turns π0.5's next chunk toward the new plate; the student's turn is smaller.
- **Falsification:** at the first contact-certified pickup (robosuite grasp check on the target + 1 cm rise, 3 steps), clone the state; worlds d0 (as is), d1 (plate moved 8 cm in a seeded horizontal direction u), pl (placebo: the movable object farthest from the hand moved by the same vector); 4 flow samples per policy and world (student: seeded noise; teacher: 4 server samples). Directed response r = (mean first-8 xy action in d1 − in d0) · u, placebo r_pl likewise. Cells: LIBERO Spatial tasks 0-9 × 2 snapshots per prefix stratum (π0.5 drives = `--takeover 0,0`; BCall drives), seed 7600, 40 snapshots. Task-cluster bootstrap (20k, seed 20261201). **Supported** only if (i) π0.5's r > 0 with CI lower bound > 0, (ii) student − π0.5 difference in r < 0 with CI upper bound < 0, in both strata, and (iii) π0.5's |r_pl| < one third of its r. **Refuted** if (ii) fails (the student already responds like the teacher: the swap failure is then not a destination-coupling defect). Non-informative if (i) or (iii) fails.
- **Minimal PoC:** 40 snapshots × 3 worlds × 8 chunk queries, no training (`--did 1` in rt_eval_exp.py).
- **If supported:** the response-matching loss L = L_action + λ‖Δ_student − Δ_π0.5‖² is the next card (against action-only distillation on the same states and teacher calls).
[2026-12-01 08:27 UTC] **Q-Pi37 complete (g315; BCall Spatial head on the real Pi, official LIBERO-PRO Spatial, 30 episodes per suite):**

| suite | board BCall | sim dagger2 | sim π0.5 | sim TurboVLA | (a) board − dagger2 |
|---|---|---|---|---|---|
| lan (paraphrase) | **80.0** | 46.7 | 100 | 70.0 | +33.3 [+6.7, +60] |
| object (appearance) | **90.0** | 86.7 | 96.7 | 76.7 | +3.3 [−6.7, +13.3] |
| swap (positions) | 0 | 0 | 46.7 | 16.7 | 0 [0, 0] |
| task (new tasks) | 0 | 0 | 0 | 0 | 0 [0, 0] |

- **Prediction check:** gains on lan ✓, on object ✗ (near ceiling), none on swap ✓ (reason corrected: destination-coupled failure, see P-DID), none on task ✓.
- **Beyond success, task suite:** the new task names *akita_black_bowl_2*, but the board head's first close is on akita_black_bowl_1 in 23 / 30 episodes (cookies 3, cabinet 3, ramekin 1); it never first-closes on the named object. It runs a trained task on the familiar object. π0.5 and TurboVLA also score 0: LIBERO-PRO's task suite is outside every LIBERO-trained policy, as the LIBERO-PRO paper reports.
- **Pi cleanup:** the chain stopped the npu / policy servers and removed their logs ("pi servers stopped"). The Pi now runs P-JAC (g320).
- [08:40] **P-DID smoke** (task 0, π0.5 prefix, 1 snapshot at step 56; dest plate_1, placebo akita_black_bowl_2): directed response r π0.5 0.370, student 0.193; placebo π0.5 +0.011, student −0.011 (action units, mean of first 8 xy actions × 4 samples). Code works; g321 (40 snapshots, both strata) launched.
[2026-12-01 08:44 UTC] **P-ROLE-S (pre-registered now, g322; Codex round-4 revision: a causal source intervention, replacing the information-matched C / O "source" arms, which supply the binding):**
- **Observation:** LIBERO-Object position swaps fail before the lift (99 / 100 in g265); P-SWAP showed first closes on the swapped-in object at the target's old place. "No lift" alone does not show that the wrong object was *selected*.
- **Research Gap:** does the student's chosen source depend causally on the instruction at all, in an unchanged scene? Closest prior work: Persistent Object Tokenization (2607.18016) conditions actions on explicit role-indexed records; proper baselines: π0.5 on the same intervention and the original instruction.
- **Hypothesis:** told to pick up a different object in the same scene, π0.5 goes to the named object; the BCall Object head goes to the object it was trained to pick in that layout.
- **Falsification:** `--instr_alt K` replaces the instruction, for the student's text and π0.5's prompt alike, by the suite's own template naming the K-th other object in the scene (K = 0, 1; the scene and the env's success check unchanged). Cells: Object tasks 0-9 × K ∈ {0, 1} × 2 episodes (seed 7700), plus the original instruction (K = −1, 20 cells), for the BCall Object head and π0.5 (sync E5, its own protocol). **Readout: first-close object** (nearest object at the first gripper close). Named-object hit rate h, task-cluster bootstrap (20k, seed 20261201). **Supported** if π0.5's h ≥ 0.6 and the student − π0.5 difference in h has CI upper bound < 0. **Refuted** (source binding is not the student's defect) if the difference's CI lower bound > −0.10. **Teacher-bounded / non-informative** if π0.5's h < 0.6.
- **Also reported:** the rate of first closes on the task's original target under the changed instruction (anchoring), and success on the original instruction as a sanity check.
- **Smoke (2 episodes, student):** told "butter", it closed first on alphabet soup (the original target, success by the env's check); told "cream cheese", on salad dressing.
[2026-12-01 08:48 UTC] **P-JAC verdict (g320: 1,224 decisions, 10 LIBERO-10 tasks, HEF and float features of the same frames with state; rt_gate/analysis/p_jac.py, result json in g320/):**

| head | hardware loss (fixed) | e_A (p90, median over tasks) | e_J |
|---|---|---|---|
| hyb | 9 | 0.142 | 0.0151 |
| mix | 8 | 0.123 | 0.0139 |
| hybqat | 6 | 0.119 | 0.0144 |
| bcvp | 2 | 0.124 | 0.0161 |
| lr | 0 | 0.153 | 0.0179 |

- **Gate ✗:** Spearman(e_J, loss) = −0.70 (needs ≥ 0.8), no separation (the stable lr head has the *largest* e_J); e_A −0.30. The feedback-Jacobian explanation is rejected; no feedback-calibrated compile, and P-TANGENT has no int8 branch.
- **Beyond the gate:** the int8 change of a decision's action is small against the flow's own sampling spread: p90 0.125 vs. 0.810 for hyb (ratio 0.15), 0.111 vs. 0.855 for lr (0.13). Per decision, the chip moves the action by about a seventh of what a different flow noise draw does, equally for affected and stable heads.
- **Constructive correction of the premise:** the "mixed heads are int8-sensitive, lr is not" claim (P-BOARDGAP arm N) rested on two separate level tests. The interaction itself, on the same 100 cells, is **(hyb_N − hyb) − (lr_N − lr) = −13 [−28, +1]**: not significant. So head-selective int8 sensitivity was never established; with P-JAC, the int8 story for the board gap of mixed heads is withdrawn to "not shown". The board-vs-sim results of the deployed BCall heads (+3.8, +1.9, +5.7 on three suites) are unaffected.
[2026-12-01 08:50 UTC] **Q-Pi38 (pre-registered now, g323; the Pi is free after P-JAC): official LIBERO-PRO on the real Pi with the Object and LIBERO-10 deployment heads** (BCall; Q-Pi37 covered Spatial).
- **Observation:** on the board, LIBERO-PRO Spatial gave lan +33.3 over dagger2 and swap 0 with a destination-coupled failure; Object / LIBERO-10 were only run on the board with the older dagger2 heads (Q-Pi20: object and lan suites), never with BCall, never on swap.
- **Research Gap:** does the all-family BC recipe's language / appearance robustness carry over to the harder suites on the int8 board, and are swap failures in Object / LIBERO-10 source- or destination-side (Spatial was destination-side)?
- **Hypothesis / predictions:** lan gains over sim dagger2 on both suites (BCall trained with paraphrases); object near ceiling; swap ≤ 5% with the failure *before* the lift on Object (P-SWAP: first close on the swapped-in object) but after it on LIBERO-10 if its destinations move.
- **Falsification (rules, per suite, task-cluster bootstrap over the 10 tasks):** (a) board BCall − sim dagger2 (g258, same cells) with CI; the lan prediction is refuted on a suite if the CI upper bound < +5; (b) board BCall vs. sim π0.5, reported; (c) on swap: semantic-pickup rate and final object-to-destination distance vs. π0.5's (g258 traces), reported; the "source-side on Object" prediction is refuted if the board lifts the target in ≥ 50% of Object swap episodes.
- **Minimal PoC:** 6 suites × 10 tasks × 3 init states = 180 board episodes (~5-6 h), heads exported with the g264 text table; board JSONs now record the head file (PI_HEAD). The Pi-side head files and server logs are removed at the end of each part.
[2026-12-01 08:53 UTC] **P-DID verdict (g321; 38 / 40 snapshots, 2 student-prefix episodes never reached a certified pickup; LIBERO Spatial, destination plate_1 moved 8 cm; directed response r in action units, mean of the first 8 xy actions × 4 samples; task-cluster bootstrap 20k):**

| prefix | n | π0.5 r | student r | student − π0.5 | placebo π0.5 / student |
|---|---|---|---|---|---|
| π0.5 drives | 20 | 0.075 [0.010, 0.148] | 0.043 [0.016, 0.073] | −0.032 [−0.076, +0.007] | −0.011 / −0.002 |
| student drives | 18 | 0.046 [−0.013, 0.111] | 0.034 [0.000, 0.074] | −0.012 [−0.044, +0.020] | −0.010 / −0.005 |

- **By the rule:** π0.5 prefix: (i) ✓, (iii) ✓ (|placebo| 0.011 < 0.025), **(ii) ✗** → refuted in that stratum; student prefix: (i) ✗ → non-informative. **The hypothesis "the student's action at pickup is less coupled to the destination than π0.5's" is not supported.**
- **Beyond the gate:**
  - At the pickup moment *neither* policy redirects much: the response is ~2% of the horizontal action magnitude (0.655 π0.5, 0.614 student) for both.
  - The two policies' responses are coupled snapshot by snapshot (Spearman 0.66): where π0.5 turns, the student turns, a bit less (point estimate 57% in the π0.5 stratum).
  - Flow-sample spread of the mean xy action: π0.5 0.009, student 0.022.
- **Reading:** π0.5's 4.5 cm placement on swapped plates is not visible as a stronger response at pickup. Its destination tracking must come later in the carry (closed-loop visual feedback near the plate) or from something the 8-step pickup window does not show. The probe time, not the probe, is the limitation: an intervention mid-carry is the decisive follow-up, to be agreed with Codex before running.
- The smoke snapshot (0.37 vs. 0.19) was not representative; one snapshot is not evidence.
[2026-12-01 09:06 UTC] **P-ROLE-S verdict (g322; LIBERO-Object tasks 0-9 × 2 episodes; first-close object = nearest object at the first gripper close):**

| policy | instruction | names the... | first close on the named object | on the task's original target | env success (original task) |
|---|---|---|---|---|---|
| student (BCall Object) | original | target | 1.00 | 1.00 | 1.00 |
| student | changed, K = 0 | another object | 0.10 | 0.60 | 0.45 |
| student | changed, K = 1 | another object | 0.30 | 0.30 | 0.30 |
| π0.5 | original | target | 1.00 | 1.00 | 1.00 |
| π0.5 | changed, K = 0 | another object | 0.20 | 0.45 | 0.40 |
| π0.5 | changed, K = 1 | another object | 0.40 | 0.35 | 0.35 |

- **π0.5's named-object hit rate h = 0.30 < 0.6 → teacher-bounded / non-informative by the rule.** Student − π0.5: −0.10 [−0.25, 0.00].
- **Beyond the rule:** told to pick up a different object in an unchanged scene, π0.5 still goes to the layout's trained target 40% of the time and to the named object only 30%; the student behaves the same way (45% / 20%). **In LIBERO-Object, both the 3B teacher and the 12M student select the source mostly from the scene layout, not from the object name.** This is the same anchoring as P-SWAP (first closes at the target's old place) and Q-Pi37's task suite (first close on the trained bowl in 23 / 30), now shown causally with only the instruction changed.
- **Consequence:** source binding cannot be distilled from π0.5 (it does not have it on this suite); a non-teacher grounding source would be needed. That makes P-ROLE-S-CODE (coordinate coding with given roles) moot as a binding test, and the Object position-swap direction stays teacher-bounded.
[2026-12-01 09:28 UTC] **Q-Pi38, Object paraphrase suite complete** (board, BCall Object head, 30 episodes; head file now recorded in the JSON): board **96.7** vs. sim dagger2 96.7, **(a) 0 [−10, +10]**: the refutation condition (CI upper bound < +5) is not met, so the lan prediction is formally not refuted, but there is no gain to see: dagger2 is already at 96.7 on Object paraphrases. (b) vs. π0.5 100: −3.3 [−10, 0]. Median success steps 135 (dagger2 129, π0.5 135.5). Object appearance suite running (21 / 30).
[2026-12-01 09:36 UTC] **Codex round 5** (docs/agents/ROUND5_codex.md). Accepted corrections:
- **P-JAC:** "diagnostic gate failed, no compile; head-selective int8 sensitivity and its explanation are unshown", not "the feedback-Jacobian explanation is rejected" (e_J is a temporal secant, the five loss labels are heterogeneous, n = 5). A renewed int8 study would need same-cell float vs. HEF rollouts for every head under one condition, interaction first.
- **Q-Pi37:** swap = destination-side *behavioural* error (correct pickup, wrong placement), not proven binding failure; 0 [0, 0] is the paired difference on these 30 cells, not equivalence.
- **P-ROLE-S:** nearest-object-at-first-close is provisional as a selection readout; "both select from layout" is weakened to "the original target is a plurality (40-45%), named object 20-30%"; claim narrowed to "under these prompts and this readout, π0.5 gave no reliable source-binding target". Re-scoring with a contact-certified committed grasp is pending (traces hold no contact data; needs a rerun with contact logging, deferred).
- **Q-Pi38:** the Object lan arm is "not supported, not refuted". **Secondary rule locked now, before any LIBERO-10 data:** the LIBERO-10 lan gain is *supported* only if board BCall − sim dagger2 has CI lower bound > +5 (the primary rule is unchanged). "Appearance near ceiling" and "swap ≤ 5%" are descriptive. Board BCall vs. sim dagger2 mixes recipe and platform; sim BCall on the same cells is added as a reference arm (GPU, g324).
- **Provenance check (Codex's biggest threat: board JSONs before today have `ckpt: ''`):** the chain scripts on GS11 name and copy the head for each headline run (g300 / g313 Spatial → t2_ours_dagger3bcall_pi_full.pt; g309 Object → t2_obj_…; g311 LIBERO-10 → t2_l10_…), each file was last written before its run started (file written 05:18 / 18:37 / 22:48 Nov 30; first board log of each run 10:44 / 20:58 / 22:49), and each exported file's weights are **bit-identical** to the BCall checkpoint (`torch.equal` on every tensor; src field "t2_*_dagger3bcall.pt + 105 benchmark instructions"). SHA-256 prefixes: Spatial 9edc1ba5fc53e726, Object 91b0f661323b7d4b, LIBERO-10 eb367c879d112370; HEF x4dn3 (dfc2). From the next board chain on, the Pi server's startup also logs SHA-256 of head / HEF / table plus golden-observation output hashes.
[2026-12-01 09:37 UTC] **P-DID-CARRY (pre-registered now, g325; Codex round-5 direction 1, accepted as written):**
- **Observation:** Spatial-swap failures are placement-side; at pickup the student's destination response is coupled to π0.5's (P-DID, ρ 0.66, n.s. difference).
- **Research Gap:** where, if anywhere, does teacher-student destination coupling diverge? Closest: FOCI (2609.08743), Persistent Object Tokenization (2607.18016), DTU-Bench (2611.34538, stage-dependent responses).
- **Hypothesis:** near the plate, moving only the plate redirects π0.5's carried bowl more than the student's; neither reacts to a placebo object.
- **Falsification:** snapshot = first step of a certified carry (grasp check + 1 cm rise, 3 steps) with the bowl ≥ 8 cm from its pickup xy and ≤ 12 cm (horizontal) from the plate. Worlds d0 / d1 (plate moved 8 cm perpendicular to the bowl→plate direction, seeded sign) / pl (farthest non-role movable object moved by the same vector). From each clone each policy runs 40 steps closed loop (replan every 8 steps, synchronous; student flow noise seeded per replan). R = (bowl_xy^{d1}_{40} − bowl_xy^{d0}_{40}) · u (m), R_pl likewise. Cells: Spatial tasks 0-9 × 2 snapshots × 2 prefix strata (π0.5 drives / student drives), seed 7600. Task-cluster bootstrap 20k, seed 20261201. A stratum is informative only if it has ≥ 15 valid snapshots, π0.5's R > 0 with CI lower bound > 0, and |R_pl| < R / 3. **Supported** if student − π0.5 has CI upper bound < −0.01 m in both strata; **refuted** if informative and each student − π0.5 CI lies within [−0.01, +0.01] m; otherwise inconclusive (no response-matching training either way).
- **Minimal PoC:** no training; `--didc 1` in rt_eval_exp.py; ~40 snapshots × 6 continuations × 40 steps.
[2026-12-01 10:13 UTC] **P-DID-CARRY g325 is INVALID (harness bug found before any verdict):** the 40-step continuations ran through the vector env, which auto-resets inside the step that ends an episode. When a continuation placed the bowl (success), the recorded "final" bowl position was the *reset* position. Diagnostic (DIDC_CONTINUE=1, the real async episode continued from the same restored snapshot): the probe's d0 bowl-plate distance was 15 / 24 cm vs. 2.0 / 0.7 cm in the real continuation. **Fix:** stop a continuation at termination, keep the pre-step bowl position, clear the vector env's autoreset flag before the next clone. After the fix the probe matches the real continuation (d0 1.6 vs. 2.0 cm; 0.5 vs. 0.7 cm). Rerun as **g326 with the identical pre-registration**; g325's numbers are discarded. Also recorded per clone: whether the episode ended (success).
[2026-12-01 10:14 UTC] **Q-Pi38, Object appearance suite complete + sim BCall reference (g324):** board BCall **90.0**, sim BCall 90.0, sim dagger2 86.7, π0.5 96.7. (a) board − dagger2 +3.3 [0, +10] (descriptive: near ceiling); board − π0.5 −6.7 [−30, +10]. **Board vs. sim BCall agree on every one of the 30 cells** (Object lan: same rate 96.7 / 96.7, 28 / 30 cells agree), so on Object the int8 board adds nothing measurable, and the recipe-vs-platform split Codex asked for is clean here: the whole difference to dagger2 is recipe. Sim BCall on the remaining suites (reference for the board arms still running): Object swap 0, LIBERO-10 lan 80.0, object 50.0, swap 0.
[2026-12-01 10:15 UTC] **Q-1STEP-PI (pre-registered now; Codex round-5 direction 2, accepted; stage 0 runs on the Pi after Q-Pi38):**
- **Observation:** in sim, NFE1 is within a few points of NFE4 at every delay on the BCall head (P-NFE); the head is ~30 ms of the board's decision.
- **Research Gap:** does the near-straight flow survive the Pi path, and does cutting 3 Euler steps change the board's decision delay? Closest: One-Step Flow Policy (2603.12480), HybridFlow (2602.13718); baseline = the same checkpoint at NFE4 on identical board cells.
- **Hypothesis:** fixed NFE1 is success-non-inferior and moves the board's decisions from 2-step to 1-step delays.
- **Falsification, stage 0 (timing only, rt_gate/pi_nfe_timing.py):** 2,048 decisions, each sent at NFE1 and NFE4 in random order with identical inputs (seeded random frames: encoder and head cost is fixed per call). Delay quantity = encode-now + head (what `--dauto` uses: delay = ceil(ms / 50)). **Proceed** only if the median falls by ≥ 15 ms and the share > 50 ms falls by ≥ 15 points; otherwise the direction is closed without rollouts.
- **Stage 1 (only if stage 0 passes):** BCall LIBERO-10 head, 105 LIBERO-Plus LIBERO-10 tasks at a fresh init state (2), one episode per task per arm, NFE1 vs. NFE4 paired; **deployable Pareto point** if NFE1 − NFE4 CI lower bound > −5 and the stage-0 timing gains hold in the episodes' logged timings; **refuted** if the CI upper bound < −5; else inconclusive (keep NFE4).
[2026-12-01 10:28 UTC] **Q-Pi38, Object swap suite complete:** board BCall **0** (sim BCall 0, sim dagger2 0, π0.5 13.3). Beyond success: board, sim BCall and sim dagger2 lift the target in **0 / 30** and first-close on a different object in 30 / 30; π0.5 lifts it in 17% and first-closes on it in 5 / 30. **The "source-side failure on Object" prediction holds** (target lifted in 0% < 50%): unlike Spatial swaps (right bowl lifted 83%, wrong destination), Object swaps fail at selection, for the student and mostly for π0.5 too. LIBERO-10 suites running on the Pi.
[2026-12-01 10:29 UTC] **P-DID-CARRY verdict (g326, fixed harness; 36 / 40 snapshots, 4 episodes never met the snapshot condition; R in metres):**

| prefix | n | π0.5 R | student R | student − π0.5 | placebo π0.5 / student |
|---|---|---|---|---|---|
| π0.5 drives | 19 | +0.006 [−0.004, +0.017] | −0.006 [−0.014, +0.002] | −0.012 [−0.028, −0.000] | +0.002 / −0.001 |
| student drives | 17 | +0.013 [−0.003, +0.034] | −0.004 [−0.012, +0.004] | −0.017 [−0.042, +0.002] | −0.001 / +0.001 |

- **By the rule: non-informative in both strata** (π0.5's R has CI lower bound ≤ 0). No response-matching training.
- **Beyond the rule, what the continuations show:**

  | continuation (40 steps) | student success | π0.5 success | median bowl distance to the plate's *original* spot (student / π0.5) |
  |---|---|---|---|
  | d0, plate unchanged | **0.95-1.00** | 0.24-0.32 | 1.3-1.4 cm / 7.0-7.1 cm |
  | d1, plate moved 8 cm | **0.00** | 0.05-0.18 | 6.7-7.7 cm / 6.5-7.2 cm |

  - In 40 synchronous steps the student finishes the placement almost always; π0.5 is slower (its native replanning is every 5 steps), so 40 steps are too short for π0.5 to show where it would put the bowl. That, not the effect, is why the teacher gate failed.
  - Moving the plate 8 cm when the bowl is ≤ 12 cm from it takes the student from 95-100% to 0% placement within the window, and its bowl does not shift toward the new plate (R ≈ −0.5 cm). The student's late carry is committed to a target fixed earlier; it does not re-aim.
- **Next, to be agreed with Codex:** the same snapshots with a horizon long enough for π0.5 to finish (e.g. until termination or 160 steps), keeping the rule. Logged as a design change motivated by this result, not a re-analysis.
[2026-12-01 10:43 UTC] **Codex round 6** (docs/agents/ROUND6_codex.md): g326 is "no shift within an artificial 40-step synchronous continuation" only; "target fixed earlier" is withdrawn as unsupported. Q-Pi38 Object: board not the cause; source failure largely teacher-bounded (π0.5 5 / 30 target lifts = weak headroom). Proposed method **CDRF** (causal destination-relative flow: destination token + paired destination-intervention loss, vs. equal-data counterfactual BC and π0.5), conditional on the revised assay showing π0.5 headroom.
[2026-12-01 10:43 UTC] **P-DID-LONG (pre-registered now, g328; Codex round-6 revision, accepted as written except where noted):**
- **Observation / gap:** g326 confounded destination tracking with completion speed (π0.5 at a non-native protocol finished 24-32% of unchanged placements in 40 steps).
- **Hypothesis:** under native closed-loop execution from a physically valid late-carry state, π0.5 accommodates a moved destination more often than the student.
- **Protocol:** same snapshot condition and seeds as g326 (fresh snapshots: the prefixes are stochastic). Both policies cold-start from the clone (no queued actions for either; noted deviation: neither keeps its pre-clone queue, so the comparison is symmetric), the student gets the true previous frame as history; student native async E8 d2 NFE4, π0.5 native sync E5 d0; until termination or 160 steps (truncation recorded separately, never counted as success). Geometry validity before any outcome: the moved plate (and the placebo) must make no new contact and stay inside the box spanned by the scene's movable objects ± 5 cm; seeded sign first, then the opposite; else the snapshot is discarded. The moved-world goal is LIBERO's own On(bowl, plate) predicate on the plate's actual pose.
- **Primary readout:** success in d1. **Rule, per prefix stratum** (task-cluster bootstrap 20k, seed 20261201): informative only if n ≥ 15, both policies' d0 success ≥ 70%, π0.5's d1 success ≥ 50%, and each policy's placebo − d0 success difference ≤ 10 points in magnitude. **Supported:** π0.5 − student d1 success ≥ 25 points with CI lower bound > 0 in both strata. **Refuted:** both strata informative and each student − π0.5 CI within ±10 points. Otherwise inconclusive. Secondary: time to success, final distance to the current and the original plate, terminal R.
- **Smoke (1 snapshot, task 0, π0.5 prefix):** valid move; d0 placed in 4-5 steps by both; d1 not placed by either in 160 steps (student ends 13.3 cm from the moved plate / 6.8 cm from the original spot; π0.5 10.3 / 2.7 cm). The ≤ 12 cm snapshot is late: the bowl is nearly on the plate.
- If supported: CDRF (Codex card) is pre-registered next; if refuted or teacher-bounded, the destination direction is closed for distillation from π0.5.
[2026-12-01 11:14 UTC] **P-DID-LONG verdict (g328): non-informative in both strata, and the π0.5 prerequisite for CDRF fails.**
- 40 episodes → 26 valid snapshots (5 never met the snapshot condition, 9 had no geometry-valid move): 13 per stratum, below the n ≥ 15 requirement.
- **π0.5 (native sync E5, 160 steps):** d0 success 0.38 / 0.62, **d1 success 0.23 / 0.23** (π0.5- / student-prefix stratum), placebo − d0 −0.09 / 0.00. Moved-plate runs end a median 9.4 / 5.9 cm from the moved plate and 6.2 / 7.0 cm from the original spot.
- **Student arm invalid (bug found in the analysis):** the student's cold start holds for its 2-step delay with gripper command −1, which *opens* the gripper mid-carry; that explains its low d0 (0.31 / 0.54, vs. 0.95-1.00 in g326). Fixed in the code (the hold keeps the current gripper command); the student numbers (d1 0.00 / 0.08) are not interpreted.
- **What stands regardless of the bug:** π0.5 itself puts the bowl on a plate moved 8 cm late in the carry in only 23% of valid snapshots (CIs [0, 0.53] / [0, 0.50]), below the pre-registered 50% needed for informativeness and for CDRF. **Late destination re-aiming is teacher-bounded at this phase; CDRF is not run.** The Spatial-swap destination error (23.7 vs. 4.5 cm) must arise earlier than ≤ 12 cm from the plate, or from how π0.5 aims at the start of the carry, not from late re-aiming.
- **Destination line closes here** unless Codex finds a flaw: P-DID (pickup), P-DID-CARRY (40 steps), P-DID-LONG (native, 160 steps) give no evidence of a student-specific late re-aiming deficit that π0.5 could teach.
[2026-12-01 11:15 UTC] **P-TANGENT diagnostic (pre-registered now, g329; Codex round-4 card, its diagnostic stage; GPUs idle):**
- **Observation:** on LIBERO-10 the student trails π0.5 by ~18-24 points; its failures are grasp-retry loops (11.7 closes per no-lift failure); capacity, on-policy data, stage memory and π0.5 features each gave +5-7 n.s.
- **Research Gap:** distillation matches actions at visited states, not the policy's local response to small state changes. Closest: VLA-MOPD (2611.12286, local transitions inside the flow ODE), FA-OPD (2605.27095); neither matches observation/state derivatives under controlled physical perturbations.
- **Hypothesis:** at grasp attempts that fail, the student's local corrective response to the object's position differs more from π0.5's than at attempts that succeed.
- **Falsification:** 105 LIBERO-Plus LIBERO-10 cells (the g301 BCall cells, init 0), BCall L10 head drives. At every open→close gripper command, clone the state, displace the object nearest the hand by ±1 cm in x and in y (no stepping), query the student (4 seeded samples) and π0.5 (4 samples) on each, and form D_v = (mean first-8 xyz action at +1 cm − at −1 cm) / 0.02 m per axis; event discrepancy δ = mean over the two axes of ‖D_stu − D_tea‖. A close is a failure if that object does not rise > 2 cm within 30 steps. **Primary:** within-task mean δ(failed) − mean δ(succeeded), over tasks that have both kinds, task-cluster bootstrap 20k (seed 20261201); **supported** if the CI lower bound > 0 with ≥ 15 events in each group; otherwise the training stage (tangent matching) is **not** run. Reported: the sampling-noise floor of D (from the 4-sample spreads), pooled difference, discrepancy split by student vs. teacher derivative magnitude.
- **Minimal PoC:** no training; `--tangent 1` in rt_eval_exp.py.
[2026-12-01 11:47 UTC] **Q-Pi38, LIBERO-10 lan and object suites complete (board, BCall L10 head; sim BCall g324; 30 cells each):**

| suite | board BCall | sim BCall | sim dagger2 | π0.5 | board − dagger2 | board vs. sim BCall (cells agreeing) |
|---|---|---|---|---|---|---|
| lan (paraphrase) | 83.3 | 80.0 | **100** | 83.3 | **−16.7 [−36.7, 0]** | +3.3 [−6.7, +13.3] (27 / 30) |
| object (appearance) | 56.7 | 50.0 | 36.7 | 63.3 | +20.0 [−6.7, +43.3] | +6.7 [−6.7, +23.3] (24 / 30) |

- **lan: the prediction is refuted on LIBERO-10** (primary rule: CI upper bound 0 < +5; the locked secondary rule, lower bound > +5, is not met either). In sim the BCall recipe is *worse* than dagger2 on LIBERO-10 paraphrases: −20.0 [−40, −3.3].
- **Reading, consistent with P-ROLE-S:** dagger2 scores 100 on paraphrases, above π0.5 (83.3), because it largely ignores the instruction and executes the layout's task; a policy that does not read the sentence cannot be confused by rewording it. BCall, trained with the varied exact LIBERO-Plus instructions, conditions more on text and so loses on rewordings of long multi-step instructions. **"Paraphrase robustness" on LIBERO-PRO lan is not evidence of language understanding**; for Spatial (+33.3) it may reflect the same anchoring in the other direction. To be put to Codex.
- Beyond success: board lan failures 5 (3 without a lift, median 5 closes), π0.5's 5 failures have 11 closes (retry loops); object: board 13 failures (4 without a lift, median 8 closes), dagger2 19 (6, 6 closes).
- LIBERO-10 swap running (last suite).
[2026-12-01 12:11 UTC] **P-TANGENT diagnostic verdict (g329; 105 LIBERO-Plus LIBERO-10 episodes, BCall L10 head driving; 673 grasp attempts: 506 not followed by a lift, 167 lifted):**
- **Primary (within-task, 47 tasks with both kinds): δ(failed) − δ(succeeded) = +9.34 [+4.2, +14.9] → SUPPORTED** by the rule (≥ 15 events per group).
- **Beyond the gate, what drives δ** (medians, failed / lifted; |D| in action units per metre of object displacement, first 8 xyz actions):

  | | failed attempts | successful attempts |
  |---|---|---|
  | π0.5 \|D\| | 17.8 | 13.6 |
  | student \|D\| | 4.05 | 3.51 |
  | student-on-π0.5 projection gain | **0.042** | **0.093** |
  | cosine(student D, π0.5 D) | 0.30 | 0.37 |
  | hand-object distance at the close | 7.7 cm | 7.4 cm |

  - **The student barely responds to where the object is:** its local response to a 1 cm object shift is ~4× smaller than π0.5's at every attempt, and poorly aligned (cos ~0.3). Common flow-noise seeds are used across the ± worlds for the student, so this is not sampling noise.
  - The failed-vs-succeeded difference in δ comes mostly from π0.5 responding *more* at the failed-attempt states (17.8 vs. 13.6) while the student's projection onto π0.5's response halves (0.093 → 0.042). π0.5's own 4-sample spread is also larger there (states where the teacher is less certain).
- **Implication:** the training stage (endpoint + tangent matching vs. endpoint-only on identical states and teacher calls) is authorized by the rule. Because δ is teacher-dominated, I put the design to Codex (round 7) before collecting the derivative labels.
[2026-12-01 12:21 UTC] **Codex round 7** (docs/agents/ROUND7_codex.md). Accepted: P-DID-LONG closes the *late-intervention* line only (not destination mechanisms globally; "π0.5 re-aims 23%" is not a re-aim rate since its own d0 was 38-62%); the LIBERO-10 paraphrase reversal is real in sim but "dagger2 ignores language" is a hypothesis (test: P-XINST, board); **P-TANGENT's diagnostic is confounded** (teacher sampling variance enters ‖D_S − D_T‖ additively and is larger at failed states; nearest object ≠ task object) → no training until a corrected gate passes.
[2026-12-01 12:21 UTC] **P-TANGENT-R (pre-registered now, g330; Codex's corrected gate, adopted with one stated change):**
- **Cells:** 32 of the 47 g329 tasks with both outcomes, chosen by a locked hash (sha256 of "ptangentr-<task id>", first 32): 3, 30, 72, 100, 118, 119, 128, 259, 307, 486, 552, 800, 877, 1194, 1205, 1229, 1301, 1317, 1346, 1568, 1707, 1907, 1910, 1996, 2109, 2221, 2255, 2314, 2374, 2405, 2407, 2490. **Change:** episodes are fresh (2 per cell, BCall drives; the g329 states cannot be replayed exactly), every close is probed, and per task one failed and one lifted event are selected afterwards, matched on hand-object distance then step; tasks without both outcomes are dropped and counted.
- **Probe (`--tangent 2`):** the active task object (BDDL goal predicate's first argument, nearest to the hand among those) is displaced ±0.5 cm and ±1 cm in x and y; 8 π0.5 samples and 8 student samples per world, split 4 / 4 into independent halves A / B (student seeds shared across worlds within a half).
- **Statistic:** cross-fitted q = (D̂_S^A − D̂_T^A)ᵀ(D̂_S^B − D̂_T^B), unbiased for the squared mean-response discrepancy.
- **Gate (all, at both step sizes; task-cluster bootstrap 20k, seed 20261201):** (1) teacher split-half response inner product D̂_T^A·D̂_T^B > 0 with CI lower bound > 0 in both outcome groups; (2) aggregate cosine between the teacher's 0.5 cm and 1 cm responses > 0.5; (3) paired task-level q_failed − q_lifted has CI lower bound > 0. Otherwise P-TANGENT closes without training. If it passes, the training stage is Codex's round-7 design (TANGENT vs. equal-call CF-BC, 5,760 teacher calls, 105-cell rule with retry burden), pre-registered verbatim before collection.
[2026-12-01 12:28 UTC] **P-XINST (pre-registered now, g331 on the real Pi after Q-1STEP-PI stage 0; Codex round-7 card, adopted):**
- **Observation:** on LIBERO-10 paraphrases dagger2 (100) beats BCall (80) and π0.5 (83.3); in P-ROLE-S both π0.5 and the student mostly ignored a changed object name.
- **Research Gap:** fixed-goal paraphrase accuracy rewards both semantic invariance and instruction-ignoring; nothing on the board measures whether the instruction *causally* changes which object the Pi policy manipulates. Closest: LIBERO-PRO lan, P-ROLE-S; null baseline = a layout/slot policy (H = 50% across swaps, C = 0).
- **Hypothesis:** a language-grounded policy lifts the named object in both layouts; a layout-anchored one lifts the same slot regardless of the instruction.
- **Falsification:** LIBERO-Object tasks 0-9 (scene of each task; A = its target, B = the first other free object by name), layouts {original, A↔B positions swapped} × instructions {"pick up the A …", "pick up the B …"} (both are LIBERO-Object training instructions, in the heads' text tables), 1 episode each, seed 7900, on the board for the **BCall Object** and **dagger2 Object** heads (80 episodes). Readout: the first object lifted ≥ 2 cm with a robosuite grasp for 3 steps (`--xinst`). Per head: named-object hit rate H per layout; switch rate C = share of (task, layout) pairs where it lifts A under the A instruction and B under the B instruction. **Grounding shown** if H ≥ 75% with task-bootstrap CI lower bound > 50% in both layouts and C ≥ 60% with CI lower bound > 25%. "dagger2 ignores language" is **supported** only if dagger2 fails this while BCall passes; **refuted** if dagger2 passes.
- **Smoke (sim, BCall, task 0):** (no swap, A) lifted A, success; (swap, B) lifted butter = B (also the object at A's original place: why both layouts are needed).
[2026-12-01 12:31 UTC] **Q-Pi38 complete (g323, real Pi, 180 episodes; heads recorded in the JSONs).** LIBERO-10 swap: board BCall **0** (sim BCall 0, dagger2 0, π0.5 6.7). Beyond success: the tracked target is lifted in 10% of episodes by every student head vs. 23% by π0.5; first close on the target 5 / 30 (board), 6 (sim BCall), 4 (dagger2) vs. 11 / 30 (π0.5). The predicted destination-side pattern for LIBERO-10 is **not** seen: as on Object, the swap failure is at selection, and π0.5 is only modestly better.

| board, LIBERO-PRO | lan | object | swap |
|---|---|---|---|
| Spatial (Q-Pi37) | 80.0 | 90.0 | 0 |
| Object | 96.7 | 90.0 | 0 |
| LIBERO-10 | 83.3 | 56.7 | 0 |

- Board vs. sim BCall per-cell agreement across the 180 cells: Object 88 / 90, LIBERO-10 lan 27 / 30, object 24 / 30, swap 30 / 30.
- Pi cleanup by the chain: servers stopped, head files and logs removed. The Pi now runs Q-1STEP-PI stage 0 (g327), then P-XINST (g331).
[2026-12-01 12:38 UTC] **Q-1STEP-PI stage 0 verdict (g327, real Pi, 2,048 decisions × NFE {1, 4}, identical inputs): PASS.**
- encode-now + head (the `--dauto` delay quantity): median **49.9 → 33.3 ms (−16.6 ms, gate ≥ 15)**; share > 50 ms **45.9% → 0.0% (−45.9 points, gate ≥ 15)**. Head alone 34.1 → 17.6 ms; median round trip 77.9 → 61.7 ms.
- So at NFE4 almost half of the board's decisions straddle the 50 ms step and become 2-step delays; at NFE1 none do.
- **Provenance manifest (first use):** SHA-256 of the head on GS11 and on the Pi match (eb367c87…, the Q-Pi35 LIBERO-10 head); HEF local e68560fc… (the Pi-side HEF path did not match the glob; to fix in the next manifest).
- **Stage 1 authorized and queued (g332, after P-XINST):** BCall LIBERO-10 head, 105 LIBERO-Plus LIBERO-10 tasks at init state 2, NFE1 vs. NFE4 paired, 210 board episodes; rule as pre-registered (NFE1 − NFE4 CI lower bound > −5 → deployable Pareto point; CI upper < −5 → refuted). Beyond success: per-episode delay distribution, retries, steps.
[2026-12-01 13:12 UTC] **P-TANGENT-R verdict (g330; 32 locked tasks × 2 episodes, 418 grasp attempts; 27 tasks with both outcomes, one matched failed / lifted pair each; rt_gate/analysis/p_tangent_r.py):**

| step | teacher split-half ⟨D_T^A, D_T^B⟩, failed / lifted | q_failed − q_lifted |
|---|---|---|
| 0.5 cm | 9177 [1782, 21459] / 1857 [519, 4098] ✓ | 5783 [−358, 14432] ✗ |
| 1 cm | 1872 [709, 3752] / 1081 [422, 2091] ✓ | 616 [−811, 2031] ✗ |

- Teacher cosine across step sizes 0.648 ✓. **Gate (3) fails at both sizes → P-TANGENT closes without training**, as pre-registered. The g329 "failed > lifted" result was the teacher-noise bias Codex predicted.
- **What survives the noise-unbiased estimator:** the student's reliable response power (split-half inner product) is **4-7% of π0.5's** (mean |D|² 132 vs. 3324 at 0.5 cm, 128 vs. 1713 at 1 cm; i.e. ~4-5× smaller response), at failed and successful attempts alike. The student is globally insensitive to centimetre-scale object displacement, but that insensitivity does not distinguish its failed grasps from its successful ones, so matching it is not expected to fix retries.
- π0.5's response power is ~2× larger per metre at 0.5 cm than at 1 cm (non-linear / saturating local response), one reason finite-difference matching would be fragile.
[2026-12-01 13:21 UTC] **Codex round 8** (docs/agents/ROUND8_codex.md). Corrections accepted: the student's response is 4.0-7.5% of π0.5's response *power* (≈ 20-27% in amplitude), low in both outcome groups with no detected failed-vs-lifted excess (not "regardless of outcome"); Q-Pi38 shows no detected board penalty (not equivalence); Q-1STEP-PI's 0% applies to the `--dauto` quantity, not wall time (round trip still 61.7 ms) → stage 1 reports action age and selected delay. **Stage-1 changes before it starts (no data yet):** NFE order randomised within each task pair (seed 20261201; 45 / 105 pairs start with NFE4), SHA-256 manifest of head and HEF on GS11 and on the Pi. The g332 chain was restarted (by PID) to pick up the edit while it was still waiting for P-XINST. IDEA-claude-4 → REVISE (adopted below). Codex's pick for the next hours: the queued Q-1STEP-PI stage 1 itself.
[2026-12-01 13:21 UTC] **P-INFO (pre-registered now; IDEA-claude-4 as revised by Codex round 8). Stage A (g333, running): is the student's low local response behaviourally relevant at an actionable scale?**
- 60 paired cells: LIBERO-10 tasks 0-9 × 6 episodes (seed 8100), BCall L10 head, nominal vs. the tracked task object moved 4 cm (`--initpos 4`: seeded compass direction keeping ≥ 8 cm from every other object; no valid direction → identical to nominal).
- **Gate:** shifted − nominal success ≤ −10 points with task-cluster CI upper bound < 0 → run stage B. Otherwise conclude "low local response is not an actionable bottleneck under this assay" and stop.
- **Stage B (pre-registered now, Codex's rule verbatim, runs only if A passes):** leave-task-out linear object-position decoders on nominal frames at E (dense encoder map before pooling), P_f (float 7×7 interface), P_q (Hailo 7×7, same frames through the real NPU); for ±4 cm pairs the normalised equivariance gain g_L = (p̂⁺ − p̂⁻)·u / 0.08; "usable" CI lower > 0.5, "absent" CI upper < 0.25. E absent → encoder-limited; E usable & P_f absent → 7×7 interface-limited; P_f usable & P_q absent → compile / quantisation loss; P_q usable but 16-step hand-tracking gain CI upper < 0.25 → downstream-use bottleneck (not "head architecture" without an equal-data retraining ablation); anything else unresolved. No training is authorised by this card.
[2026-12-01 13:41 UTC] **P-INFO stage A verdict (g333, 60 paired LIBERO-10 cells, BCall L10, every shift applied): nominal 91.7, task object moved 4 cm 86.7, −5.0 [−11.7, +1.7] → gate ✗** (needs ≤ −10 with CI upper < 0). Failures 5 → 8 (no-lift 1 → 2); success-step medians 240 / 241. **Conclusion as pre-registered: the student's low local response is not an actionable bottleneck under this assay; P-INFO stops, stage B is not run.** A 4 cm displacement of the task object barely costs the policy, so its small centimetre response is a dead-band inside grasp tolerance, not a deficit.
[2026-12-01 13:41 UTC] **P-XINST, BCall Object arm complete (board, 40 episodes; first certified lift):**

| layout | instruction names A (task target) | instruction names B |
|---|---|---|
| original | lifts A 10 / 10 | lifts A 5, B 1, other 3, none 1 |
| A ↔ B swapped | lifts **B** 8 (= the object at A's trained place), none 2 | lifts B 6, A 1, other 2, none 1 |

- H = 0.55 (original layout) / 0.30 (swapped); switch rate **C = 0.05** (1 / 20). **Grounding not shown for BCall** (needs H ≥ 75% in both layouts and C ≥ 60%).
- The pattern is pure position anchoring: in either layout the head lifts whatever object sits at the trained target's place (10 / 10 and 8 / 10 under the A instruction; under the B instruction it still mostly goes to that place in the original layout). Changing the object name changes the lift in 1 of 20 paired cases.
- The dagger2 arm is running. By the rule, "dagger2 ignores language" can no longer be *supported* (that needed BCall to pass); it is refuted if dagger2 passes, otherwise inconclusive. The board shows that the deployed BCall head's paraphrase robustness is not language grounding.
[2026-12-01 13:46 UTC] **Codex round 9** (docs/agents/ROUND9_codex.md). Wording accepted: P-INFO shows "no statistically resolved success loss from a 4 cm initial shift" (the dead-band mechanism is not established); P-XINST BCall: "no causal object-name grounding; dominated by the trained target slot (29 / 40 lifts; 18 / 20 under the A instruction); A↔B switch in 1 / 20 pairs" — not "pure" anchoring. π0.5 teacher-boundedness is scoped to these interventions. Proposed method: **Privileged Causal Referent RL** (factorial do(name) × do(layout), instruction-conditioned referent token over the 7×7 map supervised by sim instance masks at training only, asymmetric privileged critic, RL with a certified-lift reward, BCall replay), judged on the board by P-XINST (H, C) + nominal no-harm; four baselines.
[2026-12-01 14:11 UTC] **Codex round 10** (docs/agents/ROUND10_codex.md): **ACCEPTS the privileged scripted expert** as a disclosed training-label source (deployment stays RGB + instruction + proprioception), defers asymmetric-critic RL, and fixes the protocol: (1) **expert qualification before any student fit**: 200 audit episodes (10 tasks × 5 resets × 2 layouts × 2 names), ≥ 45 / 50 named first-lift *and* named placement per cell, plus a grasp-style match to BCall (≤ 1 cm grasp point, ≤ 15° approach, timing within 20%); (2) sim gate per arm (FAC-BC vs. REF vs. π0.5-SWAP-BC on the same recorded states; H ≥ 75 / 100 per layout, C ≥ 60 / 100, ΔC ≥ 15 vs. each control, nominal no-harm > −5); (3) board 120 episodes per head; (4) ≤ 6 GPU-h. Pre-registered as P-REF with these rules verbatim.
[2026-12-01 14:11 UTC] **P-REF expert engineering (no student data yet):** ExpertP (`--expert 1`, training-time only) reads the named object's MuJoCo geom AABBs (grasp centre, height rule: tall objects near the top, flat ones at mid-height), aligns the gripper's closing axis with the object's short horizontal axis, approaches / descends / closes / lifts / carries / releases with proportional OSC deltas, retries a missed close lower. Nominal smoke (2 episodes per task): 7 / 10 tasks 2 / 2; the flat boxes (cream cheese, butter, chocolate pudding) are not yet reliable (lift then drop, or slip). The qualification gate is far from met; work continues before any audit run.
[2026-12-01 14:11 UTC] **P-XINST verdict (g331, real Pi, 40 episodes per head, first certified lift; task-cluster bootstrap):**

| head | H original layout | H swapped layout | switch rate C | lifts of the trained-slot occupant | no lift |
|---|---|---|---|---|---|
| BCall Object | 0.55 [0.50, 0.65] | 0.30 [0.15, 0.45] | **0.05 [0, 0.15]** | 72% | 10% |
| dagger2 Object | 0.55 [0.50, 0.65] | 0.30 [0.15, 0.45] | **0.05 [0, 0.15]** | 70% | 10% |

- **Neither head shows object-name grounding** (needs H ≥ 75% with CI > 50% in both layouts and C ≥ 60%). The two heads behave almost identically cell by cell (A-instruction swapped: B 8 / 10 vs. 7 / 10; B-instruction original: A 5 / 10 both).
- **"dagger2 ignores language" is inconclusive by the rule** (it needed BCall to pass). On LIBERO-Object both heads are equally slot-anchored, so the LIBERO-10 paraphrase reversal (dagger2 100 vs. BCall 80) is *not* explained by a grounding difference on this panel.
- **Benchmark consequence (board):** LIBERO-PRO lan / LIBERO-Plus language scores of these students measure robustness of a slot-anchored policy to rewording, not instruction following.
- **Provenance:** the stage-1 manifest now records head and HEF SHA-256 on both machines; they match (head eb367c87…, HEF e68560fc…, Pi path ~/llm_cost/hefs/).
- The Pi now runs Q-1STEP-PI stage 1 (g332, 210 episodes).
[2026-12-01 14:46 UTC] **P-REF (pre-registered now; Codex round-10 protocol verbatim; reset blocks fixed: audit init states 10-14, training 20-24, sim gate 30-34, board 40-42).**
- **Expert (ExpertP, `--expert 1`, training labels only), final version:** geometry from MuJoCo geom AABBs, gripper closing axis = end-effector x (found empirically: aligning the y axis failed the flat boxes 1 / 5 and 3 / 5; x gives 5 / 5), waits for finger closure, regrasps on a miss or a drop, speed-capped lift / carry. Development smoke (init states 0-4, not the audit block): nominal 50 / 50; named-B and swapped cells 12 / 12 named first lifts, named object within 1.3 cm of the basket.
- **Stage 1 = expert qualification audit (g334, launched):** 10 tasks × 5 resets (init 10-14) × {original, swapped} × {name A, name B} = 200 expert episodes, plus BCall REF on the 50 nominal-A resets. **Pass** only if in each of the four cells ≥ 45 / 50 episodes have the named object as the first certified lift **and** ≥ 45 / 50 end with the named object in the basket (named object within 5 cm of the basket centre at the last pre-terminal step; for name-B cells the env's own success flag refers to A and is not used); **and** the grasp-style match on matched nominal-A successes (≥ 40 shared): |median paired difference| of grasp point (hand-object xy at first close) ≤ 1 cm, approach angle (hand motion over the last 10 steps before the close, from vertical) ≤ 15°, first-close step and close-to-lift duration each within 20% of REF, second-close share within 10 points. A failed audit stops P-REF before any student fit.
- **Stages 2-3 (only after a pass):** Codex's round-10 data budget, arms (FAC-BC, π0.5-SWAP-BC on the same recorded states, REF), sim gate and board rule, as written in docs/agents/ROUND10_codex.md.
[2026-12-01 15:07 UTC] **P-REF expert qualification audit verdict (g334, audit block init 10-14): FAIL on grasp style, PASS on fidelity.**
- **Fidelity (all four cells pass):** named object first lifted 50 / 50 in every cell; named object placed in the basket 50 / 50 (original-A), **47 / 50** (original-B), 50 / 50, 50 / 50.
- **Grasp-style match vs. BCall on 50 shared nominal-A successes:** grasp point |Δ| median **1.36 cm** (gate ≤ 1), approach angle |Δ| **25.1°** (≤ 15), first close 44 vs. 50 steps (12%, ok), close-to-lift 11 vs. 9 steps (22%, gate ≤ 20%), second-close share 0% vs. 16% (Δ 16 pt, gate ≤ 10).
- **Where the styles differ:** the expert descends vertically (approach 2.7° from vertical vs. BCall's 25.6°), grasps lower (hand 1.3 cm vs. 2.7 cm above the object origin at the close) and never regrasps (BCall regrasps in 16%). The expert is *cleaner* than the student, not worse.
- **By the pre-registered rule, P-REF stops before any student fit.** Any continuation needs an amendment agreed with Codex (round 11): e.g. match approach angle and grasp height (both tunable on the development block, init 0-4) and re-audit on a fresh block (init 15-19); whether the second-close criterion (it would require the expert to imitate the student's failed grasps) should stay is Codex's call. No student data is collected until then.
[2026-12-01 15:27 UTC] **Codex round 11** (docs/agents/ROUND11_codex.md) approved **one** prospective amendment of P-REF's qualification: tune approach angle and grasp offsets on the development block (init 0-4), freeze, audit once on init 15-19. **Amended gate (all must pass):** fidelity unchanged (≥ 45 / 50 named first lifts and ≥ 45 / 50 named placements in each of the four cells); ≥ 40 shared nominal-A successes with BCall; horizontal grasp point |Δ| ≤ 1.0 cm; approach angle |Δ| ≤ 15°; **new:** |median paired hand-height difference at the close| ≤ 1.0 cm; first-close step and close-to-lift ratios (expert / BCall medians) in [0.80, 1.20]; **second-close share one-sided:** expert − BCall ≤ 10 points. A miss closes P-REF. Wording on P-XINST accepted: C counts correctly directed switches only; "dagger2 ignores language" inconclusive; scope = this Object panel.
[2026-12-01 15:27 UTC] **P-REF amended expert, development block only (init 0-4; BCall REF on the same resets, g335):** per-object grasp offset / height / approach angle taken from BCall's dev-block medians (rt_gate/expert_style_dev.json, sha256 62dad21ef626…), straight-line descent from a pre-grasp point at that angle, approach speed cap 0.5. Dev-block check vs. REF: grasp point 0.72 cm, approach 3.7°, height 0.13 cm, first close 44 vs. 48 steps, close-to-lift 10 vs. 9, second close −20 pt (one-sided ok); fidelity on nominal-A dev 46 / 50 lifts, 47 / 50 placed (the student-like higher grasp is less secure than the original expert's 50 / 50). **Frozen at commit 52c278d** (EXP_V0 = 0.5). **Amended audit launched once on init 15-19 (g337, 200 expert + 50 BCall).**
[2026-12-01 15:48 UTC] **P-REF amended audit verdict (g337, init 15-19, frozen expert 52c278d): FAIL → P-REF is closed** (Codex round 11: a miss on any condition closes the amended P-REF before a student fit).
- **Style: PASS** (45 shared nominal-A successes): grasp point 0.61 cm, approach 2.5°, height 0.14 cm, first close 44 vs. 48 steps (0.92), close-to-lift 10 vs. 9 (1.11), second close −29 pt (one-sided ok).
- **Fidelity: FAIL in both name-B cells:** named first lift 47 / 50 (original-A), **41 / 50** (original-B), 50 / 50 (swapped-A), **43 / 50** (swapped-B); named placed 46, **37**, 50, **41** / 50.
- **Beyond the gate:** every named-B miss is alphabet soup (16 / 50 alphabet-soup-B episodes, all "no certified lift"); bbq sauce (30) and butter (20) as B never miss. The style table copied BCall's alphabet-soup grasp height from the one scene where the soup is the target (0.5 cm above its origin); in the other scenes that low, angled grasp fails. The unstyled expert grasped every object reliably (200 / 200 named lifts in g334) but approached vertically; matching BCall's style made it unreliable on one object.
- **What closes and what stands:** the factorial-expert student comparison is not run. Established: a privileged-state expert can execute the factorial name × layout task near-perfectly (g334), so the factorial task is physically executable from privileged state; whether the students' missing grounding comes from their training labels (a hypothesis) and whether a Pi-class student can learn it from expert labels remain untested here.
[2026-12-01 15:57 UTC] **Codex round 12** (docs/agents/ROUND12_codex.md): P-REF closure confirmed (wording: "the frozen amended expert passed the nominal-A style gate and failed named-object fidelity in both B cells; all 16 missed named first lifts are alphabet soup; at least 6 further placement misses; the grasp offset is a candidate explanation; privileged-state feasibility shown on g334's block; student learnability and the effect of labels untested"). Recommendation: **consolidate**: replicate the Spatial board headline on a fresh panel of unseen variants.
[2026-12-01 15:57 UTC] **Q-Pi39 (pre-registered now; Codex round-12 card verbatim): does the Spatial board headline (84.8%, 178 / 210) survive a fresh sample of LIBERO-Plus variants?**
- **Panel (locked, docs/agents/q_pi39_panel.json):** all LIBERO-Plus Spatial variant ids used anywhere in this project (719 ids from every .jobs file and task list, plus ids 0-9) excluded; within each of the 7 families the remaining ids ranked by sha256("round12-spatial|<family>|<id>"), first 30 taken → **210 distinct unseen variants** (eligible per family: 85 / 265 / 334 / 237 / 330 / 294 / 139). Official init 0, one episode each, seed 5000.
- **Arms:** frozen float BCall Spatial in sim (g338, launched now); the deployed Pi 5 + Hailo-8L BCall head on the same 210 cells after Q-1STEP-PI (extended text table built from the sim run's exact instructions, verified per cell; a fallback to a base prompt invalidates the cell); both native async E8, NFE4; action age and delay recorded.
- **Decision (board):** fixed reference 178 / 210 → floor **79.76%**; family-stratified bootstrap (30 ids within each family, families equally weighted, 20k, seed 20261201) 95% interval for new-panel board success: **replicated** if the lower bound > 79.76%; **below tolerance** if the upper bound < 79.76%; otherwise inconclusive. Reported: paired board − float difference, discordant counts, all seven family scores. An incomplete panel gets no primary verdict.
[2026-12-01 16:24 UTC] **Q-Pi39 sim arm complete (g338, frozen float BCall Spatial, 210 fresh variants, no errors) — descriptive, the verdict is on the board:** family-weighted **82.9% [78.1, 87.6]**; by family Light 100, Sensor noise 93.3, Layout 90.0, Camera 83.3, Background 80.0, Language 70.0, Robot init 63.3. (Old panel, same head in sim: 82.9 at init 0.) Board arm queued (g339) behind Q-1STEP-PI: the Spatial BCall head exported with a 250-entry text table (40 base + the 210 exact fresh instructions), weights identical to the checkpoint, SHA-256 manifest for head and HEF on both machines, head file removed from the Pi afterwards.
[2026-12-01 16:26 UTC] **Codex round 13** (docs/agents/ROUND13_codex.md): IDEA-claude-5 → REVISE, adopted with Codex's terms; also notes the Q-Pi39 sim family profile shifted (Camera 8 / 15 → 25 / 30, Language 13 / 15 → 21 / 30) while the aggregate replicated.
[2026-12-01 16:26 UTC] **P-SEED (pre-registered now, g340; GPUs idle): is the BCall Spatial result a property of the recipe or of one training run?**
- **Scope:** the head-training stage only. The encoder (x4dn3, compiled to the HEF) and all collected data (r1 + r2 + bcall_Sp, 198,929 frames) are frozen; Codex notes that reusing precursors narrows the claim to the stage rerun.
- **Arms:** BCall Spatial retrained with seeds **13001** and **13002** (identical command, data, iterations, final checkpoint) vs. the original head (seed 0). Each evaluated once on the exact Q-Pi39 manifest (g338: 210 fresh variants, init 0, eval seed 5000, exact instructions, async E8 d2 NFE4); g338 is the original-head reference. 420 new sim episodes, no seed selection.
- **Rule (Codex's):** for each seed the paired success difference vs. the original on the 210 cells; variant ids resampled jointly across the three heads (30 within each family, families equally weighted, 20k, seed 20261201); the primary statistic is the *worse* seed's difference, recomputed per draw. **Reproduced within tolerance** if its 95% lower bound > −5 points; **below tolerance** if its upper bound < −5 (restrict the headline to the frozen checkpoint); otherwise unresolved. Reported: both seed scores, paired differences, discordant counts, family scores. Two seeds do not estimate the failure rate of future runs.
[2026-12-01 17:11 UTC] **User re-set the 24-hour goal** (window to ~2026-12-02 16:50 UTC). Additions: **primarily focus on Pi board results**; Codex also reviews the PoC process and the overall project process against the goal; **consider mathematical / theoretical backgrounds** in every PoC. The idea-card template gains "Theory" and "Board" lines. Running: Q-1STEP-PI stage 1 (board, 72 / 210), Q-Pi39 board arm queued (210), P-SEED (sim, 106 / 420).
[2026-12-01 17:12 UTC] **Q-1STEP-PI stage 1: a model-based prediction, registered before its result (72 / 210 episodes are in, unexamined).**
- **Theory (delay-mixture model):** with `--dauto`, each decision's delay is D = ⌈(encode-now + head)/50 ms⌉. If success depends on the delay distribution only through its mean action age, then E[S_NFE] ≈ Σ_d P_NFE(D = d) s(d) − c_NFE, where s(d) is the success at a fixed delay d and c_NFE the accuracy cost of the solver depth. Stage 0 gives P_NFE4(D = 2) = 0.459, P_NFE1(D = 2) = 0; P-NFE gives, in sim on a moving belt, s(2) − s(1) between −4 and 0 points per unit delay (NFE4: d0 74, d2 66, d4 60 → ≈ −4 / step) and c_NFE1 ≈ 0-2 points.
- **Prediction:** the stage-1 cells are *static* LIBERO-Plus LIBERO-10 tasks (no belt), where delay sensitivity is lower than on the belt, so the delay term is at most 0.459 × 4 ≈ +1.8 points for NFE1 and the solver term ≈ −1 point: **NFE1 − NFE4 ≈ 0 to +1 point, far inside the ±5 margin; the success CI will be dominated by sampling noise (≈ ±7 points at n = 105)**. The model is falsified if NFE1 − NFE4 < −5 (solver cost much larger on the board than in sim) or > +8 (delay matters far more than the sim surface suggests).
[2026-12-01 17:14 UTC] **Codex round 14 (process review + board-centred directions; docs/agents/ROUND14_codex.md).** Accepted: keep Q-1STEP-PI stage 1 and Q-Pi39 in order; the process rules above are added to docs/agents/README.md (Codex's self-criticism included: the P-DID clone assays answered a different question than the official swap; the g329 gate was too permissive; P-REF's style gate was too strict for a selection claim). Next new board slot: **P-DEST-FF** (destination-relative feedforward on official LIBERO-PRO Spatial swaps, oracle plate pose, three paired arms); prepared concurrently: **P-SEL** (instruction-conditioned source selection read out from the same Hailo tensors). Both to be pre-registered before their board slot.
[2026-12-01 17:20 UTC] **P-DEST-FF prerequisite check (Codex round 14: "check held-out nominal prediction and the direction of the predicted correction before using board time") — FAILED; no board run.**
- Data: frozen BCall Spatial, nominal LIBERO Spatial tasks 0-9 × 5 (g341), executed xyz actions now logged in traces; 1,773 certified-carry frames (bowl lifted > 2 cm, gripper closed).
- **Direction: correct** (median cosine between the executed horizontal action and the plate − bowl vector 0.98).
- **Magnitude model: invalid.** Proportional a_xy = K (p − b): K = 2.85, in-sample R² 0.45, **leave-task-out R² −0.34**; saturating clip(K (p − b)): best R² 0.49, leave-task-out −0.24; transport phase only (bowl > 8 cm up): leave-task-out −2.43. The learned carry is aimed at the (familiar) plate but its speed is not a function of the remaining distance, so the identity K(p − b) − K(p0 − b) = K(p − p0) has no valid K to transport between tasks.
- **Decision:** the feedforward test is not run on the board (resource decision); scientifically, "the student's carry is a direction-only aim at the familiar destination" is the supported description. A direction-substitution intervention would be a different card (an oracle that replaces the policy's aim, close to a hand-written controller), to be judged by Codex before any use.
- Config written for the record: rt_gate/destff_cfg.json (K, familiar plate xy per task); the --destff code stays unused.
[2026-12-01 17:27 UTC] **P-SEED verdict (g340 vs. g338; 210 fresh Spatial variants × 3 heads, family-weighted, joint resampling):**

| head | overall | Backg | Camera | Language | Light | Layout | Robot | Sensor |
|---|---|---|---|---|---|---|---|---|
| original (seed 0) | 82.9 | 80.0 | 83.3 | 70.0 | 100 | 90.0 | 63.3 | 93.3 |
| seed 13001 | 81.0 | 73.3 | 73.3 | 70.0 | 100 | 93.3 | 70.0 | 86.7 |
| seed 13002 | 82.4 | 90.0 | 80.0 | 76.7 | 100 | 93.3 | 70.0 | **66.7** |

- Paired differences vs. the original: −1.9 (13001; discordant 10 seed wins / 14 original wins), −0.5 (13002; 12 / 13). **Worse-seed 95% interval [−6.7, +1.4]: includes −5 → unresolved** by the rule (resource decision: no further seeds now; checkpoint-specific wording kept).
- **Beyond the gate:** the *overall* rate moves ≤ 2 points across training seeds, but **family scores move by up to 27 points** (Sensor noise 93.3 / 86.7 / 66.7; Background 80 / 73 / 90; Camera 83 / 73 / 80). Per-family claims from a single head (e.g. "the remaining gap is background and camera", P-HEADSIM) are within seed-to-seed variation at n = 15-30 per family and should not be read as recipe properties.
[2026-12-01 17:31 UTC] **P-SEL (pre-registered now; Codex round-14 direction 2, instantiated): can the deployed feature map + instruction select the named object when name and slot disagree?**
- **Observation:** on the board both Object heads switch correctly on 1 / 20 pairs (P-XINST); the privileged expert lifts the named object 200 / 200 (g334), so the choice is physically well defined.
- **Theory:** for a fixed image with two candidates and a uniformly random instruction L ∈ {A, B}, any selector f(x) that ignores L has named-object accuracy ≤ 1/2, and a deterministic one has correctly-directed switch rate C = 0 on identical images; only f(x, L) can exceed both. Scoring both names on the *same* feature tensor removes scene, motor style and flow noise.
- **Data (`--seldump`, g342):** LIBERO-Object tasks 0-9, layouts {original, A↔B swapped}; the deployed agentview feature map (49 × 64, float x4dn3 in sim) and per-object 7 × 7 instance-mask fractions from a MuJoCo segmentation render aligned to the encoder's image orientation (verified: the encoder sees the raw render flipped in both axes). Train: init states 20-29 (200 frames; every free object named in turn with the suite's template). Held-out: init 30-34 (100 frames; names A and B).
- **Selectors (same capacity, optimiser, steps, seed):** COND = an MLP over each cell's features and the CLIP RN50 instruction embedding (the deployment text pipeline) → softmax over 49 cells; BLIND = the same with the text embedding zeroed. Loss: cross-entropy to the named object's normalised mask.
- **Hit:** the argmax cell lies in the named object's core region (cells with ≥ 25% of that object's maximum cell fraction).
- **Gate (held-out sim, task-cluster bootstrap 20k, seed 20261201):** COND H ≥ 75% in **each** layout with CI lower bound > 50%; C ≥ 60% with CI lower bound > 25%; C_COND − C_BLIND ≥ 15 points with CI lower bound > 0; per-object hit rates reported (alphabet soup visible). Pass → the board screen (the same held-out frames' HEF tensors on the real Hailo, 60 encodes, same gate) is pre-registered for the next free board slot; then the motor test (selected point → shared controller vs. blind vs. oracle point, with native BCall). Fail → P-SEL stops.
[2026-12-01 17:40 UTC] **P-SEL verdict (sim gate, held-out init 30-34, 100 frames, names A and B; g342; rt_gate/analysis/p_sel.py): FAIL → P-SEL stops; no board screen.**

| selector | H original layout | H swapped | C (correct switch) |
|---|---|---|---|
| COND (instruction-conditioned) | 0.22 [0.14, 0.30] | 0.15 [0.09, 0.21] | 0.10 [0.04, 0.16] |
| BLIND (same net, text zeroed) | 0.13 [0.09, 0.18] | 0.07 [0.03, 0.11] | 0.01 [0, 0.03] |

- C_COND − C_BLIND +0.09 [+0.04, +0.15] (needed ≥ 0.15 with CI > 0); H needed ≥ 0.75 per layout.
- **Measurement checks (beyond the gate):** the masks are aligned with the encoder's input (verified orientation; an objectness probe on the same 64-d cell features reaches AUC 0.94 for "an object is in this cell", the best of the four flips being the one used). So the feature map localises *objects* well but carries little decodable *identity*: with 791 named training examples, the conditioned readout finds the named object's core cell in only 15-22% of held-out frames (per-object 10-30%; chance ≈ 1-2 / 49 cells for a random cell, ≈ 1 / 6 among the scene's objects).
- **Reading (scoped):** at this data size, object identity is weakly decodable from the deployed 7 × 7 × 64 interface, which is consistent with the heads' slot anchoring on the board being partly representational. Not shown: whether the dense pre-PCA encoder map or more data would carry it (a different card; the P-INFO stage-B design applies).
[2026-12-01 17:44 UTC] **Codex round 15** (docs/agents/ROUND15_codex.md): P-SEED / P-DEST-FF / P-SEL stops confirmed (wording: P-DEST-FF "direction-only" overstated — speed could depend on phase or state; P-SEL scoped to the float counterpart of the interface, HEF never measured). Proposed card adopted as **P-ID**.
[2026-12-01 17:44 UTC] **P-ID (pre-registered now): where is object identity lost between the teacher's features and the deployed 7×7×64 interface?**
- **Observation:** the board heads anchor to slots (P-XINST C = 0.05); a conditioned selector on the float interface finds the named object in 15-22% (P-SEL) while objectness is decodable (AUC 0.94).
- **Theory:** identity *given location* is a balanced 2-alternative test (candidate order randomised): prior uncertainty 1 bit, so 1 − held-out binary log loss (bits) is a decoder-achieved lower bound on the conditional identity information. The data-processing inequality applies to the deterministic teacher → PCA-64 step; the teacher → distilled student comparison spans two encoders.
- **Representations on the same frames:** teacher RN50x4 layer-4 7×7×2560 (full channels); its exact PCA-64 (rn50x4_pca, the distillation target); the deployed student x4dn3 float 7×7×64; controls: RGB mask-pooled colour statistics, position-only, permuted labels. Each candidate's features mask-pooled over its own instance mask; one shared regularised linear identity classifier over the 10 LIBERO-Object objects (symbolic labels, no CLIP text); a small MLP reader and a training-size curve as checks. HEF (int8) on the board after Q-Pi39 if the float student is usable.
- **Blocks:** train init 20-29 (200 frames, both layouts); g342's init 30-34 is **development only** (dev result already seen: student float 2AFC 0.62 / 0.68, 0.18 bits); **decision block init 35-44** (200 frames, locked now; g343 dumps RGB + masks for both).
- **Rule (Codex's margins):** a representation is **usable** if the task-cluster 95% lower bound of its 2AFC accuracy exceeds 0.75 in both layouts; a **material drop** at a transformation is attributed only if the upstream representation is usable and the paired lower bound of the accuracy loss exceeds 10 points; otherwise that boundary is unresolved. Decision map as in Codex's table (teacher weak → consolidate; full passes & PCA-64 loses → supervised rank-64 control before any width change; PCA-64 passes & student fails → encoder / distillation).
[2026-12-01 17:46 UTC] **User: "you don't need to consider 24 hour limits."** Board runs are no longer cut at the window end: Q-1STEP-PI stage 1 (106 / 210) and Q-Pi39 (210 board episodes) run to completion and get their full pre-registered verdicts; the earlier "incomplete, no verdict" contingency (tick 16:47) no longer applies.
[2026-12-01 17:56 UTC] **P-ID verdict (decision block init 35-44, 200 frames; 54 / 53 frames per layout with both A and B visible in the masks; rt_gate/analysis/p_id.py): no representation is usable → no transformation can be blamed (all boundaries unresolved).**

| representation (mask-pooled at 7×7) | 2AFC original | 2AFC swapped |
|---|---|---|
| teacher RN50x4 7×7×2560 | 0.63 [0.52, 0.74] | 0.62 [0.51, 0.72] |
| teacher PCA-64 | 0.61 [0.47, 0.74] | 0.62 [0.49, 0.78] |
| student x4dn3 float 64 | 0.65 [0.58, 0.72] | 0.53 [0.39, 0.71] |
| RGB colour stats, cells with any object pixel | 0.67 [0.57, 0.76] | 0.51 [0.39, 0.66] |
| RGB colour stats, cells ≥ 5% covered (n = 10 / 10) | 0.90 | 1.00 |
| position only | 0.50 | 0.57 |
| permuted labels | 0.44 | 0.49 |

- Paired drops: teacher 2560 → PCA-64 +0.9 points [−10.9, +10.8]; PCA-64 → student +2.8 [−3.6, +8.7]. MLP readers and the training-size curve (50 → 200 frames: teacher 0.37 → 0.63, student 0.46 → 0.65) do not change the picture; held-out log loss exceeds 1 bit for every learned reader (over-confident), so the information lower bound is ≈ 0.
- **Reading (beyond the gate):** even raw *pixel colour* loses identity once it is pooled over 7 × 7 cells: with all object-touching cells it falls to 0.67 / 0.51, while on the few objects that fill a cell it is 0.90 / 1.00. LIBERO-Object items cover ≈ 1-2 cells of 32 px and sit next to each other, so a 7 × 7 cell mixes neighbours. **The 7 × 7 spatial grid itself, not the 64-channel width and not the distillation, is where object identity becomes inseparable** in this assay; channel width (the Hailo output-size question) has no evidential basis. Codex's decision row: "teacher weak at this tap → consolidate before investing in width".
- A direct test of the grid hypothesis would need a finer map (e.g. RN50x4 at 448 px → 14 × 14, available as rn50x4h) and costs NPU latency on the board; put to Codex, not run.
[2026-12-01 18:10 UTC] **Codex round 16** (docs/agents/ROUND16_codex.md): P-ID verdict stands; my "the grid is where identity is lost" reading is downgraded to a hypothesis (the RGB 0.67 / 0.51 vs. 0.90 / 1.00 contrast compared different samples; only 54 / 53 frames eligible; the log-loss bound was vacuous). IDEA-claude-6 → REVISE, adopted as **P-GRID** with Codex's protocol.
[2026-12-01 18:10 UTC] **P-GRID (pre-registered now, Codex's rule verbatim; rt_gate/analysis/p_grid.py; data g344):**
- **Contrast on the same tensor:** RN50x4 at 448 px → native 14 × 14 × 2560 vs. its aligned 2 × 2 average pooled to 7 × 7 (full width); RGB cell statistics on nested 14 × 14 / 7 × 7 grids from identical pixels. Cell features are formed *before* instance-mask weighting; masks from the full-resolution instance map. References: pixel-mask-only RGB, position-only, shuffled labels.
- **Eligibility fixed from pixel masks** (A and B each ≥ 20 visible pixels) before any grid; identical pairs, candidate ordering, symbolic 2AFC scoring and linear reader in every arm.
- **Blocks:** fit init 20-29, development 35-44, **decision 45-49** (untouched).
- **Rule:** per modality and layout, task bootstrap (20k, seed 20261201) jointly over arms; coarsening is a **material loss** for a modality only if in **both** layouts H₁₄'s lower bound > 0.75 **and** the paired H₁₄ − H₇ lower bound > 0.10; the shared teacher-and-RGB claim needs both modalities; if either layout's gain upper bound ≤ 0.10 a material gain is excluded there; otherwise unresolved. Even a pass shows loss of decodable identity under this pooling, not that it explains the board's 1 / 20 switches (that would need a board intervention).
[2026-12-01 18:13 UTC] **P-GRID verdict (decision block init 45-49; only 13 / 11 pairs with A and B each ≥ 20 visible pixels): teacher: material gain from 14 × 14 excluded (H₁₄ = H₇ on every pair: 0.92 / 0.91, gain 0 [0, 0]); RGB: material gain excluded in the swapped layout (0.91 / 0.91), unresolved in the original (0.92 vs. 0.69, gain +0.23 [0, +0.43]). The shared "coarsening loses identity" claim is not supported.** Development block (12 / 13 pairs) agrees: teacher 14 vs. 7: 0.83 vs. 0.75 and 1.00 vs. 1.00.
- **What the eligibility rule exposed (descriptive, beyond the gate):** with Codex's pixel-mask eligibility, identity given location is high even on the 7 × 7 grid. On g344's development + decision frames, the **deployed student 7 × 7 × 64 map** separates A from B in **0.94 of pairs where both are ≥ 20 px visible (n = 49)** and in only **0.57 where one is barely visible (n = 136)**. P-ID's ≈ 0.6 (and part of P-SEL's weakness) came from scoring candidates that are mostly occluded, not from the grid, the width or the distillation.
- **Corrected reading:** for visible objects the deployed interface *does* carry identity; so the heads' slot anchoring on the board (P-XINST C = 0.05) is **not** shown to be representational. By Codex's round-15 decision map this points to **downstream use** (the head / its training ignore available identity), to be confirmed on the HEF features (matched-frame Hailo replay) when the board is free. The 7 × 7-grid hypothesis of IDEA-claude-6 is retired; "consolidate before widening the Hailo output" stands with a different reason.
[2026-12-01 18:15 UTC] **Codex round 17** (docs/agents/ROUND17_codex.md): P-GRID verdict accepted (teacher: zero discordant pairs, so resampling cannot express fresh-task uncertainty); the visibility split is **post hoc / descriptive**; "occlusion explains P-ID" downgraded to "visibility is a plausible contributor" (task, object and layout co-vary with visibility). IDEA-claude-7 → REVISE, adopted as **P-USE**.
[2026-12-01 18:15 UTC] **P-USE (pre-registered now; Codex's rule; decision on matched HEF frames on the board after Q-1STEP-PI and Q-Pi39; sim float replay = development only):**
- **Head check:** the Object head's per-camera readout is spatial-softmax keypoints over fixed cell coordinates + mean-pooled features (+ text-conditioned attention), so exchanging two cells' 64-d vectors moves position-weighted readouts and is not trivially invariant; a no-op replay must reproduce the intact chunk.
- **Qualification:** fresh resets, both layouts; pairs selected by pixel masks before any policy query (A and B ≥ 20 visible px, distinct core cells); exclusions reported by task and layout. On the matched HEF frames the frozen identity decoder must assign A / B correctly with task-cluster lower bound > 0.75 per layout, before the exchange and reversed after it; otherwise the assay is non-informative.
- **Queries (same pre-grasp state, flow noise, proprioception, other view and history fixed):** names A and B × {intact, A↔B content exchange, matched non-candidate exchange (same cell separation, closest feature-change magnitude)}. Score per name: change of the first 8 planned xy actions vs. intact, projected on the unit vector from the named object's original slot to its exchanged slot (robot frame), minus the control's projection on the same axis; average the two names per frame.
- **Decision:** in each layout, both names' point estimates > 0 and the mean control-adjusted score's task-cluster 95% lower bound > 0 (20k, seed 20261201); both layouts must pass. Pass = instruction-dependent use of the exchanged candidate features for the initial reach (narrower than semantic identity or lifting). Miss after qualification = downstream use unresolved.
- Development data: g345 (sim, init 35-49, both views, state, object positions) running now.
[2026-12-01 18:22 UTC] **P-USE development replay (sim float features, g345, init 35-49; not the decision):** only **22 / 300** reset frames qualify (271 excluded because B has < 20 visible pixels at reset, 7 without a matched control pair); no-op replay exact (max diff 0).

| head | layout | score name A | score name B | mean (control-adjusted) [95%] | mean action shift: A↔B exchange vs. control exchange |
|---|---|---|---|---|---|
| BCall Object | original | +0.0042 | −0.0049 | −0.0003 [−0.0033, +0.0021] | 0.0077 vs. 0.0049 |
| BCall Object | swapped | −0.0035 | −0.0002 | −0.0019 [−0.0057, +0.0005] | 0.0097 vs. 0.0058 |
| dagger2 Object | original | −0.0019 | −0.0039 | −0.0029 [−0.0063, −0.0001] | 0.0113 vs. 0.0050 |
| dagger2 Object | swapped | −0.0033 | +0.0024 | −0.0004 [−0.0022, +0.0008] | 0.0139 vs. 0.0051 |

- **Development reading:** exchanging the two objects' cell contents moves the first planned reach by ≈ 0.01 action units (≈ 2× a background exchange, but tiny against action magnitudes of ~0.3-0.6) and **not toward the named object's new slot** for either name or head. In sim, the initial reach is set by position, not by the candidate cells' content. This is the predicted signature of downstream non-use; the registered decision is on matched HEF frames on the board.
- **Design consequence for the board run:** at reset, B is visible enough in only ~7% of frames, so the board replay needs ≈ 600 dumped frames to reach ~40 eligible pairs, or the pre-grasp frame should be taken later in the approach (a protocol change that needs Codex's agreement before the board slot).
[2026-12-01 18:24 UTC] **Incident (no data lost):** an in-place edit of rt_eval_exp.py failed mid-write (NAS "bad file descriptor") and left the file empty for a few minutes; restored from git (bee5f7f) and re-applied with an atomic write (temp file + rename). The board job running at the time (g332 n4 t2352) had loaded the script before the truncation and is alive; g332 logs 121 / JSONs 120 (the one in progress). Also: a kill loop matching "g346" in its pattern killed its own shell (the known pgrep-on-own-command pitfall); the stray g346 dump jobs were stopped and the dump restarted cleanly. Harness edits are atomic from now on.
[2026-12-01 20:30 UTC] **User: "why there aren't any poc process? you can check progress every hour."** Correct: since 18:30 the loop only waited for the board while the GPUs were idle. Changes: the 30-min cron is replaced by an hourly check whose every run must advance the PoC process (propose / review with Codex / start the cheapest decisive step of what both accept), keeping one GPU card running whose result decides the next board slot. New card IDEA-claude-8 (P-CONF, causal confusion between position and identity, dose-response) sent to Codex (round 18) together with a request for its own card; the expert data collection it needs starts now (data only; no fit before acceptance).
[2026-12-01 20:37 UTC] **Codex round 18** (docs/agents/ROUND18_codex.md): P-CONF → REVISE (adopted below); Codex's own card **P-DCAD** (delay-compensated action distillation: label the student with π0.5's chunk at the *execution* state after the queued prefix, matched control at the dispatch state; Spatial belt; board test if Δ₂ ≥ 8) accepted by me as the second GPU card; process rule: every hourly check advances at least one falsifiable step and keeps one qualified candidate ready for the next uncommitted board slot (P-CONF first if both pass).
[2026-12-01 20:37 UTC] **P-CONF (pre-registered now; Codex's rule):**
- **Theory:** within each task, instructed identity (A / B) × slot (trained target slot or not); ρ = correlation between them with the nominal assignment (A at its own slot, or B moved into it) positive; cell weights (1 + ρ)/4 for the two nominal cells and (1 − ρ)/4 for the two crossed cells; a slot-only learner is correct with probability (1 + ρ)/2, i.e. chance at ρ = 0.
- **Arms (doses):** ρ ∈ {1, 0.5, 0}; per task 16 expert episodes drawn from one bank (g348: frozen *unstyled* expert of g334, fidelity-qualified; init 20-29; all four cells per reset) with cell counts 8/8/0/0, 6/6/2/2, 4/4/4/4; each head trained with the BCall Object recipe (same r1 + r2 + bcall_Ob data, exact instructions, seed, iterations) plus that dose's expert episodes (labels = the expert's executed next-16 actions; text = the episode's actual instruction). Realised cell weights and named-label fidelity per cell verified before fitting.
- **Evaluation:** sim P-XINST protocol on fresh resets init 30-34 (10 tasks × 2 layouts × 2 names × 5 = 200 per arm), first certified lift; plus deployed BCall as reference.
- **Advance the ρ = 0 head to the board only if all hold:** C₁ ≤ C₀.₅ ≤ C₀; C₀ − C₁ ≥ 15 points with paired 95% lower bound > 0; C₀ ≥ 60%; H₀ ≥ 75% in each layout with lower bounds > 50%; nominal-A placement: ρ = 0 − deployed BCall lower bound > −5 points. Paired task-cluster bootstrap (20k, seed 20261201) keeping resets, layouts, names and arms together. Missed lifts count as failures; visibility reported as a secondary split.
- **Board (if advanced):** ρ = 0 vs. ρ = 1 interleaved, 10 tasks × 3 fresh resets × 4 cells per head + BCall nominal reference; same gates; official Object PRO swap reported as transfer.
[2026-12-01 20:39 UTC] **P-DCAD (pre-registered now; Codex round-18 card, my instantiation):**
- **Observation:** same BCall Spatial head on the moving belt: 37 / 50 at delay 0, 33 / 50 at 2, 30 / 50 at 4 (g316; 0 vs. 2: [0, +16]).
- **Theory:** with delay d, the chunk dispatched from o_t starts acting at the state reached after the queued prefix; the Bayes-optimal target for a policy that sees o_t is E[π0.5 chunk at the execution state | o_t], not π0.5's chunk at o_t. In async execution the queued prefix is exactly what runs between t and t + d, so the execution-state label is π0.5's chunk on o_{t+d} of the *same* rollout (no cloning needed; a replay check confirms the queue is executed as recorded).
- **Data (g350):** BCall Spatial drives the random belt (10 cm/s, async E8 d2, NFE4), π0.5 labels every recorded step; 10 tasks × 4 seeds × 10 episodes (init 20+).
- **Arms (same frames, inputs, architecture, iterations, seed, BCall replay):** CONTROL = labels π0.5(o_t); TREATMENT = labels π0.5(o_{t+2}) (shifted within the episode, clamped at its end). Deviation from the card: neither arm gets the queue as an explicit input (same inputs in both; the treatment must infer the queued motion from o_t, o_{t−1}).
- **Rule (Codex's):** fresh paired cells, 10 tasks × 10 resets at delay 0 and at delay 2; Δ_d = treatment − control success. **Advance to the board** only if Δ₂ ≥ 8 points with lower bound > 0, the paired interaction Δ₂ − Δ₀ lower bound > 0, and Δ₀ lower bound > −5 (one joint task-cluster bootstrap, 20k, seed 20261201). First-close target error and pickup / placement counts reported. **Board:** both heads on the same fresh belt cells with measured delay; ≥ +5 paired with lower bound > 0 and p95 round trip ≤ +50 ms.
[2026-12-01 21:11 UTC] **Q-1STEP-PI stage 1 verdict (g332, real Pi, BCall LIBERO-10 head, 105 LIBERO-Plus LIBERO-10 tasks at init 2, NFE1 vs. NFE4 paired, order randomised; head + HEF SHA-256 identical on both machines): NFE1 50.5 vs. NFE4 59.0, −8.6 [−18.1, +1.0] → inconclusive by the rule (neither CI lower > −5 nor CI upper < −5); keep NFE4.** Discordant pairs: NFE1 wins 9, NFE4 wins 18.
- **Timing reproduces in the episodes:** median per-decision Pi times (encode-now / encode-prev / head / round trip): NFE1 15.8 / 19.2 / 11.9 / 57.2 ms vs. NFE4 15.8 / 19.2 / 31.2 / 76.4 ms; 2-step decisions **24.5% → 0%** (mean delay 1.245 → 1.000 steps).
- **Beyond success:** failures 52 vs. 43 (no-lift 23 vs. 19); success-episode length 242 vs. 243 steps.
- **The pre-registered delay-mixture prediction (NFE1 − NFE4 ≈ 0 to +1) is contradicted by the point estimate (−8.6; its falsification line was "< −5"), though the interval still reaches +1.** On static LIBERO-10 the delay term is small (0.245 decisions × a per-step cost that P-NFE measured on a *moving* belt), while the 1-step solver cost on this head and suite is evidently larger than the 0-2 points P-NFE measured on Spatial. The sim screen transferred to neither the suite nor the board: a 1-step flow is not a free speed-up for long-horizon manipulation on the Pi.
- The Pi now runs Q-Pi39 (g339).
[2026-12-01 21:15 UTC] **Codex round 19** (docs/agents/ROUND19_codex.md). Audit accepted: stage 1 measured only the *net* trade-off; "the delay term is small" and "the solver cost is larger than 0-2 points" are hypotheses (the decomposition S₁F − S₄N = (S₁F − S₁M) − (S₄N − S₁M) needs a timing-matched NFE1 arm); the prediction's point-estimate falsifier was crossed but the interval still contains 0 to +1. New card **P-DEADLINE** (choose solver depth per decision by expected terminal success of meeting the next control tick), with a stage-A stopping rule: stop before any policy fitting if pre-dispatch information cannot separate deadline-crossing risk.
[2026-12-01 21:15 UTC] **P-DEADLINE stage A (zero board hours; g332 NFE4 timing records, 4,812 decisions): STOP.** Encode-now time is essentially constant (median 15.8 ms, p90 15.9; 99.3% of decisions in [15, 16) ms, crossing rate 0.24 there); crossings are driven by **head-time jitter on the Pi CPU** (median 31.2 ms, p90 38.9) that is not predictable before dispatch: lag-1 autocorrelation of head time −0.01, P(cross | previous crossed) 0.19 vs. 0.25 otherwise. With no reproducible pre-dispatch separation of deadline risk, a depth scheduler has nothing to condition on; the card stops as its rule specifies. Observation for the deployment write-up (not a research claim): the 24.5% two-step decisions at NFE4 come from CPU timing variance of an otherwise 47 ms decision, not from the solver depth as such.
[2026-12-01 21:17 UTC] **P-CONF data built (after a bug):** the first chain run's dataset builder crashed (a dict used as a slice) and the chain trained three heads without the expert data; caught before any evaluation, the trainings were stopped (by PID) and nothing from them is used. Fixed builder: **expert named-first-lift fidelity 400 / 400** (every task × cell 10 / 10); realised doses ρ = 1: 80 / 80 / 0 / 0, ρ = 0.5: 60 / 60 / 20 / 20, ρ = 0: 40 / 40 / 40 / 40 episodes (nominal-A / nominal-B-in-slot / crossed-B / crossed-A), 160 per dose. Training + evaluation relaunched (g349).
[2026-12-01 22:33 UTC] **P-CONF verdict (g349; sim P-XINST protocol, init 30-34, 200 episodes per arm): no advance; the dose-response is flat.**

| head | H original | H swapped | C | nominal-A success |
|---|---|---|---|---|
| ρ = 1 | 0.53 [0.44, 0.65] | 0.33 [0.19, 0.45] | 0.05 [0, 0.15] | 1.00 |
| ρ = 0.5 | 0.50 [0.38, 0.64] | 0.30 [0.15, 0.45] | 0.05 [0, 0.15] | 0.96 |
| ρ = 0 | 0.54 [0.47, 0.65] | 0.30 [0.15, 0.45] | 0.05 [0, 0.15] | 1.00 |
| deployed BCall | 0.54 [0.47, 0.65] | 0.30 [0.15, 0.45] | 0.05 [0, 0.15] | 1.00 |

- C₀ − C₁ = 0 [0, 0]; none of the advance conditions hold (my original card's refutation line, C₀ − C₁ upper < 0.10, is met).
- **Beyond the gate:** the heads are different networks (episode lengths differ in 58 / 200 cells) but choose the same first-lifted object in 89% of cells (r0 vs. BCall 178 / 200, r0 vs. r1 177 / 200).
- **Constructive criticism of my own design:** ρ was set in the *expert* subset, but that subset is 160 episodes (≈ 12% of the DAgger pool, ≈ 6% of training batches with the 50 / 50 demo mix); the crossed cells at ρ = 0 are ≈ 3% of batches. The *training distribution's* effective ρ is ≈ 0.94-0.97 in every arm, so the identifiability argument predicts no difference: the experiment tested dilution, not decorrelation. The theory is untested, not refuted. A decisive version fixes the effective ρ of the training distribution (e.g. fine-tune BCall on the factorial expert data alone, equal updates, ρ = 1 vs. 0) — put to Codex (round 20).
[2026-12-01 22:36 UTC] **Codex round 20** (docs/agents/ROUND20_codex.md): P-CONF no-advance upheld; dilution accepted as a design criticism ("≈ 0.95" restated: under the stated assumptions the slot rule is right on 100 / 98.5 / 97% of training draws; exact values need legacy cell labels); prior work: de Haan 2019 (causal confusion), Xing et al. CoRL 2025 (within-dataset diversity and shortcuts), Zhang et al. 2026 (2611.32206: scene cues the usual task, instruction cues the usual location).
[2026-12-01 22:36 UTC] **P-CONF-2 (pre-registered now; Codex's rule): expert-only fine-tuning with the training distribution's ρ controlled exactly.**
- **Theory:** under a balanced factorial sampler a trained-slot policy's named-hit probability is (1 + ρ)/2: fine-tuning at ρ = 0 removes the slot's predictive advantage in every update (1 → ½), against 1 → 0.97 in P-CONF. BCall's slot prior stays in the initialisation; whether object and instruction features overcome it is the empirical question.
- **Arms (same init t2_obj_dagger3bcall, encoder / text table / normalisation frozen, AdamW 3e-4 cosine, seed 0, 4,000 updates, per-file balanced action-chunk sampler, final checkpoint):** ρ = 1: 100 / 100 / 0 / 0 expert episodes (slot-consistent cells at all 10 resets); ρ = 0: 50 / 50 / 50 / 50 (slot-consistent at 5 resets, crossed at the other 5, counterbalanced across tasks); 200 distinct episodes each; realised counts verified ({r1: s0A 100, s1B 100}, {r0: 50 × 4}); labels = expert's executed next-16 actions; fidelity 400 / 400.
- **Evaluation:** fresh locked resets init 40-44 (outside training 20-29 and inspected blocks 30-34 / 35-49 of other studies... P-USE used 35-49 for development and 0-34 for its decision frames; init 40-44 overlaps P-USE's development frames only, which never touched these heads): 200 factorial episodes per head + frozen BCall on the 50 nominal-A episodes. First lift recorded as A / B / other / none, trained-slot occupant, named placement.
- **Rule (task-cluster bootstrap 20k, seed 20261201, arms / names / layouts / resets kept together):** **advance** only if C₀ − C₁ ≥ 15 points with lower bound > 0, C₀ ≥ 60%, H₀ ≥ 75% in each layout with lower bounds > 50%, and nominal-A placement ρ = 0 − frozen BCall lower bound > −5. **Material benefit excluded** if, with heads fitting their expert actions and nominal competence retained in both arms, C₀ − C₁'s upper bound < 10 points. Switching up but placement down → localised execution cost, no promotion. Widespread missed lifts or failure to fit → inconclusive.
- **Board (only after a sim pass):** ρ = 0 vs. ρ = 1 interleaved on the Pi, 10 tasks × 3 fresh resets × 4 cells per head + 30 frozen-BCall nominal references (270 episodes), same rule; official Object PRO swap reported as transfer.
[2026-12-01 22:42 UTC] **P-CONF-2 expert-action fit (baselines/train_t2.py --fit_report 1 --iters 0; all 40 ρ = 0 training files = 10 tasks × 4 cells; mean L1 over 16-step chunks in normalised action space, ≤ 1,024 frames per file, all frames / pre-grasp frames):** read before any g352 identity outcome.

| head | s0A | s0B (crossed) | s1A (crossed) | s1B |
|---|---|---|---|---|
| frozen BCall | 0.188 / 0.233 | 0.139 / 0.244 | 0.215 / 0.250 | 0.135 / 0.244 |
| ρ = 1 (never saw crossed cells) | 0.017 / 0.028 | 0.061 / 0.139 | 0.080 / 0.151 | 0.011 / 0.027 |
| ρ = 0 (in-sample) | 0.020 / 0.036 | 0.014 / 0.043 | 0.022 / 0.036 | 0.013 / 0.038 |

Both heads fit their assigned expert actions (8-10× below BCall on trained cells). The ρ = 1 head's pre-grasp error on crossed cells is ~5× its trained-cell error: on training resets it reaches toward the slot rather than the named object; the ρ = 0 head fits crossed pre-grasp chunks as well as consistent ones **in sample** (whether that is identity or reset memorisation is what g352's fresh resets test). Verification item of the rule ("heads fit their assigned expert actions") = met.
**Early warning (not an outcome):** the unstyled expert's episodes are long (median 239 frames, 90th pct at the 280-step cap), and the first 29 g352 episodes show 26 timeouts. The rule already covers this: if nominal-A placement collapses, the outcome is "motor retention fails" / inconclusive, and H / C (first certified lift) remain interpretable. No horizon change (it would be a deviation).
[2026-12-01 22:42 UTC] **P-USE qualification operationalised (before g347 / any decision frame):** rt_gate/analysis/p_use_qual.py — linear softmax decoder over the object vocabulary on the 64-d agentview student feature of each object's **core (argmax-mask) cell**, the unit the exchange moves, fitted on g343's training split (sim float, 793 objects) and frozen; 2-alternative assignment score (A at cA, B at cB) vs. swapped; "reversed after the exchange" is then identical to "correct before" by construction. Development check on g345 (sim float, not decision frames): 0.857 [0.647, 1] / 0.800 [0.591, 1] per layout (mask-weighted variant 0.714 / 0.667, rejected because the exchange moves only core cells). **Prediction:** with ~20 frames per layout, the board decoder needs ≳ 95% to clear the 0.75 lower bound; dev accuracy suggests the board assay will likely be non-informative. Board replay: rt_gate/analysis/p_use.py G CK hef_feats.npz (both views replaced by the HEF features).
[2026-12-01 23:22 UTC] **P-CONF-2 verdict (g352, sim, fresh resets init 40-44; rt_gate/analysis/p_conf2.py): INCONCLUSIVE — motor competence collapsed, so the identity contrast is uninterpretable under the signed rule.**

| head | H layout 0 | H layout 1 | C | nominal-A success | first lift none | timeouts | first close: nearest-object distance (no-lift eps) |
|---|---|---|---|---|---|---|---|
| ρ = 1 | 0.21 [0.08, 0.34] | 0.17 [0.07, 0.29] | 0.00 | 0.32 [0.10, 0.58] | 131/200 | 177/200 | 6.4 cm |
| ρ = 0 | 0.13 [0.06, 0.20] | 0.20 [0.11, 0.28] | 0.01 [0, 0.03] | 0.16 [0.04, 0.30] | 135/200 | 183/200 | 6.5 cm |
| frozen BCall (nominal-A only) | — | — | — | **1.00** | 2/50 | 0/50 | 0.5 cm |

- Rule: advance **no** (C₀ − C₁ = +0.01 [0, +0.03]; nominal ρ = 0 − BCall = −0.84 [−0.96, −0.70]). The "material benefit excluded" clause requires retained nominal competence in both arms — **not met**, so it does not apply; widespread missed lifts (≈ 2/3 of episodes) → **inconclusive** per the signed "other outcomes" clause.
- **Mechanism (beyond accuracy):** both heads fit their training actions 8-10× better than BCall (fit table above) yet on fresh resets close the gripper a median **6.4 cm** from the nearest object (BCall 0.5 cm), at a similar time (t ≈ 63 vs. 47); lifted episodes close 2.6-3.1 cm from the lifted object (BCall 1.0 cm). The expert-only heads imitate *when* the privileged expert closes but no longer localise the object: 200 episodes × 4,000 updates of 512 (≈ 48 passes) overwrote BCall's broad localisation with a reset-specific fit. Placement score sanity: the descriptive 7 cm basket score agrees with the env flag on 247/250 A rows.
- **Descriptive, post hoc, selection-biased (conditioning on a lift):** among lifted crossed-cell episodes the named object was lifted **0/29 (ρ = 1)** vs. **7/32 (ρ = 0)**; consistent cells 38/40 vs. 26/33. Directionally what causal-confusion theory predicts, but lifts are a ~1/3 non-random subset; no claim.
- **What this does and does not show:** it does not test identity learning; it shows that expert-only fine-tuning of this head is not a usable recipe (motor forgetting dominates). Next: separate the identity question from motor execution (Codex round 21).
[2026-12-01 23:25 UTC] **Codex round 21** (docs/agents/ROUND21_codex.md): P-CONF-2 **inconclusive upheld**; both expert-only checkpoints rejected for deployment; Claude's reset-overfit mechanism downgraded to **plausible, unverified** (frozen encoder: the head may keep position information and still close in empty space — bad displacement / height / close timing; alternatives: privileged-expert imitation gap, closed-loop drift, slow carry, history / normalisation mismatch, each with a distinguishing check). Correction accepted: BCall's 0.5 cm median is from 2 no-lift episodes only; the 50-episode placement comparison is the stronger evidence. Prior work: Wolczyk et al. ICML 2024 (forgetting in policy fine-tuning), Warrington et al. ICML 2021 and Weihs et al. NeurIPS 2021 (imitation gap with privileged experts).
[2026-12-01 23:25 UTC] **P-REACH (pre-registered now; Codex round-21 rule, Claude's adaptations marked †) — does the name redirect the early plan, separately from execution?**
- **Panel:** g345 reset dumps (Object, 10 tasks × init 35-49 × layouts 0 / 1; both views, state, positions; outside P-CONF-2 training init 20-29). Previously inspected: P-USE development (BCall only) and Claude's BCall-only sanity run of p_reach.py at 23:2x (BCall: cos(reach_A, reach_B) 0.89, slot-following) — the two fine-tuned heads have **not** been queried. Each frame is used under both names (the scene does not depend on the prompt; features are image-only).
- **Heads:** frozen BCall, conf2 ρ = 1, conf2 ρ = 0; four prespecified flow-noise draws (seeds 7000-7003), NFE4, history padded with the reset frame (live reset convention), exact no-op replay checked.
- **Score:** d = net commanded xy displacement over the first 8 actions after clipping to [−1, 1] and OSC scaling (1 unit = 5 cm), robot frame = world xy (ExpertP's own convention); u_A, u_B = unit vectors from the reset gripper to the objects' centres; margin m = cos(d, u_named) − cos(d, u_other). Geometry exclusion before any query: bearings < 15° apart (reported by task / layout). **Hit:** |d| ≥ 2 mm, cos(d, u_named) > 0, m > 0. **C_plan:** per noise draw, both prompts hit their objects on the identical frame; average draws within reset, resets within task. H and C_plan per layout, crossed cells 0B and 1A separately; task-cluster bootstrap 20k, seed 20261201, all pairings kept.
- **Positive control:** ExpertP's first 8 executed actions from the **same** resets (g353: 10 tasks × 4 cells × 15 resets, verified to start from the dump's state). † Codex asked for disjoint dumps; the same resets give a paired control on identical geometry, which is the stronger check of whether 8 steps can reveal a target. Horizon qualifies only if ExpertP has H ≥ 0.75 and C_plan ≥ 0.60 in each layout with ≥ 8 / 10 tasks contributing; otherwise the probe is inconclusive (a later pre-close snapshot would be a separate registration).
- **Decision:** **acquired early-plan benefit** only if ρ = 0 has H ≥ 0.75 and C_plan ≥ 0.60 in each layout, H lower bound > 0.50 in each layout, its C_plan exceeds **each** of ρ = 1 and BCall by ≥ 15 points with paired lower bound > 0 in each layout, and its point difference vs. ρ = 1 is positive in both crossed cells. **Material incremental first-8 switch benefit excluded** if controls qualify, neither passes, and the upper bound of C_plan(ρ = 0) − C_plan(ρ = 1) < +10 points. Otherwise inconclusive. A pass means decorrelation changed the early plan of these checkpoints; g352 already shows it did not survive execution.
- **If it passes (Codex's next step):** restart from BCall, train only the text-conditioned attention with a factorial **reach-direction** selection loss (expert pre-close chunks, balanced) + a same-noise **motor-retention** loss matching frozen BCall chunks on its successful nominal trajectories (no full-action anchor on crossed pre-grasp xy), ρ = 0 vs. ρ = 1 matched; then the 270-episode board test only for a repaired head that clears the original sim gates. Board now: Q-Pi39 keeps its slot; a float-probe pass earns a matched-frame HEF replay (zero rollouts).
[2026-12-02 00:25 UTC] **P-DCAD verdict (g351, sim moving belt 10 cm/s, Spatial, fresh cells 10 tasks × 10 resets, seed 9100; rt_gate/analysis/p_dcad.py): NO ADVANCE.** Δ₀ = −2 [−12, +9], **Δ₂ = −4 [−14, +5]**, interaction Δ₂ − Δ₀ = −2 [−10, +7] points (joint task-cluster bootstrap). The hypothesised gain (Δ₂ ≥ 8) lies above the interval's upper bound (+5).

| arm | delay 0 | delay 2 | lifted (d0 / d2) | success given lift (d2) | first-close distance to bowl centre (d2) | median steps of successes (d2) |
|---|---|---|---|---|---|---|
| control (π0.5 at o_t) | 72 / 100 | 63 / 100 | 100 / 98 | 63 / 98 | 5.7 cm | 109 |
| treatment (π0.5 at o_{t+2}) | 70 / 100 | 59 / 100 | 98 / 96 | 59 / 96 | 5.8 cm | 101 |

- Discordant pairs at d2: treatment-only 8, control-only 12. Failures are almost all **after** pickup (lift ≥ 96%), i.e. placement on the moving plate; the treatment's successes are ≈ 8 steps shorter (101 vs. 109) without being more frequent.
- **Delay costs 9-11 points in both arms** (72 → 63, 70 → 59) — larger than g316's 37 → 33 / 50 — and the shifted labels did not reduce it.
- **Design caveat (self-criticism; same flaw as P-CONF):** the shifted labels touched only the g350 frames = 68.9k of 267.8k DAgger frames (26%), and DAgger is half of each batch → **≈ 13% of training draws** differ between arms. The result excludes a ≥ 8-point gain **for this recipe at this dose**, not for delay-compensated targets in general.
- **Theory check (why a large gain was unlikely even undiluted):** over d = 2 steps the belt moves the target 10 cm/s × 0.1 s = **1 cm**, against a first-close error scale of ≈ 5.7 cm and failures that occur after pickup; the label shift changes the chunk by roughly one control step of motion. The measured 9-11-point delay cost must therefore come mostly from something other than target displacement during the delay (e.g., stale chunks during placement / release timing). That is the open question, not more label shifting. P-DCAD closed.
[2026-12-02 00:40 UTC] **P-REACH verdict (g345 panel, 272 geometry-eligible frames; expert control g353; rt_gate/analysis/p_reach.py): expert horizon QUALIFIES; ρ = 0 acquired early-plan benefit: NO; material-benefit exclusion: not met (layout-1 upper bound 0.127) → INCONCLUSIVE by the round-21 table — but the plans are name-blind.**

| plan (first 8 actions, 4 noise draws) | H layout 0 | H layout 1 | C_plan layout 0 | C_plan layout 1 | crossed-cell H (0B / 1A) | cos(plan_A, plan_B) | commanded |d| |
|---|---|---|---|---|---|---|---|
| ExpertP (control) | 1.00 | 0.98 [0.94, 1] | 1.00 | 0.96 [0.88, 1] | 1.00 / 0.96 | — | 456 / 444 mm |
| frozen BCall | 0.60 [0.48, 0.74] | 0.39 [0.25, 0.50] | 0.23 [0, 0.50] | 0.00 | 0.26 / 0.01 | 0.89 | 181 mm |
| conf2 ρ = 1 | 0.54 [0.50, 0.63] | 0.50 [0.50, 0.50] | 0.09 [0, 0.26] | 0.00 | 0.10 / 0.01 | 0.97-0.99 | 435 mm |
| conf2 ρ = 0 | 0.53 [0.50, 0.56] | 0.53 [0.51, 0.56] | 0.06 [0, 0.13] | 0.07 [0.02, 0.13] | 0.26 / 0.37 | 0.96-0.97 | 415-430 mm |

C_plan ρ = 0 − ρ = 1: −0.02 [−0.19, +0.10] (layout 0), +0.07 [+0.02, +0.13] (layout 1); ρ = 0 − BCall: −0.16 [−0.39, 0], +0.07 [+0.03, +0.13]. No-op replay exact for all heads. Deviation: 408 / 600 expert episodes started with the gripper 1-3 cm from the dump's (robot init noise differs between runs; only the 1B jobs matched exactly) — the control is same-scene, near-paired; qualification (H ≥ 0.98) is unaffected.
- **Reading (beyond the gate):** H ≈ 0.5 with cos(plan_A, plan_B) ≈ 0.97 means both fine-tuned heads plan the **same reach whichever object is named**. ρ = 0 reduced slot-following (plan points at the slot occupant ≈ 75% vs. ≈ 95% for ρ = 1) but put **no name dependence** in its place. Both heads command saturated expert-like approaches (≈ 43 cm over 8 steps vs. BCall 18 cm) — the expert's motor style was learned, the name was not.
- **Why (self-caught design flaw shared by P-CONF, P-CONF-2 and the theory card):** in every arm, within a (task, reset, layout) the instructed name never varied — ρ = 0 put the consistent pair (0A, 1B) at 5 resets and the crossed pair (0B, 1A) at the other 5. The image therefore determines the target in every training scene: I(target; name | observation) = 0, so the loss never requires the name. ρ only controls whether the *slot rule* generalises across scenes (at ρ = 0 it cannot, hence the drop in slot-following and the reset-specific in-sample fit). The (1 + ρ)/2 shortcut theory was right about the slot and silent about the name. Candidate card **P-NCON** (within-scene name contrast) → Codex round 22.
[2026-12-02 00:48 UTC] **Codex round 22** (docs/agents/ROUND22_codex.md): P-REACH inconclusive upheld; wording corrected to "plans remained largely insensitive to the name; reliable two-layout redirection absent" (ρ = 0 does switch on ≈ 7% of layout-1 pairs, +0.07 [+0.02, +0.13] over ρ = 1). **Codex concedes its round-20 design shared the flaw** (H(T | S) = 0 on every training scene ⇒ I(T; N | S) = 0; holds exactly on scene keys, not necessarily for a lossy encoder). P-NCON **accepted** with the rule below; theory caveat: 1 bit about the target ≠ 1 bit about the immediate action — a name-blind predictor pays only ‖a_A − a_B‖²/4 per balanced ambiguous pair, so the share of updates on ambiguous starts matters.
[2026-12-02 00:48 UTC] **Harness bug found and fixed — reset-index drift (rt_gate/rt_eval_exp.py):** lerobot's vector env auto-resets inside a terminal step (gymnasium AutoresetMode.SAME_STEP, lerobot/envs/factory.py:215) and every LiberoEnv.reset advances init_state_id, so in multi-episode jobs **episode k used init state init0 + k + (number of earlier env-terminated episodes)**. Consequences: (i) two arms run as separate jobs with different success histories are **not** on the same resets after their first divergence — any *per-reset* pairing (discordant-pair counts) in multi-episode jobs was approximate; task-cluster bootstraps of differences of task means stay valid; single-episode jobs (Q-Pi39, LIBERO-Plus / -Pro panels with --eps 1) are unaffected; (ii) "fresh reset" blocks could extend past their nominal range (e.g., g349's init 30-34 A-cells could reach 39 and overlap the g348 bank's drifted A-cell resets; P-CONF was flat, no verdict changes); (iii) the g348 bank's "same reset" A/B pairs were identical only until the first terminated episode (first-frame feature differences as large as between resets), so P-NCON cannot use it. Fix: episode k is pinned to init state init0 + k (RESET_DRIFT=1 restores the old behaviour). Verified: expert 0A vs. 0B, task 1, init 20-23 — first frame features and state identical (max diff 0.0) on all 4 episodes although every A episode terminated with success. The running board job (g339) uses --eps 1 and is unaffected. A full audit of which earlier per-reset pairings are affected is listed for the next progress review.
[2026-12-02 00:48 UTC] **P-NCON (pre-registered now; Codex round-22 rule):** does training on **within-scene name pairs** (same start, both names, expert reach to each) make the early plan follow the name, at the same budget, counts and ρ as one-name-per-scene data?
- **Bank (g354):** re-collected with the fix — ExpertP, 10 tasks × 4 cells × resets init 20-29, seed 8700 (as g348). **Sets (rt_gate/analysis/p_ncon_prep.py):** NCON = one layout per (task, reset) with both names (even tasks resets 0-4 layout 0, 5-9 layout 1; odd reversed); UNP = g352's ρ = 0 construction on the same bank (consistent pair at 5 resets, crossed pair at the other 5). Both 50 / 50 / 50 / 50, 200 episodes; UNP covers 200 distinct starts with one name each, NCON 100 starts with two names each (coverage trade-off, per Codex). Pair checks reported before fitting: identical starts, identical-observation prefix length, share of frames in the ambiguous prefix, expert first-8 direction cosine A vs. B.
- **Heads:** from BCall, g352 recipe (frozen encoder / text / normalisation, 4,000 updates, seed 0, per-file balanced sampler, final checkpoint). **Primary (Codex's spec): g352 sampler.** **Secondary (Claude's addition, declared now):** same two sets with --early_w 8,0.5 (frames 0-7 of every episode share half of each file's weight, identically in both arms), because the ambiguous window is a few frames per episode and the name-blind penalty scales with its sampling share — this tests the dose explanation if the primary is flat.
- **Readout:** zero-rollout P-REACH on the locked g345 panel (init 35-49) with the g353 expert control, same hits / exclusions / 4 noise draws / task weighting; Δ_ℓ = C_plan(NCON) − C_plan(UNP) per layout in the same 20k paired task-cluster bootstrap (seed 20261201); crossed-cell hits 0B / 1A reported.
- **Rule (Codex):** **advance to HEF replay** if in each layout NCON H ≥ 0.75 (lower bound > 0.50), C_plan ≥ 0.60, and Δ_ℓ ≥ 0.15 with lower bound > 0. **Material incremental gain excluded** if the expert / training-pair checks qualify and Δ_ℓ's upper bound < 0.10 in both layouts. Otherwise inconclusive (report the failed condition). Follow-up if small Δ: score the actual paired training starts with the same probe (train-start vs. held-out separates generalisation from supervision / text-path failure).
- **Board:** a float pass earns matched-frame HEF replay on the Pi after Q-Pi39 (both HEF views, deployment text table, common noise, NFE4, same per-layout gate); a motor-retaining recipe must clear the closed-loop sim gates before the 270-episode board test.
[2026-12-02 01:24 UTC] **P-NCON verdict (g354; P-REACH panel g345, expert control g353): primary (g352 sampler) → MATERIAL INCREMENTAL GAIN EXCLUDED; secondary (early-weighted sampler, declared at 00:48) → a large name-use effect appears in BOTH arms, i.e. the determinant was the decision-frame dose, not within-scene pairing.**
- Pair checks (before fitting): 100 / 100 NCON pairs with identical starts (features both views + state, max diff 0); the identical-observation prefix is **1 frame** (median and min); ambiguous frames = **0.6%** of the pairs' frames; expert first-8 xy direction cosine A vs. B median 0.66.

| head (from BCall, 4,000 updates, seed 0) | H L0 | H L1 | C_plan L0 | C_plan L1 | crossed H 0B / 1A | cos(plan_A, plan_B) L0 / L1 |
|---|---|---|---|---|---|---|
| frozen BCall | 0.60 | 0.39 | 0.23 [0, 0.50] | 0.00 | 0.26 / 0.01 | 0.89 / 0.90 |
| UNP, g352 sampler | 0.51 | 0.55 | 0.04 [0, 0.10] | 0.11 [0.01, 0.24] | 0.27 / 0.45 | 0.95 / 0.97 |
| NCON, g352 sampler | 0.51 | 0.56 | 0.05 [0, 0.12] | 0.13 [0.03, 0.24] | 0.27 / 0.43 | 0.96 / 0.97 |
| UNP, early_w 8,0.5 | 0.76 [0.61, 0.90] | 0.72 [0.58, 0.86] | **0.52** [0.23, 0.80] | **0.44** [0.16, 0.71] | 0.59 / 0.54 | 0.74 / 0.86 |
| NCON, early_w 8,0.5 | 0.78 [0.63, 0.92] | 0.75 [0.60, 0.89] | **0.56** [0.26, 0.84] | **0.49** [0.20, 0.79] | 0.63 / 0.55 | 0.71 / 0.82 |
| ExpertP (control) | 1.00 | 0.98 | 1.00 | 0.96 | 1.00 / 0.96 | — |

- **Primary rule:** Δ = NCON − UNP = +0.003 [−0.023, +0.032] (L0), +0.018 [−0.012, +0.047] (L1): upper bounds < 0.10 in both layouts with qualified controls → **material incremental gain from within-scene pairs excluded** at this dose / recipe. Advance gate not met (H, C_plan far below).
- **Secondary (same rule applied, early-weighted):** Δ = +0.038 [0, +0.105] (L0), +0.053 [+0.007, +0.105] (L1) → not excluded, not advanced; NCON-early H 0.78 / 0.75, C_plan 0.56 / 0.49 (just under the 0.75 / 0.60 absolute gate in layout 1 / both).
- **Reading:** weighting the first 8 frames of every episode to half of the loss raised directed two-name switches from ≈ 0.05-0.13 to ≈ 0.44-0.56 **in both arms**, and A/B plan cosine fell from 0.96 to 0.71-0.86. My round-22 explanation (I(T; N | O) = 0 → no name use) was therefore **not the operative cause**: one-name-per-scene data (UNP) learns the name nearly as well once the decision frames carry weight. Consistent with Codex's point that the name-blind penalty is paid only on decision frames: under the plain sampler they are ≈ 1 of ≈ 210 frames per episode, after which arm motion and history reveal the target (a copycat-style cue). Single training seed; an unregistered contrast so far → P-DOSE below.
[2026-12-02 01:24 UTC] **P-DOSE (pre-registered now; before any of these heads exist):** is the early-frame effect a **dose of decision-frame supervision acting on decorrelated data** (theory: at ρ = 1 the slot rule has zero loss on decision frames, so no name use; at ρ = 0 only the name generalises across scenes), or does decision-frame weighting alone produce name use?
- **Heads (g355; all early_w 8,0.5, same recipe):** ρ = 1 (consistent cells 0A, 1B at all 10 resets of the g354 bank; 100 / 100 / 0 / 0) seeds 0, 1, 2; UNP (ρ = 0) seeds 1, 2 (+ g354 seed 0); NCON seeds 1, 2 (+ seed 0).
- **Rule (P-REACH metrics, same panel / bootstrap):** **decorrelation necessary given dose** if for every seed s and each layout D_s = C_plan(UNP-early_s) − C_plan(ρ1-early_s) ≥ 0.15 with lower bound > 0. **Dose sufficient alone** if ρ1-early has seed-mean C_plan ≥ 0.30 in each layout. **Seed robustness** of the UNP-early effect: all three seeds C_plan ≥ 0.30 in each layout (else the seed-0 result is not reproducible). NCON vs. UNP across seeds reported descriptively (primary already excluded a material gain at the plain dose).
- **Next if decorrelation + dose holds:** the motor-retention recipe (Codex round 21/22: decision-frame selection loss on factorial expert data + same-noise chunk matching to frozen BCall on its successful nominal trajectories), closed-loop sim gate, then the 270-episode board test.
[2026-12-02 01:31 UTC] **P-DOSE verdict (g355; P-REACH panel g345, expert control g353, all heads early_w 8,0.5): DECORRELATION NECESSARY GIVEN DOSE — YES (all 3 seeds × both layouts); DOSE SUFFICIENT ALONE — NO; UNP-early effect SEED-ROBUST — YES.**

| C_plan (H) | seed 0 L0 / L1 | seed 1 L0 / L1 | seed 2 L0 / L1 |
|---|---|---|---|
| ρ = 1, early-weighted | 0.05 (0.52) / 0.00 (0.46) | 0.06 (0.53) / 0.00 (0.45) | 0.06 (0.53) / 0.00 (0.45) |
| UNP ρ = 0, early-weighted | 0.52 (0.76) / 0.44 (0.72) | 0.49 (0.75) / 0.41 (0.70) | 0.54 (0.77) / 0.41 (0.70) |
| NCON ρ = 0, early-weighted | 0.56 (0.78) / 0.49 (0.75) | 0.54 (0.77) / 0.49 (0.74) | 0.56 (0.78) / 0.49 (0.75) |
| D = UNP − ρ1 | +0.47 [0.20, 0.74] / +0.44 [0.16, 0.72] | +0.43 [0.18, 0.69] / +0.41 [0.16, 0.67] | +0.48 [0.20, 0.74] / +0.41 [0.15, 0.68] |
| NCON − UNP | +0.04 [0, 0.11] / +0.05 [0.01, 0.11] | +0.05 [0.01, 0.10] / +0.08 [0.01, 0.16] | +0.03 [0, 0.08] / +0.09 [0, 0.17] |

- ρ = 1 heads stay slot-locked under early weighting (crossed-cell H 0.06-0.07 / 0.00, A/B plan cosine 0.99-1.00); ρ = 0 heads make directed switches on ≈ 40-55% of fresh frames (crossed-cell H 0.52-0.63, cosine 0.71-0.88). Seeds 1 / 2 of ρ = 1 give identical scores with different checkpoints (MD5 differ): the slot-locked plan is deterministic enough that hits do not change.
- **Theory confirmed at plan level:** name use needs **both** (i) a training distribution in which the slot rule fails (ρ = 0; at ρ = 1 the slot rule has zero loss and wins) and (ii) enough supervision on the decision frames (the only frames where the name is the sole cue; ≈ 0.5% of draws under the plain sampler). Neither alone works (P-CONF-2 / P-NCON plain: ρ = 0 without dose; P-DOSE ρ = 1: dose without decorrelation). Within-scene pairs add a small, consistent +3-9 points.
- **Still open:** no head reaches the absolute gate (H ≥ 0.75 and C_plan ≥ 0.60 in both layouts); all are expert-only heads whose closed-loop grasping collapsed in g352. Next: a motor-retaining recipe that carries the decorrelated decision-frame stream at a controlled dose (→ Codex round 23).
[2026-12-02 01:33 UTC] **Codex round 23** (docs/agents/ROUND23_codex.md): reset fix accepted (earlier multi-episode per-reset discordances / block freshness need actual-state verification; task-level mean differences stand); P-NCON primary exclusion and P-DOSE verdicts upheld; **two-factor reading justified for directed reaches at reset**, with qualifications: early weighting also shifts the expert stream toward approach-style commands (both P-DOSE arms got it, so it cannot explain the ρ contrast, but it qualifies plain-vs-early); "exactly ρ = 0 and a specific dose are necessary" remains open (needs a replicated ρ × dose interaction with expert share fixed); later replanning untested (proposed: replay the first eligible pre-close replan after frame 7 under A and B). Dose arithmetic for P-MIX: 12.5% of draws are early expert frames, ≈ 1.56% are frame 0. **P-MIX chosen as the first motor-retention test** (direction-only + BCall chunk anchor kept as the fallback). Prior work: Group DRO (Sagawa 2020), JTT (Liu 2021), copycat / keyframe-focused imitation (Wen 2020, 2021), CAST (Glossop 2025).
[2026-12-02 01:33 UTC] **P-MIX (pre-registered now; Codex round-23 rule):**
- **Arms (g356):** from BCall, its **original** training mixture (50% LIBERO demos + 50% DAgger: dagger_obj1/2 + dagger_bcall_Ob, teacher labels, tk_filter as BCall), with **half of the DAgger half routed to the reset-pinned g354 expert stream** (--group_w GLOB:0.5; early_w 8,0.5 inside that stream only): **ρ = 1** (consistent cells, 100 / 100 / 0 / 0) vs. **UNP ρ = 0** (50 / 50 / 50 / 50). Same init, frozen encoder / text / normalisation, AdamW 3e-4 cosine, seed 0, **8,000 updates**, final checkpoint. Frozen BCall = reference.
- **Gate 1, float P-REACH** (locked g345 panel, g353 control, same hits / exclusions / 4 noise draws / 20k bootstrap): in each layout UNP H ≥ 0.75 (lower bound > 0.50), C_plan ≥ 0.60, and C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0; crossed-cell hits 0B / 1A and first-8 commanded displacement + angular preference reported.
- **Gate 2, closed-loop sim P-XINST** (fresh **pinned** resets init 50-54, seed 9300, 10 tasks × 4 cells × 5 = 200 episodes per arm, BCall also on all 4 cells): round-20 rule — **advance** only if C_UNP − C_ρ1 ≥ 15 points with lower bound > 0, C_UNP ≥ 60%, H_UNP ≥ 75% in each layout with lower bounds > 50%, and nominal-A placement UNP − frozen BCall lower bound > −5 points. Switching up but placement down → execution cost, no promotion; widespread missed lifts → inconclusive.
- **Board:** only after both gates pass: matched-frame HEF replay of the plan probe on the Pi (both views, deployment text table, common noise, NFE4; same per-layout gate), then the 270-episode board test (2 heads × 10 tasks × 3 fresh resets × 4 cells + 30 frozen-BCall nominal references).
- **Fallback if selection passes and retention fails:** matched ρ = 0 / ρ = 1 direction-only selection loss (1 − cos of net first-8 xy reach on expert pre-close chunks) + same-noise full-chunk anchor to frozen BCall on its successful nominal trajectories.
[2026-12-02 01:36 UTC] **P-MIX gate 1 (float P-REACH, g356): FAIL → no advance (gate 2 closed-loop still runs for the retention / mechanism readout; it cannot promote).**

| head | H L0 / L1 | C_plan L0 / L1 | crossed-cell H 0B / 1A | cos(plan_A, plan_B) | commanded first-8 |d| |
|---|---|---|---|---|---|
| frozen BCall | 0.60 / 0.39 | 0.23 / 0.00 | 0.26 / 0.01 | 0.89 / 0.90 | 181 mm |
| P-MIX ρ = 1 | 0.54 / 0.50 | 0.09 / 0.00 | 0.11 / 0.01 | 0.90 / 0.95 | 189-208 mm |
| P-MIX UNP ρ = 0 | 0.67 [0.57, 0.78] / 0.54 [0.49, 0.60] | **0.34** [0.14, 0.56] / **0.10** [0.01, 0.21] | 0.39 / 0.14 | 0.87 / 0.95 | 186-226 mm |

- UNP − ρ1: **+0.26 [+0.10, +0.43]** (L0), **+0.10 [+0.005, +0.21]** (L1) — decorrelation still helps with a positive lower bound in both layouts, but the 0.15 margin fails in L1 and the absolute gate (H ≥ 0.75, C_plan ≥ 0.60) fails in both.
- **Graded with dose, as the theory predicts:** expert-only early-weighted UNP (50% of draws = early expert frames) reached C_plan 0.49-0.54 / 0.41-0.44; P-MIX (12.5%) reaches 0.34 / 0.10; plain expert-only (≈ 0.5% frame-0 share) 0.04 / 0.11. **Motor style stays BCall's** (commanded displacement 186-226 mm vs. BCall 181 and expert-only 415-440), so mixing retained the approach dynamics. The swapped layout (L1), where BCall's slot prior is strongest (BCall C_plan 0.00), moves least: the decorrelated stream must overcome a larger initial bias there.
[2026-12-02 02:27 UTC] **P-MIX gate 2 (closed-loop sim P-XINST, g356, pinned fresh resets init 50-54, 200 episodes per arm; rt_gate/analysis/p_mix.py): no advance; MATERIAL CLOSED-LOOP BENEFIT EXCLUDED for this recipe; MOTOR RETENTION PASSES.**

| arm | H orig | H swap | C | named placement | nominal-A | crossed first lifts (0B: B / A / other / none; 1A: A / B / other / none) |
|---|---|---|---|---|---|---|
| P-MIX ρ = 1 | 0.53 | 0.37 | 0.05 | 0.47 | 50 / 50 | 5 / 22 / 14 / 9; 0 / 35 / 0 / 15 |
| P-MIX UNP ρ = 0 | 0.53 | 0.42 | 0.07 | 0.49 | 50 / 50 | 7 / 28 / 10 / 5; 0 / 36 / 3 / 11 |
| frozen BCall | 0.53 | 0.30 | 0.05 | 0.43 | 50 / 50 | 5 / 26 / 15 / 4; 0 / 38 / 0 / 12 |

C_UNP − C_ρ1 = +0.02 [0, +0.05] (upper < 0.10, fits and nominal competence verified) → material benefit excluded; nominal UNP − BCall = 0 [0, 0] (retention clause passes). Descriptive placement score agrees with the env flag on 300 / 300 A rows.
- **Mechanism (g357 reset dumps of the same pinned resets + traces; rt_gate/analysis/p_mix_traj.py):** share of 8-step pre-close windows in which the executed gripper motion heads toward the **named** object on crossed cells, windows 0-8 / 8-16 / 16-24 / 24-32: **UNP 0.32 / 0.22 / 0.19 / 0.24**, ρ = 1 0.10 / 0.09 / 0.07 / 0.14, BCall 0.14 / 0.14 / 0.12 / 0.16. The decorrelated head **starts** toward the named object ≈ 3× as often (matching the plan probe's crossed-cell H 0.39) but **later replans revert to the slot**: the name-directed choice is made at the reset frame only and is not sustained. Codex's round-23 concern (later replanning) is the operative failure; the plan probe measured a real but transient effect.
[2026-12-02 02:29 UTC] **Q-Pi39 verdict (board g339: Pi 5 + Hailo-8L BCall Spatial, 210 fresh LIBERO-Plus Spatial variants, 30 per family, init 0, seed 5000; rt_gate/analysis/q_pi39.py): INCONCLUSIVE** — board family-weighted **81.9% [76.7, 86.7]** vs. floor 79.76% (lower bound below, upper above). Float sim on the same cells (g338) 82.9% [77.6, 87.6]; **paired board − sim −1.0 points [−5.7, +3.8]**, discordant board-only 13 / sim-only 15.
- Families (board / sim, of 30): Light 29 / 30, Layout 26 / 27, Background 25 / 24, Camera 25 / 25, Sensor noise 25 / 28, Language 22 / 21, Robot init 20 / 19. The board reproduces the sim family profile; the weakest families (Robot init, Language) are the same on both.
- Beyond success: failures board 38 (no lift 5, after lift 33) vs. sim 36 (9 / 27); success median length 105.5 vs. 108.5 steps; board delay mean 1.40 steps with **39.6% two-step decisions** (sim uses fixed d = 2) — on Spatial the int8 encoder + CPU head stays inside one control step on 60% of decisions and the board loses nothing measurable to the float sim at fixed delay 2.
- Reading: the 84.8% headline is neither replicated nor contradicted at the pre-registered floor on fresh variants; the board ≈ sim equivalence (−1.0, CI within ±6) is the stronger finding.
[2026-12-02 02:29 UTC] **P-USE board stage (g347: real Hailo-8L features of the 44 eligible g346 decision frames; p_use_qual.py + p_use.py): NON-INFORMATIVE, as predicted at 22:4x.** Qualification (core-cell decoder, frozen): layout 0 0.76 [0.57, 1.00] (n 25), layout 1 0.74 [0.61, 1.00] (n 19) — lower bounds below 0.75. The head replay on HEF features (24 frames with matched controls) is reported for completeness only: control-adjusted score −0.0012 [−0.0026, +0.0007] / −0.0005 [−0.0017, +0.0005]. P-USE closed; the plan-probe line (P-REACH / P-DOSE / P-MIX) supersedes it as the identity assay.
[2026-12-02 02:33 UTC] **Codex round 24** (docs/agents/ROUND24_codex.md): P-MIX (both gates), Q-Pi39 (inconclusive; a formal equivalence claim would need a prespecified tolerance — "board ≈ sim" stays descriptive), P-USE (closed) upheld. P-MIX mechanism refined: UNP's per-window toward-named shares stay above both controls in every window; marginal shares do not identify which episodes turned back — needs paired named-start → slot-lift / slotward-start → named-lift tables. **P-DSEL deferred:** a competing, simpler explanation is that BCall's own pre-close supervision (demos + DAgger, ρ ≈ 1) re-teaches the slot in the same phase → **phase-partitioned refit first** (P-PHASE); P-DSEL later needs exact-restore clone branching at the executable decision, a same-state slot-label control and a dose-matched expert-state coverage control (g358 collection with tiled ExpertP labels, started 02:31, is a pilot only). Board: **Q-Pi40** below.
[2026-12-02 02:33 UTC] **Q-Pi40 (pre-registered now; Codex round-24 card): proper baseline on the hard fresh panel — BC-adapted TurboVLA (216M, decision graph on the Pi 5 CPU, onnxruntime) vs. our board BCall on the exact 210 Q-Pi39 cells.**
- **Arms:** BCall board outcomes = g339 (unchanged, already complete). TurboVLA = the g304 deployment path (turbo_bcall.pth + turbovla_decision_text.onnx, MD5 79c72e1f9f7f d94c4934b5b7 ), E12 synchronous, measured delay (--dauto), same task / reset / episode keys (init 0, seed 5000), g359 on the Pi (≈ 160 s per episode → ≈ 10-12 h). Teacher reference (separate, not the comparison): π0.5 remote at native E5, zero delay, sim, same keys (g360, after g358).
- **Primary:** equal-family success difference **board BCall − deployment-timed TurboVLA**, paired by cell, family-stratified bootstrap (20k, seed 20261201; cells resampled within family; sensitivity: clustered by base task where the LIBERO-Plus table identifies it). **BCall competitive** if the lower bound > −5 points; **superior** if the lower bound > 0; **material deployment deficit** if the upper bound < −5; otherwise inconclusive. Reported: discordances, seven family scores, failures before / after lift, per-episode elapsed time, measured Pi latency and delay; the Q-Pi39 floor verdict stays as is.
[2026-12-02 02:33 UTC] **P-PHASE (proposed, design per Codex round 24; rule to be fixed in code review before fitting):** pre-close loss only from the decorrelated expert stream (UNP ρ = 0) and post-close loss only from BCall's pool (demos + original DAgger), masking chunk timesteps that straddle the first close; matched ρ = 1 phase-partitioned control; total updates and sampled pre / post action counts matched; effective expert dose reported; gates = P-REACH plan gate + round-20 closed-loop rule on fresh pinned resets (init 55-59), plus the paired named-start / slotward-start outcome tables.
[2026-12-02 02:36 UTC] **P-PHASE rule fixed (pre-registered now, before any fit; baselines/train_t2.py --phase_src):**
- **Implementation:** demos keep only frames at / after their first gripper close (41,732 of 63,662); original DAgger files keep only post-close frames; the expert stream (g354 bank, UNP or ρ = 1) keeps only pre-close frames, with chunk timesteps at / after the close masked out of the loss (24,000 masked label steps for UNP); expert stream = 0.5 of the DAgger half (25% of draws), early_w 8,0.5 inside it (half of the expert mass on frames 0-7, half on later pre-close replans 8+). Smoke test passed (50 updates). Arms ρ = 1 (r1x2) vs. UNP (unp2), same everything, 8,000 updates, seed 0; frozen BCall reference.
- **Gate 1 (P-REACH, g345 panel, g353 control):** UNP H ≥ 0.75 (lower bound > 0.50), C_plan ≥ 0.60 and C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0 in each layout.
- **Gate 2 (closed-loop P-XINST, fresh pinned resets init 55-59, seed 9400, 200 episodes per arm, BCall on all 4 cells; g361):** round-20 rule — advance only if C_UNP − C_ρ1 ≥ 15 points with lower bound > 0, C_UNP ≥ 60%, H_UNP ≥ 75% in each layout with lower bounds > 50%, nominal-A UNP − BCall lower bound > −5. Material benefit **excluded** if C_UNP − C_ρ1 upper bound < 10 with nominal competence retained. Mechanism (Codex): per crossed cell, paired outcome table first-window heading (named / slotward / other) × first lift (named / slot / other / none), from reset dumps of the same resets (g361d).
- **Board:** a pass on both gates earns the HEF plan replay and then the 270-episode board test, after Q-Pi40 (Pi busy ≈ 11 h).
[2026-12-02 02:39 UTC] **P-MIX paired outcome table (Codex round 24 request; rt_gate/analysis/p_mix_traj.py, crossed cells, first-window heading → first lift):** UNP 0B: named-start 22 → **named lift 7**, slot 6, other 6, none 3; slotward-start 28 → slot 22, other 4, none 2, named 0. UNP 1A: named-start 10 → **named 0**, slot 5, other 3, none 2; slotward 40 → slot 31, none 9. ρ = 1: 0B named-start 7 → named 4; 1A named-start 3 → named 0. BCall: 0B named-start 12 → named 5; 1A 2 → 0. **No slotward start ever recovered to the named object (0 / 162 across arms); named starts are lost to the slot mid-approach (UNP: 15 / 32 named starts end on the slot or another object).**
[2026-12-02 02:39 UTC] **P-PHASE gate 1 (float P-REACH, g361): FAIL (absolute gate) — but the swapped layout moves for the first time.** UNP H 0.66 [0.52, 0.81] / 0.73 [0.60, 0.86], **C_plan 0.37 [0.13, 0.62] / 0.46 [0.19, 0.73]** (P-MIX: 0.34 / 0.10); ρ = 1 0.10 / 0.00; UNP − ρ1 **+0.27 [+0.04, +0.53] / +0.46 [+0.19, +0.72]** (both margins ≥ 0.15 with positive lower bounds); crossed-cell H 0.44 / 0.52. Absolute thresholds (H ≥ 0.75, C_plan ≥ 0.60) missed in both layouts → no advance; gate 2 closed loop runs for retention and the paired table. Reading: removing BCall's pre-close (ρ ≈ 1) supervision lifted the layout-1 plan switch rate from 0.10 to 0.46 at an identical expert dose — supporting Codex's competing explanation (BCall's own data re-teaches the slot in the selection phase). Cost signal: the pre-close plan is now expert-styled (commanded 382-430 mm vs. BCall 181), so approach-phase motor change is the risk to watch in gate 2.
[2026-12-02 03:47 UTC] **P-PHASE gate 2 (E-0005; closed-loop P-XINST, g361, pinned fresh resets init 55-59; rt_gate/analysis/p_mix.py + p_mix_traj.py): no advance; MOTOR RETENTION FAILS → inconclusive for the switch benefit ("switching heading up, execution down").**

| arm | H orig | H swap | C | nominal-A | no first lift (of 200) | crossed first-window → later windows toward named |
|---|---|---|---|---|---|---|
| P-PHASE ρ = 1 | 0.29 | 0.25 | 0.02 | **23 / 50 (0.46)** | 88 | 0.14 → 0.09 / 0.12 / 0.48 |
| P-PHASE UNP | 0.38 | 0.26 | 0.04 | **19 / 50 (0.38)** | 83 | **0.50 → 0.46 / 0.55** / 0.37 |
| frozen BCall | 0.52 | 0.30 | 0.05 | 50 / 50 | 18 | 0.18 → 0.20 / 0.15 / 0.23 |

- Rule: C_UNP − C_ρ1 = +0.02 [−0.02, +0.07]; nominal UNP − BCall = −0.62 [−0.84, −0.38] → the retention clause fails, so the exclusion clause does not apply → **inconclusive**; the recipe is rejected for deployment.
- **Mechanism (beyond success):** removing BCall's pre-close supervision **does** make the name-directed heading persist (crossed episodes heading toward the named object 50 / 46 / 55% over steps 0-24 vs. P-MIX 32 / 22 / 19%), and slotward starts now rarely dominate (UNP crossed: named-start 50 of 100 vs. P-MIX 32). But the named starts **fail to capture**: 0B named-start 22 → named lift 8, **no lift 14**; 1A 28 → named 3, slot 4, other 7, **no lift 14**. The pre-close behaviour is now the expert's (commanded 382-430 mm per 8 steps vs. BCall 181), and BCall's post-close skills receive the hand in states they never saw — a **phase hand-off mismatch** (skill-chaining terminal / initial state mismatch). The ρ = 1 arm fails identically on nominal cells (0.46), so the loss is from the source partition, not from decorrelation.
- Supports the first half of Codex's round-24 competing explanation (BCall's pre-close slot-consistent supervision suppresses later name use) and refutes this recipe as a fix. Next design question: decouple **target choice** (direction, from the factorial expert) from **motor profile** (magnitude / height / gripper / yaw, from frozen BCall on the same states) — to go through the template's S8 → S3/S4 path with Codex.
- [process] First real rloop iteration (iterations/0001-S3, .43): both agents independently produced competing hypotheses for the mid-approach loss; blind reviews each preferred their own candidate (self-preference recorded); Codex synthesised, Claude checked faithfulness; both voted S7 (read the locked E-0005 gate first). Highest-value new measurement named by the synthesis: same-state A/B prompt-swap command replay at the first executable pre-close replan after frame 7, P-MIX vs. P-PHASE on common states.

[CORRECTION, Codex audit of E-0005] The P-PHASE no-first-lift counts in the 03:4x entry were wrong (64 / 61); correct: ρ = 1 **88**, UNP **83**, BCall 18 of 200. p_mix.py's 'material-benefit excluded' flag now enforces the competence prerequisite (it printed True for P-PHASE; the QUEUE verdict already said inconclusive).
[2026-12-02 03:58 UTC] **E-0009 verdict (history-boundary bug robustness; experiments/E-0009): C-0003 ROBUST — and the bug had been hiding most of the effect.** With each DAgger row's history taken from its own episode (--hist_fix 1; 200 self-history rows = the 200 episode starts):

| early-weighted heads, P-REACH | H L0 / L1 | C_plan L0 / L1 | cos(plan_A, plan_B) | UNP − ρ1 C_plan L0 / L1 |
|---|---|---|---|---|
| ρ = 1, seeds 0 / 1 / 2 | 0.56-0.57 / 0.45-0.46 | 0.12-0.14 / 0.00 | 0.99-1.00 | — |
| UNP ρ = 0, seeds 0 / 1 / 2 | **0.93 / 0.91-0.92** | **0.86 / 0.83-0.84** | 0.51-0.53 | **+0.72 to +0.75 [≥ +0.30] / +0.83 to +0.84 [≥ +0.62]** |
| NCON, seed 0 | 0.93 / 0.94 | 0.86 / 0.88 | 0.49-0.52 | NCON − UNP −0.01 / +0.04 |
| legacy (bugged) UNP, E-0003 | 0.75-0.77 / 0.70-0.72 | 0.49-0.54 / 0.41-0.44 | 0.74-0.88 | +0.41 to +0.48 |

- Rule: contrast ≥ 0.15 with positive lower bound for every seed and layout; ρ1 seed-mean 0.13 / 0.00 < 0.30 → **C-0003 robust**. Magnitude clause triggered (UNP C_plan +0.32 to +0.43 vs. legacy) → **all quantitative E-0003 / E-0004 / E-0005 magnitudes were bug-affected**; the expert-only fixed heads now clear the plan-level absolute gate (H ≥ 0.75, C_plan ≥ 0.60) in both layouts.
- Mechanism of the bug: the legacy DAgger sampler gave frame 0 (the decision frame, half of the early_w mass) the previous episode's last frame as history — a different scene, often with the arm over the basket — while at test time frame 0's history is itself. The head was taught decisions under a corrupted history exactly where the name is the only cue.
- **Next (pre-registered now, E-0010):** P-MIX re-run with --hist_fix 1 (motor-retaining mixture), same E-0004 gates, fresh pinned resets init 60-64. Launched.
[2026-12-02 04:05 UTC] **E-0010 gate 1 (P-MIX + --hist_fix 1, float P-REACH): PASS.** UNP H **0.92 [0.82, 0.98] / 0.91 [0.81, 0.97]**, C_plan **0.85 [0.65, 0.97] / 0.81 [0.62, 0.95]**, UNP − ρ1 **+0.78 [+0.51, +0.96] / +0.81 [+0.62, +0.94]**, crossed-cell H 0.95 / 0.93, cos(plan_A, plan_B) 0.53-0.56; ρ1 0.07 / 0.00 (slot-locked, cosine 0.97-0.99). First head that passes the plan gate while trained on BCall's full mixture. Risk for gate 2: the commanded first-8 reach is now 362-403 mm (BCall 181), expert-like although the expert stream is 25% of draws — the decision frames carry the expert's approach speed. Gate 2 (200 episodes per arm, pinned init 60-64) running.
[2026-12-02 04:25 UTC] **Q-Pi40 teacher reference complete (g360; π0.5 remote, sim, native E5, zero delay; descriptive, not the Q-Pi40 comparison):** π0.5 family-weighted **91.9% [88.1, 95.2]** on the 210 fresh Q-Pi39 cells; **board BCall − π0.5 = −10.0 [−15.7, −4.8]** (old 105-cell panel: −4.8 [−10.5, +1.0]). Families (π0.5 / board BCall, of 30): Language 29 / 22, Robot init 25 / 20, Background 30 / 25, Layout 29 / 26, Sensor noise 26 / 25, Light 30 / 29, Camera 24 / 25. On fresh variants the teacher gap is real and concentrated in instruction rewording and robot-init families — the same families where the grounding line (C-0002…) applies. TurboVLA board arm (g359) 34 / 210.
[2026-12-02 05:01 UTC] **E-0010 gate 2 (closed-loop P-XINST, g363, pinned fresh init 60-64): NO ADVANCE — but the FIRST material closed-loop switch gain: C_UNP − C_ρ1 = +0.19 [+0.10, +0.29]** (C_UNP 0.21, ρ1 0.02, frozen BCall 0.05). Absolute gates fail (C 0.21 < 0.60; H 0.62 / 0.37) and **retention fails in both trained arms** (nominal-A 0.74 vs. BCall 1.00: −0.26 [−0.42, −0.10] each) → registered outcome "switching improves, motor retention fails" → no board promotion.
- **Beyond success:** crossed episodes now **start** toward the named object 82% of the time (ρ1 14%, BCall 16%), then decay over later windows: 56 / 50 / 39 / 24%. Heading → first lift (UNP): 0B named-start 42 → **named 22**, slot 4, other 4, none 12; 1A named-start 40 → named 10, slot 10, other 5, none 15. No certified first lift: ρ1 69, UNP 65, BCall 17 of 200. Named placement UNP 0.465 vs. ρ1 0.33 / BCall 0.425.
- **Two separable deficits remain:** (1) **later-replan reversion** — the name decides the first chunk, but replans after frame 8 are trained almost only on BCall's slot-consistent pool and drift back (P-PHASE, which removed that pool pre-close, sustained 50 / 46 / 55%); (2) **motor cost of decision-frame up-weighting** — both arms (ρ-independent) lose 26 points of nominal placement and command expert-like reaches (362-403 mm / 8 steps vs. 181): the up-weighted expert chunks carry the expert's speed and grasp approach. Both point to the same principled fix: take only the **target choice** (heading) from the decorrelated expert over the whole pre-close phase and the **motor profile** (speed, height, yaw, gripper) from frozen BCall on the same states → template S8 / S4 with Codex.
[2026-12-02 06:25 UTC] **rloop iterations 2-3 (S4 solutions → S5 adversarial; iterations/0002-S4, 0003-S5):** five solution claims C-0019…C-0023. S5 synthesis: **C-0019 factorized distillation (heading from the decorrelated expert over the whole pre-close phase, motor profile from frozen BCall on the same state) — REVISE, lead candidate** (needs a matched-speed control, unconditional 1A named first lifts as the primary, nominal-A as a separate gate); **C-0020 inference-only composition (BCall motor chunk + decorrelated head's heading) — PROCEED as a sim diagnostic**, only after a prompt swap is shown to change the donor's command on common states; C-0023 learner-state relabel — defer until a learner-state steering deficit and valid expert corrections are shown; C-0021 (slot-invariance) / C-0022 (spread decision weight) — structural claims unsupported (revise / kill scope disputed). Engine stopped at the verification cost cap ($26.81 of $25; blocking by design) before the S5 vote → PI budget decision pending (ESCALATIONS.md). E-0011 (mid-episode name swap) is exactly the "prompt swap changes the command" precondition for C-0020 and the discriminator for C-0019.
[2026-12-02 06:28 UTC] **E-0011 (P-REDIRECT) verdict: INCONCLUSIVE by the rule (neither H-use nor H-copy) — the cell split shows later replans follow a switched name only toward the trained slot, in every head.** (720 episodes, measured: 1.01 GPU-h via `rloop job`; rt_gate/analysis/p_redirect.py.)

| head | R (swap − no-swap, first lift = post-swap object) | R by cell 0A / 0B / 1A / 1B | first lifts swap (post / pre / none) |
|---|---|---|---|
| E-0010 UNP | +0.14 [+0.07, +0.22] | 0.07 / **0.33** / **0.17** / 0.00 | 34 / 45 / 41 |
| E-0010 ρ1 | +0.12 [+0.03, +0.18] | 0.00 / **0.33** / **0.13** / 0.00 | 46 / 46 / 28 |
| frozen BCall | +0.11 [+0.03, +0.20] | 0.10 / **0.50** / −0.07 / −0.10 | 50 / 56 / 14 |

R_UNP − R_ρ1 = +0.03 [−0.06, +0.11]; R_UNP − R_BCall +0.03 [−0.03, +0.09]. Rule: H-use needs R_UNP ≥ 0.20 and a ≥ 0.15 gain over ρ1 → no; H-copy needs all upper bounds < 0.10 → no.
- **Beyond the rule (descriptive, but decisive for the design):** the switch redirects only in the cells where the **new** name is the **trained-slot occupant** (0B → A, 1A → B; R 0.13-0.50); where the new name points **away** from the slot (0A → B, 1B → A) R is 0.00-0.10 in all three heads. Post-swap heading shares toward the new object (steps 16-40) move by ≤ 0.1. So later replans are **slot-gated in every head**: a name that agrees with the slot is followed, a name that contradicts it is ignored. Decorrelated training changed only the reset decision (E-0010), not later-replan behaviour — consistent with later replans being trained almost only on BCall's slot-consistent pool (C-0018). This is direct support for C-0019 (factorized supervision over **all** pre-close replans) over a "commit the first decision" fix, and it says why P-PHASE (no BCall pre-close data) sustained heading.
[2026-12-02 06:36 UTC] **Codex round 25** (docs/agents/ROUND25_codex.md; replaces the engine's S5 vote while the engine is at its cost cap): E-0011 **inconclusive upheld; my "slot-gated in every head" wording is retracted** — the cell split was exploratory, and it has a decisive exception: frozen BCall's R is −0.07 in 1A (switch toward the slot) and +0.10 in 0A (switch away). Corrected record: "on these cells, switching toward the trained-slot occupant produced a larger average first-lift response in each tested head (equal-cell toward − away ≈ +0.22 / +0.23 / +0.22); the effect varied by layout." It does not establish that decorrelation changed only the reset decision. A prospective toward − away interaction test with same-state branching at the first executable replan after frame 7 is the proper follow-up (also the donor-command prerequisite for C-0020). **E-0012 design accepted** (SPEEDCTL is the right control; a pass licenses fitting the factorized student; FACT lifts + nominal loss = deployment premise fails; both hybrids failing with a competent pure expert = deprioritise this composition). **Next board slot after Q-Pi40: matched-frame Hailo replay of E-0010's reset decision** (frozen BCall, E-0010 ρ1, UNP on the g345 frames through both HEF views, deployment text table, common noise, NFE4; same per-layout P-REACH gate; float-vs-HEF discordances and measured latency) — a hardware diagnostic only; no closed-loop qualification.
[2026-12-02 07:32 UTC] **E-0012 verdict (privileged factorized composition, zero fits, 600 episodes, measured via rloop job): neither PASS nor INVALIDATED → inconclusive by the rule; selection is solved by heading alone, execution is not.**

| arm | named first lift 0A / 0B / 1A / 1B | named placement (all cells) | no lift / 200 | nominal-A env success | first-close distance |
|---|---|---|---|---|---|
| FACT (BCall speed × ExpertP named heading, BCall z / rot / grip) | 1.00 / **0.64** / **0.84** / 1.00 | 0.00-0.02 | 26 | **0.02** | 1.1 cm |
| SPEEDCTL (same planar, ExpertP z / rot / grip) | 0.00 / 0.02 / 0.00 / 0.00 | 0.00-0.02 | 199 | 0.00 | 5.8 cm |
| frozen BCall | 0.98 / 0.10 / **0.00** / 0.60 | 1.00 / 0.10 / 0.00 / 0.60 | 22 | 1.00 | — |

- Δ_1A = FACT − SPEEDCTL **+0.84 [+0.62, +1.00]**; FACT 1A named first lift 0.84 [0.62, 1.00]; nominal-A FACT − BCall **−0.98** → the retention gate fails, the invalidation condition does not hold.
- **What it shows:** with a name-directed planar heading, BCall's own descent / grasp lifts the named object in the swapped crossed cell 84% of the time (every learned head and BCall: 0-17%) with BCall-quality grasp precision (1.1 cm). Target choice is the only missing piece for the lift. SPEEDCTL (BCall speed + the expert's state-machine z / gripper) never grasps — the expert's phase logic does not survive a foreign planar controller.
- **Why placement is 0 (construction, not policy):** the expert heading is applied every decision; after the lift ExpertP's own phase machine has not registered a grasp, so it keeps pointing at the object, and the hand never carries. Exploratory follow-up (not registered; 5 smoke episodes, 1A, init 80): composing **only until the first certified lift**, with BCall's speed capped by the expert's distance-proportional command, still lifts the named object but closes late (t = 102-261 vs. BCall ≈ 47) and times out short of the basket — BCall's z / gripper hesitate when the hand is driven to an object BCall itself is not targeting. **Reading: BCall's non-planar motor commands are conditioned on its own (slot) target belief; motor profile and target choice are not separable by splicing channels.** This weakens C-0019's premise that frozen-BCall motor labels on crossed states are correct motor targets for the named object.
[2026-12-02 07:36 UTC] **Codex round 26** (docs/agents/ROUND26_codex.md): E-0012 inconclusive upheld; "BCall's motor is conditioned on its target belief" downgraded to a hypothesis (FACT vs. SPEEDCTL swaps height / rotation / grip together and trajectories diverge; the late closes confound approach time with post-arrival waiting — audit: align at first grasp-ready pose). Adverse prior: g270 (grounded head + gnd_oracle failed all 100 hard-swap cells). Proposed: zero-fit same-state **attention substitution** on existing heads, then a grounding on/off × ρ design with E-0010's gates; prior work LUPI (Vapnik & Vashist 2009), Learning by Cheating (arXiv:1912.12294), gaze-regularised VLAs (arXiv:2603.23202), VIMA (arXiv:2210.03094).
- **Correction (Claude, verified in the checkpoints):** BCall and all E-0010 heads were trained with **tsa = 0** — they have **no text-conditioned attention**; the instruction enters only through FiLM in the residual blocks, and the spatial-softmax keypoints are text-independent. The attention-substitution assay is therefore not applicable to the heads in question, and my round-26 premise was wrong. The equivalent internal-variable intervention for this architecture is an **auxiliary privileged target prediction**: a small head on the shared hidden state regresses the named object's agentview image position (LUPI-style; training only), so the representation that drives every action channel must encode the named target. Expert bank with named-object positions (g366, --rec_tgt, pinned init 20-29) is collecting; the card (aux on / off × ρ, E-0010 recipe and gates) goes to Codex before any fit.
[2026-12-02 07:46 UTC] **Codex round 27 accepted E-0014 with amendments; Claude accepts them verbatim → E-0014 pre-registered and locked (experiments/E-0014/prereg.md)**: aux on / off × ρ0 / ρ1 on the E-0010 recipe; MSE over both coordinates; target-readout diagnostic on held-out frames (A vs. B on the same observation and noise); closed-loop gates on pinned init 85-89; increment D_0 = C_{ρ0,on} − C_{ρ0,off} ≥ 0.10 with lower bound > 0 and interaction lower bound > 0; prospective step-16 branching gate on away-from-slot redirection (branching verified exact on E-0011: 360 / 360 swap / no-swap pairs bit-identical before step 16). Dry run of the mixture recipe with the aux head (2 bank files): weighted valid aux share of DAgger draws frame 0 0.031 / frames 1-7 0.219 / frames 8+ 0.063; at iteration 0 the aux gradient norm at the shared block is **8× the action loss's** (2.51 vs. 0.31) — reported, W stays 1.0 as registered. Chain g367 (via `rloop job --exp E-0014`) waits for the bank (g366, 6 / 40), then audit → sets → 4 fits → readout → P-REACH → 1,800 closed-loop / branched episodes.
[2026-12-02 07:48 UTC] **Related-work check for the grounding line (refs verified by `rloop verify`, 17 / 17):** closest 2026 work — CAG (arXiv:2602.17659: vision shortcuts make VLAs execute the scene's usual task; fix = inference-time mixing with a language-unconditioned vision-action policy), PerturBot (arXiv:2610.04616: perturbative training against shortcut priors + a GroundFscore), "Robust Skills, Brittle Grounding" (arXiv:2602.24143: stable object-location associations hide wrong-object grasps), "Unmasking the Illusion of Embodied Reasoning" (arXiv:2604.18000: counterfactual layouts → the salient object is grasped regardless of instruction), "Seeing Is Not Reaching" (arXiv:2611.32206), CIG (NeurIPS 2026 poster, contrastive counterfactual-instruction objective), keyframe-focused imitation (arXiv:2106.06452) and BPP (arXiv:2602.15010) for decision-frame emphasis against copycat cues.
- **What is ours, as far as this check shows:** a controlled factorial identification on a Pi-deployable 12M head — slot-name correlation ρ and decision-frame dose manipulated separately, with matched controls: name use needs both (E-0003 / E-0009, 3 seeds); within-scene pairs add nothing material (E-0002); the reset decision transfers into closed loop only partly (E-0010 +0.19) because later replans are not steered away from the slot (E-0011, exploratory); a privileged heading makes the frozen head's own grasp lift the named object (E-0012). The prior papers diagnose the shortcut or fix it with inference-time mixing / perturbation / contrastive objectives; none separates correlation from decision-frame dose, and none tests on embedded hardware.
- **Baselines this adds:** CAG-style inference mixing is the proper comparator for C-0020 (composition); PerturBot's perturbative training is a proper training-time baseline for E-0014 if E-0014 passes. Both need adapting to a 12M FiLM head before any claim.
[2026-12-02 08:09 UTC] **E-0014 pre-fit bank audit (g366; experiments/E-0014/results/bank_audit.txt):** 40 files, 100 episodes per cell, ≈ 40 pre-close frames per episode; 200 / 200 paired A/B starts have identical non-text policy inputs; named-coordinate separation at frame 0 median 0.173 (min 0.078) image fractions. **Caveat Codex anticipated, now confirmed: the named object's start position barely varies across resets (within-slot spread median 0.0000, max 0.0088)**, so at frame 0 the aux target is a function of (name, layout) and a correct readout can be a learned two-slot lookup rather than visual localisation; later pre-close frames (the hand moving, objects static) and held-out resets (g345, init 35-49) are where the readout diagnostic can discriminate. Reported as registered; fits proceed (chain g367).
[2026-12-02 08:12 UTC] **E-0014 interim (fits + readout + plan gate; closed loop running):** readout on 29 held-out frames with both objects visible: ρ0-on — both A and B predictions closer to their named objects **0.64 / 0.60** (layouts 0 / 1), predictions move 0.73 / 0.68 of the A-B separation with the name; ρ1-on **0.00 / 0.00** (moves 0.29 / 0.20) → the readout learned a name-dependent target only under decorrelated data. Aux gradient dominates early (16× the action loss at it 0) and falls below it by it 6,000 (aux MSE 1e-4). Plan gate (ρ0-on vs ρ1-on): H 0.93 / 0.90, C_plan 0.86 / 0.79, gain +0.80 / +0.79 (lower bounds ≥ 0.58) → passes, like E-0010; the aux increment is decided in closed loop (D_0).
[2026-12-02 10:36 UTC] **E-0014 verdict (auxiliary privileged named-target prediction; rt_gate/analysis/p_aux.py; 1,800 episodes, pinned init 85-89): NO aux benefit — D_0 = +0.02 [−0.03, +0.08] (upper bound < 0.10), interaction +0.02 [−0.03, +0.08]; no closed-loop qualification; step-16 away-redirection gate fails.**

| arm (no-swap) | C | H L0 / L1 | nominal-A | no lift / 200 | step-16 R away / toward |
|---|---|---|---|---|---|
| ρ0 aux on | 0.27 [0.12, 0.45] | 0.65 / 0.42 | 0.80 | 54 | 0.02 / 0.10 |
| ρ0 aux off | 0.25 [0.13, 0.39] | 0.67 / 0.42 | 0.82 | 53 | 0.02 / 0.09 |
| ρ1 aux on | 0.04 | 0.46 / 0.28 | 0.80 | 57 | 0.00 / 0.12 |
| ρ1 aux off | 0.04 | 0.48 / 0.29 | 0.82 | 63 | 0.00 / 0.19 |
| frozen BCall | 0.05 | 0.53 / 0.30 | 1.00 | 21 | — |

- **Rule:** C(ρ0 on) − C(ρ1 on) = +0.23 [+0.12, +0.34] passes the gain clause, but C 0.27 < 0.60, H < 0.75 and nominal-A − BCall = −0.20 [−0.36, −0.06] fail → not qualified. Aux increment fails (D_0 upper bound 0.08). Because nominal competence is not retained the "clean kill" clause of Codex's rule does not formally apply, but on / off arms have the same motor loss (0.80 vs. 0.82) and the readout was name-dependent (0.64 / 0.60), so the auxiliary loss is practically inert for behaviour at this dose → **graveyard** (revive only with a target variable that the action path demonstrably reads, e.g. a target-conditioned architecture).
- **Replication (free, from the off arms):** decorrelation's closed-loop switch gain reproduces on a fresh bank and fresh resets: ρ0 − ρ1 C = +0.21 (off) / +0.23 (on), cf. E-0010's +0.19.
- **Mechanism, now prospective and registered:** later replans almost never redirect **away** from the trained slot (R_away 0.00-0.02 in all four heads) while toward-slot switches move first lifts (0.09-0.19) — the E-0011 exploratory pattern holds prospectively for redirection away from the slot. The head encodes the named target (readout) yet its later actions follow slot geometry: the representation knows, the controller does not use it after the first chunk.
[2026-12-02 10:37 UTC] **Board-gap analysis (zero cost; Q-Pi39 board g339 vs. π0.5 g360 on the same fresh LIBERO-Plus Spatial cells):** every board failure in Background (5) and Language (8) and 6 / 10 in Robot-init are cells π0.5 solves. In the failed episodes the board head **lifted a different object** (the ramekin or the other black bowl) in 4 / 8 Language, 4 / 10 Robot-init and 1 / 5 Background failures; first close 6-9 cm from the target. The failing Language variants refer to the bowl by **relation** ("the black bowl that's on the ramekin", "the dark dish on the timber storage unit", "next to the ramekin"). Reading: a large share of the board's 10-point teacher gap on fresh Spatial variants is the same target-selection failure as the Object grounding line — Spatial tasks discriminate between two identical bowls only through language, and every LIBERO-Spatial training scene pairs one layout with one target (ρ = 1 by construction). This links the grounding mechanism (C-0003) to a measured board benchmark gap → card sent to Codex (round 28).
[2026-12-02 10:40 UTC] **Codex round 28** (docs/agents/ROUND28_codex.md): E-0014 graveyard upheld ("inert for the incremental behavioural benefit at this dose"; the loss did change what is decodable). **Crossed-bowl Spatial card accepted as the next training experiment**, with the late-redirection assay inside it (no standalone card). Required before fitting: (i) blind-score all 38 Q-Pi39 board failures (first-chunk direction, first lifted object, placement; join teacher outcome afterwards) — only 9 wrong lifts are documented, worth ≤ 4.29 board points, and "explains most of the gap" needs ≥ 11 net wins (183 / 210); (ii) same-start relation pairs from one demonstrator (π0.5 or a privileged expert) verified by simulator object IDs, side reversed across layouts, unseen layouts / phrasings held out; matched ρ = 1 control; E-0010 mixture + hist_fix; aux off. Comparators: CAG-style inference mixing (record its Pi inference time), PerturBot. Rule proposed by Codex (to lock before fitting): sim qualification C ≥ 0.60, +0.15 over ρ1 (lower bound > 0), H ≥ 0.75 per layout, nominal-placement lower bound > −5; board on the same 210 Q-Pi39 cells, family-stratified paired bootstrap; positive if lower bound > 0; majority closure needs ≥ 11 net wins attributable to audited reset-target rescues. Next: failure scoring + feasibility of the relational counterfactual instructions for the 10 Spatial layouts.
[2026-12-02 11:37 UTC] **E-0015 first-lift result (π0.5 on counterfactual relations, 10 tasks × 10 resets):** π0.5 first-lifts the OTHER bowl in tasks 1 (8), 3 (9), 5 (10), 6 (9), 7 (10), 9 (10) → 6 tasks pass the first-lift clause; tasks 0, 2, 8 (relation "next to the ramekin" / "next to the plate") π0.5 lifts the ORIGINAL bowl 10 / 10 although the counterfactual instruction is itself a LIBERO-Spatial training instruction — the teacher is scene-shortcutted there (the CAG phenomenon in π0.5 itself); task 4 ambiguous (bowl_1 7 / 10). **Placement clause unscored:** the harness recorded final positions only for the env target and the plate, so bowl_2's placement cannot be read — a deviation; harness now stores every object's final position (fin_all) and the 6 first-lift-passing tasks are re-run unchanged (g370) to score placement before the card proceeds.
[2026-12-02 12:22 UTC] **E-0015 verdict (teacher acceptance): 6 / 10 tasks ACCEPTED → the crossed-bowl card proceeds.** Re-run with every object's final position (g370, same resets): π0.5 lifts and places the OTHER bowl on the plate in task 1 (8 / 8), 3 (9 / 9), 5 (10 / 10), 6 (10 / 10), 7 (10 / 10), 9 (10 / 10). Rejected: tasks 0, 2, 8 (π0.5 picks the scene's usual bowl 10 / 10 despite a valid training-set instruction naming the other one) and 4 (ambiguous). Both relation sides are covered (the accepted relations: next to the cookie box, on the wooden cabinet ×2, on the cookie box, on the stove ×2). Next: E-0016 prereg — π0.5-driven same-start relation pairs on these 6 layouts (original + counterfactual instruction per reset), Codex round-28 rule, matched ρ = 1 control, E-0010 mixture + hist_fix; the 4 rejected layouts become a transfer check (the student must not exceed what its teacher can show, but it can be tested there).
[2026-12-02 14:25 UTC] **E-0016 verdict (crossed-bowl Spatial; sim, fresh pinned init 40-44; rt_gate/analysis/p_xbowl.py): NOT QUALIFIED — and the card's premise is weakened: frozen BCall already follows the counterfactual relations.**

| head | accepted tasks: C | H orig / H cf | named-bowl placed (cf) | nominal | transfer tasks C |
|---|---|---|---|---|---|
| ρ0 (crossed pairs) | **0.93** [0.80, 1.00] | 1.00 / 0.93 | 0.93 | 0.93 | 0.45 |
| ρ1 (control) | 0.83 [0.50, 1.00] | 1.00 / 0.83 | 0.80 | 0.97 | 0.45 |
| frozen BCall | **0.83** [0.50, 1.00] | 1.00 / 0.83 | 0.83 | 0.97 | 0.45 |

- Rule: C0 0.93 ≥ 0.60 and H ≥ 0.75 pass, but C0 − C1 = +0.10 [0.00, +0.30] misses the 0.15 margin and nominal ρ0 − BCall = −0.03 [−0.20, +0.10] fails the −0.05 lower-bound clause → not qualified; no board run.
- **What this says about the board gap:** with the canonical LIBERO-Spatial wordings, the deployed BCall already picks the bowl a relation names in a layout where that relation points to the OTHER bowl (25 / 30 other-bowl first lifts, C 0.83) — unlike the Object heads, it is not slot-shortcutted on in-vocabulary relations. The board's Language-family failures (E-0015 analysis) use **novel paraphrases** of relations ("the dark dish on the timber storage unit", "the black bowl that's on the ramekin"), so the binding that fails there is **paraphrase → relation**, not relation → bowl. The crossed-bowl recipe cannot target that. On the 4 transfer layouts (where π0.5 itself is shortcutted) all heads sit at C 0.45 with 5-6 no-lift episodes — no head transfers there.
- Next candidate (for Codex): the Language-family gap as a paraphrase-robustness problem (the earlier Q-Pi31 language fix with exact paraphrased instructions reached 77.8 on the board for Goal / LIBERO-10) — measure whether the 8 board Language failures are paraphrase failures by replaying their cells in sim with the canonical instruction (zero training).
[2026-12-02 14:29 UTC] **Language-failure replay (8 board Language failures of Q-Pi39, sim float BCall, same cells; g372):** 5 / 8 also fail in sim (1033, 1053 "…next to the ramekin" in conversational wrappers; 1189, 1349, 1372 descriptive paraphrases "darkhued rounded container…", "darkcolored vessel…", "dish on the timber storage unit"); 3 / 8 succeed in sim (board-specific). The canonical-instruction arm did NOT run as intended: --desc_base only strips LIBERO-Plus suffix tags and leaves paraphrases unchanged (logged instructions identical) — the variant → base-task mapping is needed first (not in bcall_text.json). So far: the sim-reproducible Language failures are concentrated in descriptive object paraphrases ("dark rounded container" for "black bowl"; "timber storage unit" for "wooden cabinet") — a lexical-grounding problem of the frozen CLIP-RN50 text table, not a relation-binding problem.
[2026-12-02 14:39 UTC] **Q-Pi40 verdict (E-0006; board, 210 fresh LIBERO-Plus Spatial cells): our 12M BCall is COMPETITIVE with BC-adapted TurboVLA 216M on the Pi — BCall − Turbo = +2.9 [−2.9, +8.6] points (lower bound > −5; not superior).** Turbo family-weighted 79.0 vs. BCall 81.9; discordant BCall-only 24 / Turbo-only 18.
- Families (BCall / Turbo, of 30): Camera **25 / 17**, Sensor noise 25 / 21, Robot init 20 / 18, Light 29 / 28, Background 25 / 26, Layout 26 / 27, **Language 22 / 29**.
- Beyond success: Turbo's failures are mostly no-lift (21 / 44 vs. BCall 5 / 38); Turbo runs with a mean executed delay of **25 control steps** (≈ 1.25 s per decision on the Pi CPU) vs. BCall's 1.4 — Turbo's wins come despite acting open-loop for long stretches, its losses concentrate in viewpoint / sensor perturbations.
- **Language 29 vs. 22 is the key cross-check:** TurboVLA's BERT text encoder handles the descriptive paraphrases that our frozen CLIP-RN50 text table misses (see the 14:2x replay: 5 / 8 sim-reproducible Language failures are lexical paraphrases). The board's language gap to π0.5 (29) is closed by a stronger text encoder at Turbo's cost; the target is the same robustness inside our 12M / Pi budget.
[2026-12-02 14:46 UTC] **E-0013 rerun (deviation, before any HEF score existed):** the first run crashed before the Pi was used — the g345 panel dumps lack the second camera image (rgb2). The panel was re-dumped (g345b, identical resets; verified Fboth identical, max diff 0.0) with rgb2, and the locked analysis is rerun on g345b for both float and HEF arms.
[2026-12-02 14:49 UTC] **E-0013 verdict (board hardware diagnostic: E-0010's reset decision through the real Hailo-8L, both camera views, 272 frames): TRANSFERS.** On HEF features the decorrelated head keeps H 0.92 [0.82, 0.98] / 0.90 [0.80, 0.97], C_plan **0.84** [0.64, 0.96] / **0.81** [0.61, 0.94], gain over ρ1 +0.78 [+0.51, +0.96] / +0.81 [+0.61, +0.94] — all per-layout gates pass. Float vs. HEF differences ≤ 0.008 in C_plan for every head and layout (BCall 0.225 → 0.218 / 0.000 → 0.003; UNP 0.843 → 0.840 / 0.813 → 0.805); A / B plan cosines unchanged to 0.004. The int8 NPU features preserve the learned name response exactly; any future grounding gain will not be lost at the hardware interface. (Diagnostic only: E-0010 failed its closed-loop gate.)
[2026-12-02 14:55 UTC] **E-0017 pre-registered (board, Codex round 29):** Raw / Canonical / Retrieved (MiniLM, 22 / 30 correct retrievals) instruction on the 30 Q-Pi39 Language cells; Retrieved gate ≥ 26 / 30 and ≥ 4 net over Raw; launched on the Pi.
[2026-12-02 16:27 UTC] **E-0017 verdict (board, Pi 5 + Hailo-8L, 30 Q-Pi39 Language cells, same frozen head): the vocabulary explanation is CONFIRMED on the board — Canonical 30 / 30 vs. Raw 24 / 30 (6 wins, 0 losses, net +6); the deployable MiniLM Retrieved arm FAILS its gate — 23 / 30, net −1 vs. Raw (4 wins, 5 losses), 1 / 8 successes on its wrong retrievals.**
- Raw on the board 24 / 30 (Q-Pi39 had 22 / 30 on the same cells: 2-cell run-to-run variation). The sim twin agrees: Canonical 30 vs. Raw 21, Retrieved 23.
- **Reading:** with its own training command the deployed 12M head solves every fresh Language variant on the real board — the whole Language-family gap to π0.5 / TurboVLA (29) is instruction understanding, not perception or control. The bottleneck of the deployable fix is the canonicalizer: every wrong retrieval hands the head a command for a different bowl or landmark and almost always fails (1 / 8). E-0018 (canonicalizer accuracy on 390 variants) decides whether a stronger off-board canonicalizer is deployable.
[2026-12-02 16:28 UTC] **E-0018 verdict (off-board instruction canonicalizers on 390 LIBERO-Plus Spatial language variants; held-out 360 off-panel; rt_gate/analysis/p_canon.py): NO method is board-eligible (≥ 0.95 needed).** Held-out exact-command accuracy: bge-base **0.79** [0.66, 0.90] (selected; panel 24 / 30), Qwen2.5-7B-Instruct as a constrained chooser 0.72 [0.52, 0.89] (panel 22 / 30), all-MiniLM-L6-v2 0.63 [0.50, 0.75] (panel 22 / 30), gte-Qwen2-7B-instruct (instruction-prompted last-token embedding) 0.38 [0.22, 0.53] (panel 14 / 30; first run crashed on a script bug, rerun alone, same data and prompt). Even a 7B instruction-tuned LLM picking among 10 commands misreads 28% of the paraphrases: the variants change the referring expression ("dark rounded container on the cooking appliance") while the 10 commands differ only in the spatial relation, so similarity- and choice-based canonicalization confuses relations. **Per the rule, retrieval is not the deployable fix; next is policy-side paraphrase training** — the earlier Q-Pi31 recipe (heads trained on π0.5 rollouts under the exact paraphrases) on Spatial, scored on the held-out paraphrases (E-0018's 360 off-panel variants give a ready test set) and then on the board's 30 Language cells.
[2026-12-02 16:29 UTC] **Next (policy-side paraphrase training; card to Codex round 30, data collection started as reversible prep):** split of the 390 Spatial language variants (rt_gate/spatial_lang_split.json, seed 20261202): 240 train / 120 held-out test / 30 board panel. π0.5 drives and labels one episode per train variant under its exact paraphrase (g375, 240 episodes, init 0) — the Q-Pi31 recipe. No fit before Codex accepts the rule.
[2026-12-02 20:00 UTC] **E-0019 sim gates PASS (120 held-out raw paraphrase variants, 1 episode each; rule from Codex round 30):** paraphrase-trained head **111 / 120** raw vs. frozen BCall 83 / 120 → **+28 net [+14, +42]** (gate ≥ 12, lower bound > 0 ✓) and vs. the matched canonical-data control 92 / 120 → **+19 net [+8, +31]** (gate ≥ 6, lower bound > 0 ✓); retention with canonical wording: all three heads 120 / 120 (difference 0 [0, 0], gate lower bound > −5 points ✓). The control's own +9 over BCall is the "more π0.5 data" share; the remaining +19 is wording exposure. Fit note: --group_w crashed on files emptied by the takeover-success filter (fixed; 234 / 233 files kept). **Board qualification run launched (g378):** treatment, control and BCall, each with the raw instruction, on the 30 locked Language cells (gate: treatment ≥ 28 / 30, ≥ 4 net over contemporaneous BCall, zero BCall-only successes, ≥ 2 net over the control).
[2026-12-02 21:15 UTC] **E-0019 board interim (Pi 5 + Hailo-8L, raw instruction, 30 locked Language cells):** paraphrase-trained head **29 / 30**, matched canonical-data control 21 / 30 → treatment − control **8 wins, 0 losses** (gate ≥ 2 net ✓); treatment ≥ 28 / 30 ✓. The contemporaneous BCall arm did not run (its head file had been removed from the Pi after Q-Pi39 and the chain only copied the new heads — my error); it is re-running now (g378bc) before the remaining clauses (≥ 4 net over BCall, zero BCall-only successes) are scored.
[2026-12-02 21:49 UTC] **E-0019 board verdict: QUALIFIED (all four pre-registered board clauses).** Pi 5 + Hailo-8L, raw paraphrase instruction, 30 locked fresh LIBERO-Plus Spatial Language cells: paraphrase-trained 12M head **29 / 30**, contemporaneous deployed BCall 23 / 30, matched canonical-data control 21 / 30. Treatment − BCall **6 wins, 0 losses** (≥ 4 net ✓, zero BCall-only ✓); treatment − control 8 wins, 0 losses (≥ 2 net ✓); treatment ≥ 28 / 30 ✓. This matches TurboVLA (29) and π0.5 (29) on the Language family on the board, within the 12M head and its unchanged ≈ 50 ms decision. Sim: +28 net over BCall on 120 held-out paraphrases, retention 120 / 120.
[2026-12-02 21:55 UTC] **Paused by the PI ("stop the process for now").** Stopped: the hourly cron, the E-0029 board run (3 / 210 episodes done; incomplete — no verdict; restart from scratch with g379.sh), its tunnel and the Pi servers (paraphrase head file removed from the Pi), and the template engine (already halted on the E-0022 audit escalation; $138.66 / $150 spent; 5 threads, E-0020…E-0028 in its queue, none applied further). GPUs free. Open PI decisions in ESCALATIONS.md: engine budget, E-0005 / E-0009 audit provenance, publication of the vendored rloop/.
[2026-12-02 22:42 UTC] **Paused again by the PI ("stop the progress for now").** Stopped: hourly cron, E-0029 board run (1 / 210 episodes, no verdict; restart with g379.sh after mkdir -p g379 and removing any stale g379.done), the template engine and its executors (incl. E-0024's panel job, interrupted mid-run — its results are incomplete), Pi servers (copied head removed). GPUs and Pi idle. Engine spend $147.28 / $200.
