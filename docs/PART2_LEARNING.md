# Part 2: learning and simulation (GS11)

**Goal:** turn each compiled encoder into a policy trained for the board's real delay and quantization, then measure success against object speed in simulation.

## 2a. Does training on the belt fix the motion loss? (hypothesis 2)

Our policy learned only from demonstrations with **still** objects. On the belt it loses 20-30 points even with zero delay, so the gap comes from what it has seen, not from delay.

**Cheapest test, self-imitation.** This is one round of reinforcement learning with a 0/1 reward:

```
 run the policy on the belt   ──►  keep only the successful   ──►  fine-tune on them        ──►  test on new
 (board delay, random speeds)       episodes                        (+ the original demos)        starting scenes
        ▲                                                                                         │
        └───────────────────────────────── repeat if it helps ─────────────────────────────────────┘
```

Two things make it cheap and fair:

- **Exactly the deployment setting:** delay 2 steps (100 ms, slightly worse than the Pi's 60-74 ms), 4 flow steps, strict 3 cm lift, random belt, speed drawn from {0, 2.5, 5, 7.5, 10} cm/s.
- **Held-out test scenes:** training uses LIBERO starting states 20-49 and tests use 0-14.

**Control:** the same fine-tuning on *all* episodes, failures included. If that helps just as much, the gain comes from seeing moving objects, not from learning from successes.

### Round 1 result (2026-11-12): it works on 5 cm/s, not yet on 10 cm/s

![self-imitation round 1](../figures/selfimit_r1.png)

| Policy (delay 2, strict lift, held-out scenes) | still | back-and-forth 5 cm/s | random 5 cm/s | random 10 cm/s |
|---|---:|---:|---:|---:|
| Before | 77 | 50 | 52 | 32 |
| Control, all 600 episodes | 85 | 49 | 57 | 29 |
| **Self-imitation, 328 successes** | **93** | **61** | **67** | 32 |

Success in %, n=100 per cell (±10 points).

- **5 cm/s:** +13 points over before (pooled over both belts, p≈0.01) and +11 over the control (p≈0.03). The gain comes from learning from successes, not from just seeing moving objects.
- **10 cm/s:** no gain. Only 28% of the 10 cm/s episodes succeeded, so they are a small share of the training data.
- **Still objects also improve, 77 → 93.** Unexpected, because there was no motion to learn.

Cost: 600 episodes to collect (about 25 min on 48 workers) and **1 minute** of fine-tuning.

**Ablations and round 2 (g12, complete), success %, n=100 per cell:**

| Fine-tuned on | still | back-and-forth 5 | random 5 | random 10 |
|---|---:|---:|---:|---:|
| (before) | 77 | 50 | 52 | 32 |
| control: all 600 episodes | 85 | 49 | 57 | 29 |
| 106 still-object successes | 89 | 59 | 61 | 33 |
| 222 moving-object successes | 90 | 63 | 66 | 41 |
| all 328 successes | **93** | 61 | **67** | 32 |
| **all successes, advantage-weighted** | 91 | 60 | 64 | **48** |
| round 2 (collect again with the round-1 policy) | 92 | **66** | 64 | 35 |

- **Advantage weighting fixes 10 cm/s: 32 → 48** (p≈0.02), with 5 cm/s unchanged. Each success is weighted by 1 − (success rate of its task and speed), the baseline used in policy gradients. Rare successes at high speed then count more. One line of code.
- **Still-object successes alone give about +9 at 5 cm/s, and the board's delay doesn't matter for that (g15).** The same number (106) of still-object successes recorded at **zero delay** gives 84 / 66 / 66 / 36, vs. 89 / 59 / 61 / 33 for ones recorded at delay 2. So the gain comes from more successful data near the test conditions, not from training at the board's delay. **The "train at the board's delay" half of hypothesis 2 is NO-GO**, at least for a delay of 2 steps.
- **Round 2 adds nothing** (5 cm/s pooled: 130 vs. 128 successes out of 200). Next: advantage weighting in round 2 rather than plain repetition.

**Mechanism probe 1, tracking gain: NO-GO as an explanation.** Freeze the scene, shift the target 1-3 cm along the belt, and measure how far the planned 16-step path shifts. A gain of 1 means the plan follows the object fully.

| Policy | gain at step 5 | at step 30 |
|---|---:|---:|
| deployed `rn50sp` | 0.06 | 0.18 |
| self-imitation (all successes) | 0.07 | 0.14 |
| `rn50s160` (5×5) | 0.04 | 0.17 |
| `rn50x4` | 0.06 | 0.13 |

The gain is low for every policy, and it doesn't separate the ones that handle motion well from the others. Each plan moves only a little toward the object, and replanning every 8 steps does the rest of the tracking.

**Probe 2, aiming ahead: also NO-GO, and it points to a cause.** The previous frame shows the object at x and the current frame at x + u, so the object is moving u per step. Compare the plan with the one for a still object at x + u. The difference is about **zero for every policy**: −0.04 to −0.08 m of plan shift per metre of per-step motion, or about −0.1 mm at 5 cm/s. No policy aims ahead of a moving object, so the success differences between policies come from reacting faster, not from prediction.

**Why, and the next test (g17, running).** The two frames the policy sees are **50 ms apart**. At 5 cm/s the object moves 2.5 mm in that time, about a third of a pixel in a 224-px image and 1/30 of a 7×7 cell. Motion is practically invisible, so nothing can learn to use it. The fix is to make the older frame 4 or 8 steps old (200-400 ms, 1-2 cm of motion). Then advantage-weighted self-imitation on moving episodes has a speed it can see.

| Policy | Older frame | still | back-and-forth 5 | random 5 | random 10 |
|---|---|---:|---:|---:|---:|
| advantage-weighted (above) | 1 step back | 91 | 60 | 64 | 48 |
| same, older frame 4 steps back | 4 steps | 92 | 67 | 61 | 36 |
| same, older frame 8 steps back | 8 steps | 87 | 60 | 64 | 41 |

**NO-GO.** Neither gap helps: at 10 cm/s the 4-step gap gives 36 and the 8-step gap 41, vs. 48 for 1 step. Making motion visible isn't enough for the policy to use it. The partial 8-step result looked promising only because it covered the easier early tasks.

Code: `--hgap` in [rt_gate/rt_eval.py](../rt_gate/rt_eval.py) and [rt_gate/selfimit.py](../rt_gate/selfimit.py). A run with `--hgap 1` reproduces the earlier episode exactly.

**Probe 3, oracle aiming (g58, 2026-11-17; rule fixed in QUEUE.md Q2 before launch): NO-GO by the rule, but a small effect is not ruled out.** Give the arm the belt's *true* velocity: while the object rides the belt, add k × v to the arm command, so at k = 1 the arm moves with the object and a stale plan stays valid (`rt_eval.py --ff k`; controller gain measured at 0.0127 m per step per unit). This is the upper bound of any velocity-based correction, including Pace-and-Path-style chunk correction. Recipe `x4dn3`, seed 0, 2 scene seeds, success %, n ≈ 70-85 per cell:

| k | back-and-forth 5 | random 10 |
|---|---:|---:|
| 0 (no correction, same initial states) | 73 | 56 |
| −1 (wrong sign, check) | 43 | 46 |
| 0.5 | 75 | 64 |
| 1 (co-move) | 72 | 43 |
| 2 | 49 | 25 |

Rule: GO if the best k adds ≥ +10 at 10 cm/s. Best is **+8.3** (k = 0.5; 95% interval −13 to +27), so NO-GO. Full co-motion (k = 1) costs 13 points and k = 2 costs 30; the wrong sign hurts, so the correction is wired the right way. **Correction (2026-11-17 12:45 UTC):** the first scoring used a k = 0 baseline whose second scene seed started from other initial states (`--init0 5`, the convention for scene seed 2000, which g57-g59 did not follow). Re-scored on the same initial states, the best gain is +8.3, not +0.9. With n ≈ 70 the test cannot see effects under about 20 points, so "partial co-motion helps a little" remains open.

**Where motion failures actually happen** (recipe, 3 seeds, % of episodes):

| Belt | success | fails after lifting the object | never lifts it |
|---|---:|---:|---:|
| still | 92 | 7 | 1 |
| back-and-forth 5 | 73 | 20 | 7 |
| random 5 | 76 | 12 | 12 |
| random 10 | 61 | 20 | 19 |

About **half the loss from motion happens after the object is already lifted**, where aiming cannot matter.

**Probe 4, traces of every episode (g59, Q5).** `rt_eval.py --trace 1` records object and hand position, gripper command and belt velocity at each step. Recipe, 3 seeds, the same scenes. Failures, % of episodes ([rt_gate/analysis/grasp_failures.py](../rt_gate/analysis/grasp_failures.py)):

| Belt | success | dropped after lifting | never lifted | other |
|---|---:|---:|---:|---:|
| still | 89 | 6 | 2 | 3 |
| back-and-forth 5 | 71 | 14 | 9 | 6 |
| random 10 | 57 | 15 | 26 | 2 |

What the traces show (medians):
- **The gripper takes the bowl by its rim**: in successful grasps the hand closes about 4-4.7 cm from the bowl's centre. My pre-set "off-centre" threshold (2 cm) was wrong for this geometry, so the finer split of never-lifted failures in the pre-registered classifier is not usable.
- **Never lifted at 10 cm/s (26%)**: the gripper closes **7.4 cm** from the bowl's centre, about 3 cm past the rim, so it closes on air. At 10 cm/s, 3 cm is 300 ms of bowl motion, consistent with the age of the plan being executed (100 ms delay plus up to 400 ms into the 8-step plan).
- **Drops (6% still → 15% moving)**: the close looks normal (4.0 cm), but the hand had passed much closer to the bowl's centre on the way (closest approach 0.8-1.1 cm vs. 1.9-2.7 cm in successes). The fingers likely catch the rim at a bad angle. Drops already happen on still objects and double with motion.

**Reading:** at 10 cm/s the main failure is a close timed about 300 ms late; at 5 cm/s it is a poor grip that drops. The rule in QUEUE.md Q5 asked for one dominant class; the two speeds point to different ones, so per the rule this is reported. Both are followed up: Q6 (g60, running) tests whether co-motion fixes the late closes; probe 5 below explains the drops.

**Probe 5, why lifted bowls drop (Q8, g59 traces, no new runs; [rt_gate/analysis/drop_mechanism.py](../rt_gate/analysis/drop_mechanism.py)).** Rule fixed before the analysis: *release* if the gripper command opens between lift and fall, *slide-out* if it stays closed; dominant at ≥ 60%.

| Belt | drops | slide-out | release |
|---|---:|---:|---:|
| still | 18 | 14 | 4 |
| back-and-forth 5 | 35 | 32 | 3 |
| random 10 | 30 | 20 | 10 |
| pooled | 83 | **80%** | 20% |

- **Slide-out dominates.** The policy keeps the gripper closed; the bowl falls 12-20 steps after the lift, 11-19 cm short of the plate.
- **What predicts it: where on the rim the fingers hold the bowl at the lift.** Successes hold it 4.0-4.8 cm from the centre (the rim). 67% of slide-outs hold it outside 3.6-5.0 cm, vs. 20% of successes; |distance − 4.2 cm| separates the two with AUC 0.78. Grasp height, close-to-lift time and the offset along the belt's motion do not differ (medians within 0.5 cm, 1 step).
- **So a drop is a bad rim grip, decided before the lift**, and it happens on still bowls too (motion just makes it 2-3× more frequent). A real robot can't see the hand-bowl distance, but it does report the finger opening, which should differ when the fingers miss the rim. Q9 checks that.


**Probe 6, half co-motion with enough episodes (Q6, g60).** Both arms run fresh on identical episodes: recipe 3 seeds, scene seeds 1000-4000, 120 paired task files per cell. Rule fixed before launch (GO: ≥ +8 at 10 cm/s with the interval above 0). Success %, belt-collision episodes excluded ([rt_gate/analysis/q6_comotion.py](../rt_gate/analysis/q6_comotion.py)):

| Belt | k = 0 | k = 0.5 | diff [95%] | never lifted 0 → 0.5 | lifted, then failed 0 → 0.5 |
|---|---:|---:|---:|---:|---:|
| random 10 | 56.0 | 53.4 | −2.6 [−8.0, +2.7] | 23.4 → 20.9 | 20.7 → 25.7 |
| back-and-forth 5 | 70.4 | 76.0 | **+5.6 [+1.0, +10.3]** | 8.9 → 5.2 | 20.6 → 18.8 |

**NO-GO by the rule; oracle co-motion is closed, and P1 (estimating velocity on the Pi) is not built.** The earlier +8.3 at 10 cm/s (n ≈ 70) was noise. Co-motion does what Q5 predicted for the late closes (never-lifted falls at both speeds), but at 10 cm/s it adds about as many drops, so the net is zero. The small gain at 5 cm/s is real but is an upper bound with the true velocity; an estimate on the Pi would give less. The lever that is left is the grip itself (probe 5, Q9).

**Probe 7, can the robot feel a bad grip? (Q9, g61).** The same 180 jobs as g59, now also logging the two finger joints (episodes reproduce g59 exactly). Rule fixed before the run: a re-grasp rule is tested only if the finger opening at the lift separates slide-outs from successes with AUC ≥ 0.75. **Result: AUC 0.54 (held-out seed 0.59), NO-GO.** No other time point reaches 0.65. Both grips close the fingers to about 5 mm, because the rim is equally thin wherever it is held. After a slide-out the policy reopens the gripper in 63 of 66 episodes, with about 10 s left, but lifts the bowl again in only 6, so a drop is almost never recovered. **Next (Q10, g62, running):** whether a linear probe on the policy's own camera features can *see* the bad grip.

**Probe 8, can the camera see a bad grip? (Q10, g62).** A linear probe on the policy's own encoder features at the lift (PCA 32, logistic regression). Pre-set rule: mean held-out AUC ≥ 0.75 → test a re-grasp trigger. **Nominal result 0.81, but it is mostly recognising the scene:** the folds shared initial placements, and the still cell (near-duplicate episodes) scores 0.99. On moving bowls, the case that matters, it gets 0.61-0.72. Not acted on. Drops stay a training problem (Q11).

**Probe 9, delay or skill? (Q11, g63/g64).** Recipe, 3 seeds, scene seeds 1000-4000, random 10 cm/s, ≈ 410 episodes per arm, paired with g60:

| Execution | success | never lifted | vs. board setting |
|---|---:|---:|---:|
| board: delay 2, 8-step chunks | 56.0 | 23.4 | - |
| zero inference delay, 8-step chunks | 52.8 | 23.2 | −3.1 [−8.3, +2.1] |
| zero delay, replan every step (fully closed loop) | 53.5 | 26.4 | −2.4 [−8.6, +3.7] |
| still object, zero delay | 92.6 | | |

**Removing all latency changes nothing; motion still costs 40 points.** This corrects the earlier reading of probe 4 (late closes from plan age). The small policy is already fast enough, and the 10 cm/s failures are a skill gap: LIBERO's demonstrations never show a moving object being grasped. The lever is moving-object training data. A scripted expert with the true object state is in progress; so far it reaches 50% at 10 cm/s, below the policy, so it can't teach yet.

**Probe 10, the big model with zero latency (Q12, g67).** SmolVLA replanning every step with no delay, its own setting (still 74%, matching the cost study's 77%), against the recipe on the board: still +18.2 [+12.2, +24.6], 5 cm/s +26.1 [+17.9, +33.7], 10 cm/s +24.3 [+13.2, +35.5]. The small policy wins even when SmolVLA's latency is removed. (A first run with 50-step open-loop chunks, g65, handicapped SmolVLA and was discarded.)

**Probe 11, self-imitation round 3 at 5× scale (Q13, g66 → g68).** 3000 episodes collected with the recipe (1903 kept), 3 seeds: 10 cm/s **−6.2 [−11.7, −1.0]**, 5 cm/s **+6.3 [+3.0, +9.7]**, still −0.7. Not adopted: it trades speeds. At 10 cm/s, lifted-then-failed rises 20.6 → 28.5%. Q14 retrains without the 10 cm/s episodes.

**Probe 12, round 3 without the fastest episodes (Q14, g69): adopted.** Same 3000 recordings, keeping only episodes at ≤ 7.5 cm/s (1496 kept). 5 cm/s **+5.0 [+1.9, +8.2]** (all 3 seeds up), 10 cm/s −0.8 [−6.8, +5.2], still +0.3. The 10 cm/s successes were what hurt in Q13: imitating episodes that succeed 41% of the time teaches grips that drop. New head `si3v_x4dn3` (Pi file `x4dn3si3v_pi_full.pt`, same encoder and timing); LIBERO-Object unchanged (Q16, g71: 94.0 / 75.0 / 73.5 vs. 95.7 / 72.0 / 74.1, every cell within 3 points).

**Probe 13, how harsh is the simulated belt? (Q15, g70).** The belt sets the bowl's position every step until it is 3 cm up, so it keeps pushing a bowl that is already in the gripper: median 8.5 cm of belt travel between the close and the 3 cm lift at 10 cm/s. With the belt letting go as soon as the gripper closes near the bowl (`--grel 0.06`), the recipe scores 73.9 vs. 56.0 at 10 cm/s (+17.9 [+13.1, +22.7]) and 77.0 vs. 70.4 at 5 cm/s. That release comes at the close command, before the fingers have closed, so it is an upper bound for a real (friction) conveyor. **All moving-object numbers in this report are a lower bound;** about a third to a half of the 10 cm/s gap is the belt model, not the policy. Comparisons between policies are unaffected (same belt for all).

**Probe 14, a fourth self-imitation round (Q17, g66-style collection with `si3v` → g72).** Same recipe as round 3 (episodes ≤ 7.5 cm/s, 1265 kept): 5 cm/s +2.7 [+0.1, +5.4], 10 cm/s −3.5 [−9.1, +1.8], still +1.5 against `si3v`. Not adopted. The gains from imitating its own successes stop after one round at scale. Self-imitation is closed.

**Probe 15, does the belt rule change the ranking? (Q18, g73).** Under the release belt, ours (si3v) vs. SmolVLA at zero latency: 74.7 vs. 49.3 at 10 cm/s (+25.4 [+16.1, +35.4]), 77.4 vs. 49.7 at 5 cm/s (+27.7 [+17.5, +37.4]). On the standard belt: +23.6 and +31.0. Releasing a gripped bowl helps both policies about equally, so every comparison in this report holds under either belt rule.

**Probe 16, self-imitation with a grip-quality filter (Q19, g74 → g75).** 3000 new episodes with traces; kept every success ≤ 7.5 cm/s plus 10 cm/s successes whose grip at the lift sat on the rim (302 kept, 199 off-rim dropped). Against `si3v`: 10 cm/s −2.1 [−7.1, +2.9], 5 cm/s −1.3, still +2.2. Not adopted. With Q13/Q14/Q17 this closes the data route at 10 cm/s: the policy's own successes, filtered by speed or by grip, don't teach it 10 cm/s grasps.

**Probe 17, camera robustness of the adopted head (Q20, g76).** `si3v` vs. `si2`, 3 seeds: 2% noise +1.0 (still) / +2.7 (random 5); 1.5 px blur **−5.8** (still) / −3.0 (random 5), almost all from seed 0. So the extra self-imitation round did not cost noise robustness, but it cost some blur robustness on one seed. The Pi recommendation now carries a camera caveat until Q1 measures the real camera.

**Probe 18, learning from the true reward (Q21, Q23).** Evolution strategies on a 1060-weight residual diverged (step too large; not a test). Full REINFORCE fine-tuning of the flow head, with a trust region, at the board's delay: batch success rose from 0.50 to 0.64 in 3 iterations, then fell to 0.33 (half learning rate) or 0.26 (full). Both runs triggered the pre-set collapse rule, so RL is closed at this budget. The best early checkpoint, on held-out scenes (g80), is −3.7 at 10 cm/s (−1.5 to −2.7 elsewhere): the early rise was noise.

**Probe 19, a faster gripper (Q24, g78).** With the policy unchanged, a 4× / 2× faster gripper lowers 10 cm/s success by 6.3 / 4.7 points (still: +1.3). The prediction of the open-loop grasp model (Q22) fails as stated. The policy has learned to time its close command around the slow gripper. Q26 retrains for the fast gripper to test the physical claim.

**Probe 20, co-design: retrain for a faster gripper (Q26, g81 → g82).** 3000 episodes collected with a 4× gripper, one self-imitation round (1307 kept), 3 seeds, evaluated with the 4× gripper: 10 cm/s 48.9 vs. 55.2 for the normal gripper and current head (−6.3 [−11.6, −0.9]); 5 cm/s −4.1; still +1.2. Retraining adds nothing over just swapping the gripper (0.0). The open-loop-closing model (Q22) is rejected: closing time is not what limits 10 cm/s.

**Probe 21, the speed curve under the release belt (Q27, g83a/g83b + Q18).** Ours vs. SmolVLA at zero latency: 83 vs. 59 (2.5 cm/s), 79 vs. 51 (5), 72 vs. 48 (7.5), 75 vs. 49 (10): +23 to +28, all intervals above 0. With a belt that stops pushing a gripped bowl, our policy's loss from still to moving is 10-20 points and flat beyond 5 cm/s; the steep fall to 55% at 10 cm/s on the standard belt is mostly the belt model. ![belt curve](../figures/belt_curve.png)

**Probe 22, PPO done properly (Q28, Q28b; g84-g87).** Value baseline, clipped updates, potential-based shaping (hand-bowl distance and lift), exploration σ = 0.1, a fixed 40-episode probe every 3 iterations, 20 iterations at lr 1e-6 and 1e-5, from `si3v`. Best-probe checkpoints on the held-out scenes: +4.0 and +3.7 at 10 cm/s (intervals spanning 0). On fresh episodes: −6.0 and +0.2. **No improvement at 10 cm/s.** With self-imitation (four variants), RL (REINFORCE, ES, PPO) and the gripper co-design all null, the 10 cm/s limit is robust to every learning-side lever tried at this budget.

## 2b. Encoder sweep (hypothesis 1)

Every encoder gets the same head and recipe ([enc_sweep/train_enc.py](../enc_sweep/train_enc.py)). It's tested at delays of 1, 2 and 4 steps, so the latency Part 1 measures can be read off the curve.

| Encoder | Grid | Size vs. ResNet-50 | Features | Head | Simulated |
|---|---|---|---|---|---|
| `rn50sp` ResNet-50 | 7×7 | 1× | done | done | running |
| `rn50l3` ResNet-50 to layer 3 | 14×14 | smaller | done | done | running |
| `rn50s160` ResNet-50 at 160 px | 5×5 | about ½ compute | done | done | running |
| `rn50x4` CLIP ResNet-50x4 | 7×7 | about 2.5× | done | done | running |

**Result (2026-11-12, g11), random belt, success %, pooled over delays 1, 2 and 4 (n=150, ±8 points):**

![encoder sweep](../figures/enc_sweep.png)

| Encoder | chip ms/frame | still | 5 cm/s | 10 cm/s |
|---|---:|---:|---:|---:|
| `rn50x4` 7×7 | 57.2 | **84** | 61 | **34** |
| `rn50s160` 5×5 | 19.9 | 75 | **65** | **34** |
| `rn50sp` 7×7 (deployed) | 20.5 | 79 | 52 | 23 |
| `rn50l3` 14×14 | 8.9 | 57 | 52 | 21 |

What this shows:

1. **Delays of 1-4 steps (50-200 ms) cost almost nothing.** The 8-step action chunk covers the wait. Every encoder on the chip falls in this range (the slowest, `rn50x4`, needs about 135 ms per decision), so **on this board encoder latency does not decide hypothesis 1. Motion robustness does.** **Longer delays (g13), `rn50sp`, success %:**

| Delay | still | 5 cm/s | 10 cm/s |
|---|---:|---:|---:|
| 1-4 steps (≤ 200 ms) | 80 | 52 | 23 |
| 6 steps | 66 | 38 | 20 |
| 8 steps | 60 | 42 | 24 |
| 12 steps | **6** | **2** | **0** |

**The curve is a cliff, and its position doesn't depend on object speed**, which contradicts the prediction.

**First account tested: the plan runs out (g18).** Each plan covers 16 steps and the arm executes 8. If the cliff came from the plan running out after 16 − 8 = 8 steps, a 32-step plan should move it to about 24. It doesn't. The 32-step policy, still objects: 70 (delay 2) → 32 (delay 8) → 14 (delay 12) → 13 (delay 16). That is worse than the 16-step policy at delay 8 (60), slightly better at 12 (6). **NO-GO**: plan length isn't the cause.

**Second account: the new plan starts from a state it never saw. Confirmed so far (g19, partial).** While a new plan is computed, the arm keeps executing the old one. The fix needs no training: pin the first *d* actions of the new plan to the actions that will actually run during the delay, and let the flow model fill in the rest. This is the idea behind real-time chunking (Black et al., 2025, arXiv 2506.07339), in its simplest hard-pinning variant. Code: `--inpaint 1` in `rt_eval.py`.

| `rn50sp`, success % | still, plain | still, **pinned** | 5 cm/s, plain | 5 cm/s, **pinned** |
|---|---:|---:|---:|---:|
| delay 6 | 66 | **82** | 38 | **60** |
| delay 8 | 60 | **66** | 42 | 42 |
| delay 12 | 6 | 10 | 2 | 0* |
| delay 16 | 0 by construction: a 16-step plan that arrives 16 steps late has no action left to run | | | |

\* n=30. Delay 6 pooled over both speeds: 52 → 71 (p≈0.006). At delay 6, the pinned policy on a moving object (60) even beats the plain policy at delays of 1-4 (52).

**At the board's delays (g20), success %, n=50 per cell (±13):**

| delay | still, plain → pinned | 5 cm/s | 10 cm/s |
|---|---|---|---|
| 2 | 76 → 80 | 48 → 54 | 26 → 10 |
| 4 | 82 → 86 | 54 → 58 | 18 → 34 |
| pooled over delays 2 and 4 | 79 → 83 | 51 → 56 | 22 → 22 |

The 10 cm/s cells move in opposite directions (−16 at delay 2, +16 at delay 4) and cancel when pooled, so they are noise. At the board's delay pinning adds about +4-5 points (not significant). It matters at delay 6 (+16 to +22) and can't rescue delay 12.

![delay handling](../figures/delay.png)

**Delay 12: stop-and-think wins (g19, n=50).** In synchronous mode the arm holds still while the plan is computed: still 76%, 5 cm/s **44%**, against 6% and 2% when it keeps moving. Waiting 600 ms while the object drifts 3 cm costs only 8 points against the best short-delay result (52%). **So delay hurts through the arm's own motion, not the object's.** The new plan must start from the arm state it saw. The price is speed: successful episodes take about 290 steps instead of about 115.

**Pinning plus advantage-weighted self-imitation at delay 2 (same scenes):** still 90 / 5 cm/s 62 / 10 cm/s 32, vs. 90 / 60 / 38 without pinning. Pinning adds nothing on top. **NO-GO** at the board's delay.

**Rule:** keep executing the old plan up to a delay of about 4 steps (200 ms). Pin the committed actions at about 6. Stop and think beyond 8. Every NPU encoder is in the first regime, so on this board the encoder should be chosen for motion robustness, not latency.

What this means for the board: every NPU encoder (decision every ≤ 135 ms, delay ≤ 3) is far inside the safe zone. A CPU-only ResNet-50 (about 230 ms, delay 5) sits just before the cliff. SmolVLA (30 s) is far past it.
2. **Both the coarse 5×5 grid and the bigger model beat the deployed encoder on moving objects:** +13 points at 5 cm/s (p≈0.03) and +11 at 10 cm/s (p≈0.04). `rn50s160` gets there at the same chip time.
3. **`rn50l3` is 22 points worse on still objects because it fails at placing, not grasping.** On still objects it lifts the bowl in 96% of episodes, the most of any encoder, but 39% of episodes fail after the lift (11-16% for the others). Its failures concentrate in tasks 8 and 9 (1/10 and 2/10). A likely reason is that features from layer 3 see only a small patch each, while placing needs to locate a plate far from the gripper. On moving objects, grasping is the bottleneck, so it ties with `rn50sp`. **Idea:** combine fine layer-3 cells for grasping with one global layer-4 vector for placing. It would cost about 1 ms of chip time.

**Headline: encoder × self-imitation, 3 fine-tuning seeds each (g14, g22, g23), held-out scenes, success %:**

![recipe](../figures/recipe.png)

| Encoder | still | back-and-forth 5 | random 5 | random 10 |
|---|---:|---:|---:|---:|
| `rn50sp` before | 77 | 50 | 52 | 32 |
| `rn50sp` + self-imitation (seeds 0 / 1 / 2) | 93 / 93 / 90 | 61 / 62 / 60 | 67 / 64 / 72 | 32 / 40 / 38 |
| `rn50x4` before | 80 | 55 | 67 | 38 |
| `rn50x4` + self-imitation (seeds 0 / 1 / 2) | 94 / 92 / 96 | 69 / 69 / 67 | 74 / 69 / 73 | 44 / 36 / 41 |
| `rn50s160` + self-imitation (seed 0) | 82 | 59 | 66 | 38 |

- **Moving objects, pooled over 3 seeds × 3 cells:** `rn50x4` 60% vs. `rn50sp` 55% (+5, p≈0.03). `rn50x4` wins 8 of the 9 seed-by-cell pairs. The effect is real but modest: about half of what the single-seed run suggested (+9).
- **Seed spread** is up to 8 points per cell.
- **10 cm/s stays at 37-40%** for both encoders.
- Partial numbers from the easy early tasks once showed 93/91/80. They were inflated, so partials are now compared only on matching tasks.

**More high-speed data doesn't help either (g24).** 600 extra episodes at 7.5-10 cm/s gave 236 new successes, 2.4× the fast successes. `rn50x4` fine-tuned on all of them (2 seeds): 88 / 66 / 72 / 42 and 93 / 71 / 68 / 41. Without them: 94 / 68 / 72 / 40 (3-seed mean). **NO-GO.** 10 cm/s isn't limited by how many successes we have or how they are weighted.

**What does fail at 10 cm/s?** With `rn50x4` + self-imitation (3 seeds, 300 episodes), **78% of failures lift the object the full 3 cm and still fail** (82-83% at 5 cm/s and on still objects). Only 22% never lift it. So the grasp mostly happens; the episode is lost afterwards. Watching recorded 10 cm/s episodes next.

- **`rn50x4` plus advantage-weighted self-imitation (g21):** 94 / 71 / 69 / 41, vs. 94 / 69 / 74 / 44 unweighted. **Weighting doesn't help here**, even though `rn50x4` collected more 10 cm/s successes (45 vs. 31). The +16 seen with `rn50sp` may be partly luck. **Replication with a second fine-tuning seed (g22), `rn50sp`, random belt:**

| | 5 cm/s | 10 cm/s |
|---|---:|---:|
| unweighted, seed 0 / seed 1 | 67 / 64 | 32 / 40 |
| weighted, seed 0 / seed 1 | 64 / 67 | 48 / 34 |
| weighted, round 2 | 67 | 42 |

Pooled over both seeds at 10 cm/s: 36% unweighted vs. 41% weighted (n=200 each, not significant). **Advantage weighting: NO-GO.** The +16 was mostly seed luck. **The fine-tuning seed alone moves a cell by up to 8-14 points**, as much as most effects in this study. Single-seed comparisons above should be read with that in mind. **Running (g23):** the headline comparison (`rn50x4` vs. `rn50sp`, each plus self-imitation) with two more seeds each.

**Reading the result:** if hypothesis 1 holds, the best encoder at 10 cm/s is a smaller one than at 0 cm/s, once each encoder sits at its measured chip delay.

## 2c. Byte-budget distillation (new, 2026-11-13)

On the Hailo-8L, time per frame follows model bytes. So a small student (CLIP RN50 stem to layer 3 plus a 3-layer head, 9.5M parameters vs. 66M for `rn50x4`) learns to output `rn50x4`'s 7×7×64 features directly ([enc_sweep/distill_x4.py](../enc_sweep/distill_x4.py), 12 epochs on every 8th frame, 18 min). Feature cosine on held-out frames: 0.934, about the same as the chip's own 8-bit error (0.935).

**The `rn50x4` self-imitation head runs on the student's features unchanged**, success %, seed 0, belt-collision episodes excluded:

| Encoder (head) | still | back-and-forth 5 | random 5 | random 10 |
|---|---:|---:|---:|---:|
| `rn50sp` + self-imitation | 93 | 69 | 76 | 44 |
| `rn50x4` + self-imitation | 94 | 76 | 79 | 59 |
| **student `x4d`** (same head as `rn50x4`) | 93 | 77 | 74 | 58 |

The student keeps `rn50x4`'s gains in simulation.

**On the real chip (2026-11-13):** 21.2 MB HEF, **9.9 ms per frame** (prediction before measuring: about 10 ms), 8-bit output vs. float cosine **0.996** (the original `rn50sp`: 0.935).

| Encoder | chip ms/frame | Pi time per decision | success on moving objects |
|---|---:|---:|---:|
| `rn50sp` + self-imitation | 20.5 | 60 ms (measured) | 64% |
| `rn50x4` + self-imitation | 57.2 | ~141 ms (estimate) | 72% |
| **student + `rn50x4` head** | **9.9** | **44.6 ms measured** (p95 49.7) | **70%** |

![pareto](../figures/pareto.png)

**Measured end-to-end on the Pi (2026-11-13, `pi_x4d_e2e.py`, 4 flow steps, 1 thread):** NPU 16.8 ms for both frames, CPU head 27.4 ms, **total 44.6 ms (p95 49.7)**. A whole decision now fits inside one 50 ms control step. 1 thread is fastest; 2 and 4 threads take 67 and 65 ms.

**Real chip in the loop (g29):** the student runs on the Pi's Hailo-8L and the simulator on GS11 (SSH tunnel), 2 scene seeds, success %, belt-collision episodes excluded. Chip: still 95, 5 cm/s 73, 10 cm/s 54. Float: 93, 73, 58. **The 8-bit chip keeps the simulated success.**

**A second student, MobileNetV2 (g32):** same distillation target, MobileNetV2 backbone plus a 1×1 head (2.5M parameters). Feature cosine 0.925. On the chip: 8.0 MB, **5.4 ms per frame**, chip cosine 0.994. Plain MobileNetV2 (ImageNet) takes 4.8 ms. With the `rn50x4` self-imitation head (seed 0, belt-collision episodes excluded): **86 / 76 / 69 / 48**, vs. 93 / 77 / 74 / 58 for the ResNet student. Half the chip time, but 5-10 points lower on still objects and at 10 cm/s.

**Fair encoder comparison (g37): MobileNetV2 with its own self-imitation round** (600 episodes collected with MobileNetV2, seed 0, belt-collision episodes excluded): **84 / 69 / 71 / 45**, against 77 / 63 / 56 / 32 before. The ResNet student with the `rn50x4` head scores 93 / 77 / 74 / 58. **The student still leads by about 8 points on moving objects and 9 on still**, at 9.9 vs. 4.8 ms per frame. Seeds 1-2 for MobileNetV2 are running (g38).

**3 fine-tuning seeds per encoder** (g14, g23, g26-g27, g37-g38; belt-collision episodes excluded; success %, n≈700 moving episodes per row):

| Encoder + self-imitation | chip ms/frame | still | moving (pooled) |
|---|---:|---:|---:|
| `rn50x4` | 57.2 | 94 | **70.1** |
| ResNet student (`rn50x4` head) | 9.9 | 93 | 67.6 |
| `rn50sp` (deployed) | 20.5 | 92 | 66.7 |
| MobileNetV2 (own self-imitation) | 4.8 | 83 | 62.3 |

**The student matches the deployed encoder at half its chip time and is within 2.5 points of `rn50x4` at 1/6 of its chip time.** It beats MobileNetV2 by 5 points on moving objects (p≈0.04) and 10 on still.

**Pi in the loop, complete (80 runs, 2026-11-14):**

![pi in the loop](../figures/pi_loop.png)

8,221 decisions on the Pi: **median 35.5 ms, p99 46.0 ms**; Hailo 16.7 ms for 2 frames + CPU head 18.7 ms. Success matches simulation in every cell (98 / 73 / 77 / 61 vs. 94 / 75 / 75 / 63). **The simulated results transfer to the real board's timing.** Servers and tunnel were stopped afterwards.

**Whole policy on the Pi, inside the simulation loop (g39, running):** [rt_gate/pi_policy_server.py](../rt_gate/pi_policy_server.py) runs the encoder on the Hailo and the 2-step flow head in NumPy on the Pi's CPU. `rt_eval.py --policy pi --dauto 1` sends it the frames and state through an SSH tunnel, and **each plan arrives after the compute time the Pi actually measured** (50 ms per step). First episodes: board latency 16.8 ms (2 frames) + 17.7 ms (head) = **34.5 ms, delay 1 step every time**. Still object, 2/2 successes.

**Fewer flow steps (g28, seed 0, clean):** 4 steps 93 / 77 / 74 / 58; **2 steps 94 / 75 / 75 / 63**; 1 step 96 / 68 / 70 / 50. Two steps lose nothing. On the Pi, 2 steps take **37.1 ms per decision** (head 20 ms, p95 40.9). One step loses 5-8 points on moving objects.

**`rn50x4`'s success at 1/6 of its chip time, and faster than the deployed encoder.** Seed check, 3 heads, moving cells, collision episodes excluded: student 74 / 72 / 54 vs. `rn50x4` 75 / 78 / 53. On the Pi: `~/llm_cost/hefs/x4d.hef` with the unchanged head `x4si_pi.pt`.

## 2d. Second suite: LIBERO-Object (generality, 2026-11-13)

The policies were trained on all 40 LIBERO tasks, so they run on LIBERO-Object (10 grocery items into a basket) without retraining. Self-imitation data came from Spatial only. Success %, random belt, delay 2, seed 1000, n=50 (±14). No belt-collision episodes occurred here.

| Policy | still | 5 cm/s |
|---|---:|---:|
| `rn50sp` | 82 | 48 |
| `rn50sp` + self-imitation (Spatial data) | 88 | 42 |
| `rn50x4` | 82 | 48 |
| `rn50x4` + self-imitation (Spatial data) | 82 | 52 |
| ResNet student + `rn50x4` self-imitation head | **94** | **58** |

- **Motion costs 30-40 points on Object too.**
- **Self-imitation on Spatial does not carry over to Object** (48 → 42, within noise).
- Before self-imitation, `rn50x4`'s advantage doesn't show on Object.
**Self-imitation with Object data (g34)**, held-out Object scenes, 2 seeds, n=100, still / 5 / 10 cm/s: before 81 / 44 / 12, after **87 / 47 / 15**. Only +3 to +6, against +15 at 5 cm/s on Spatial. **The method's motion gain doesn't replicate on Object.**

**Why: the failures differ.** On Object, **95% of 5 cm/s failures never lift the item**, even though the gripper gets within 0.4 cm of it (Spatial: 40% never lift, gripper about 3 cm away). Suspected cause, a test artifact: the belt moves the item by setting its position directly every step. The item keeps sliding even when the gripper has closed on it, until it is lifted 3 cm, which a real conveyor wouldn't do. Small items (bottles, boxes) can't be held against that.

**Confirmed (g35): on Object most of the "motion cost" was the belt.** With `--grel 0.02` (the belt also lets go once the closing gripper is within 2 cm of the item), success %, n=100:

| Belt release | Object 5 cm/s | Object 10 cm/s | Spatial 5 cm/s |
|---|---:|---:|---:|
| lift 3 cm only (old) | 44 | 12 | 59 |
| **+ closing gripper within 2 cm (new)** | **65** | **57** | 62 |
| self-imitation, old belt | 47 | 15 | 76 |
| **self-imitation, new belt** | **75** | **63** | 74 |

- **Spatial is unaffected** (59 → 62, 76 → 74). Its bowl is lifted by the rim before the belt matters, so all Spatial results stand.
- **On Object the old belt pulled small items out of a closed gripper.** Under the fixed belt, motion costs 16-24 points on Object (81 → 65 → 57), similar to Spatial.
- **Self-imitation on Object, new belt: +10 at 5 cm/s, +6 at 10 cm/s.** About two thirds of the Spatial gain. A second fine-tuning seed is running (g36).
- **From now on, use `--grel 0.02` for all suites.**

**Encoders on Object with the fixed belt (g40)**, policies before self-imitation, 2 scene seeds, n=100 per cell, still / 5 / 10 cm/s:

| Encoder | chip ms/frame | still | 5 cm/s | 10 cm/s |
|---|---:|---:|---:|---:|
| `rn50sp` (deployed) | 20.5 | 81 | 65 | 57 |
| `rn50x4` (teacher) | 57.2 | 82 | 67 | 45 |
| MobileNetV2 | 4.8 | 88 | 68 | 64 |
| **ResNet student** | 9.9 | **97** | **75** | **67** |

**On a second suite the student is best at every speed:** +16 / +10 / +10 over the deployed encoder, and even ahead of its own teacher. **Probe (256 held-out frames):** how much the 7×7×64 features change, relative to their size, under small image changes:

| Encoder | 2 px shift | brightness +10% | pixel noise 2% |
|---|---:|---:|---:|
| `rn50x4` (teacher) | 0.34 | 0.12 | 0.53 |
| **student** | **0.18** | **0.05** | 0.69 |
| `rn50sp` | 0.32 | 0.12 | 0.58 |

The student's features change about half as much under small shifts and lighting changes. That fits it generalizing better to Object's varied scenes, though it is more sensitive to pixel noise, which the simulator doesn't have. This is supporting evidence, not proof.

**Camera-noise test (g41): the student is fragile.** Gaussian pixel noise added to every camera frame (`rt_eval.py --pnoise`), success %, 2 scene seeds, belt-collision episodes excluded:

| Encoder + self-imitation | still: clean / 2% / 5% | random 5 cm/s: clean / 2% / 5% |
|---|---|---|
| `rn50x4` (teacher) | 94 / 85 / 63 | 79 / 66 / 52 |
| `rn50sp` | 93 / 79 / 52 | 76 / 67 / 62* |
| **student** | 93 / **62** / **12** | 74 / **52** / **11** |

\* n=55, still running.

The probe predicted this (noise sensitivity 0.69 vs. 0.53). On a real camera the student as trained would likely lose most of its advantage. **Fix running:** denoising distillation, where the student sees noisy frames (std up to 6%) and still has to output the teacher's features for the clean frame (`DISTILL_NOISE=0.06 python distill_x4.py ...`). 

**Denoising distillation result (g42)**, same head, success %:

| Student | still: clean / 2% / 5% | random 5 cm/s: clean / 2% / 5% | back-and-forth 5 / random 10 (clean) |
|---|---|---|---|
| plain student | 93 / 62 / 12 | 74 / 52 / 11 | 77 / 58 |
| **denoising student (noise up to 6%)** | 86 / **89** / **86** | 70 / **76** / **77** | 68 / 46 |
| teacher `rn50x4` | 94 / 85 / 63 | 79 / 66 / 52 | 76 / 59 |

**It is now the most noise-robust encoder, ahead of its teacher at 5% noise (86 vs. 63 still, 77 vs. 52 at 5 cm/s).** The cost is 4-12 points on clean frames. **Milder version, noise up to 3% (g43):** clean 89 / 65 / 76 / 52; 2% noise 86 (still) and 75 (random 5 cm/s); 5% noise 89 and 74. It is just as robust as the 6% version and slightly better clean, so **noise up to 3% becomes the default.**

**On the chip:** the 6% student compiles to 21.7 MB, **10.1 ms per frame**, chip-vs-float cosine **0.998**, the most faithful 8-bit conversion of any encoder so far. The 3% student is compiling (same architecture).

**Running (g44):** a self-imitation round for the denoising student itself. It collects 600 episodes with its own features and fine-tunes the head; the demonstrations use the teacher's features (`--demo_feat rn50x4`). The aim is to win back the clean-frame loss (back-and-forth 5 cm/s 77 → 65).

**Result (g44): the denoising student with its own self-imitation round is the final recipe.**

| Encoder + head | clean: still / back-and-forth 5 / random 5 / random 10 | 2% noise: still / random 5 |
|---|---|---|
| plain student | 93 / 77 / 74 / 58 | 62 / 52 |
| denoising student, teacher's head | 89 / 65 / 76 / 52 | 86 / 75 |
| **denoising student, own self-imitation** | **93 / 75 / 76 / 63** | **90 / 74** |
| teacher `rn50x4` | 94 / 76 / 79 / 59 | 85 / 66 |

Clean, it matches the plain student and the teacher. Under 2% camera noise it beats the teacher by 5 and 8 points. **On the chip: 19.9 MB, 9.6 ms per frame, chip cosine 0.998.** Pi files: `x4dn3.hef` + `x4dn3_pi_full.pt`. **Seed check (g46): 3 self-imitation seeds for the final recipe**, success %, pooled (per-seed spread ≤ 6 points):

![final recipe](../figures/final.png)

| | clean: still / back-and-forth 5 / random 5 / random 10 | 2% noise: still / random 5 |
|---|---|---|
| **final recipe (3 seeds)** | **92 / 73 / 76 / 61** | **89 / 73** |
| teacher `rn50x4` (3 seeds clean, 1 noisy) | 94 / 75 / 79 / 53 | 85 / 66 |

Within 2-3 points of the teacher on clean frames (+8 at 10 cm/s), ahead under camera noise, at 1/6 of its chip time.

**Final recipe on the Pi in the loop (g45, complete):** 40 runs, scene seed 1000, success %:

| | still clean | random 5 cm/s clean | still 2% noise | random 5 cm/s 2% noise |
|---|---:|---:|---:|---:|
| policy on the Pi | 98 | 81 | 92 | 83 |
| same policy, simulated | 92 | 79 | 90 | 79 |

3,263+ decisions: **median 34.4 ms, p99 45.1 ms** (Hailo 15.7 ms for 2 frames + CPU head 18.5 ms). Pi servers and tunnel stopped afterwards.

## 2g. Camera effects beyond noise (g48)

`rt_eval.py --pblur` (Gaussian blur, px) and `--pbright` (gain); 2 scene seeds; success % still / random 5 cm/s:

| Policy | clean | blur 1.5 px | darker ×0.7 | brighter ×1.3 |
|---|---|---|---|---|
| final recipe (noise-trained student) | 93 / 76 | **71 / 60** | 92 / 70 | 87 / 72 |
| teacher `rn50x4` | 94 / 79 | 37 / 33 | 91 / 74 | 96 / 76 |
| deployed `rn50sp` | 93 / 76 | 29 / 26 | 84 / 60 | 77 / 64 |

**Blur is the biggest risk for every encoder**, and a real one on a moving belt (motion blur). The noise-trained student keeps 71 / 60 while the teacher and the deployed encoder collapse to about 30. Brightness changes cost 0-10 points. **Blur + noise distillation (g49)**, `rn50x4` head, still / random 5 cm/s:

| Student | clean (still / back-and-forth 5 / random 5 / random 10) | blur 1.5 px | noise 2% |
|---|---|---|---|
| noise-trained (`x4dn3`) | 89 / 65 / 76 / 52 | 74 / 55 | 86 / 75 |
| **blur + noise trained (`x4dnb3`)** | 84 / 66 / 72 / 54 | **85 / 71** | 85 / 70 |

Under blur it barely moves from its clean numbers, at a cost of about 4-5 points clean on still and random 5 cm/s. **With its own self-imitation round (g50, seed 0)** vs. the current final recipe:

| Recipe | clean (still / back-and-forth 5 / random 5 / random 10) | blur 1.5 px | noise 2% |
|---|---|---|---|
| noise-trained + own self-imitation (current) | 93 / 75 / 76 / 63 | 71 / 60 | 90 / 74 |
| **blur + noise trained + own self-imitation** | 90 / 75 / 75 / 50 | **86 / 76** | 87 / 76 |

Blur no longer hurts (+15 / +16). Clean and noisy numbers stay within 3 points, except 10 cm/s (−13, one seed, n=68). On the chip: 21.2 MB, **9.8 ms per frame**, cosine 0.998. **3 seeds (g51), pooled:** clean 90 / 73 / 74 / 53 vs. 92 / 73 / 76 / 61 for the current recipe. Blur: **88 / 74** vs. 71 / 60 (z = +3.9, +2.4). Noise 2%: 91 / 74 vs. 89 / 73. The only loss is 10 cm/s on clean frames (−8, z = −1.5, not significant), a bit more than the 5-point margin I had set.

**Recommendation for the real camera:** use the blur + noise recipe (`x4dnb3.hef` + `x4dnb3_pi_full.pt`, on the Pi). Motion blur on a moving belt is certain; a clean 10 cm/s frame is not. The noise-only recipe (`x4dn3`) stays the best on clean simulated frames.

## 2h. Blur-trained student on LIBERO-Object (g52, g53)

LIBERO-Object (fixed belt, 2 scene seeds, still / 5 / 10 cm/s):

| Encoder + head | Object success |
|---|---|
| plain student `x4d`, base head (all 40 tasks) | **97 / 75 / 67** |
| teacher `rn50x4`, base head | 82 / 67 / 45 |
| teacher `rn50x4`, Spatial self-imitation head | 82 / 59 / 62 |
| **blur + noise student `x4dnb3`, base head** | **30 / 18 / 12** |
| blur + noise student, Spatial self-imitation head (final) | 31 / 17 / 18 |
| same + one round of Object self-imitation | 49 / 32 / 28 |

**Correction of my first reading:** the drop comes from the **encoder**, not from self-imitation. The teacher's Spatial-tuned head works fine on Object (82 / 59 / 62). The blur + noise student fails on Object even with the base head (30 / 18 / 12). **Likely cause:** blur training makes the student ignore fine detail. Object tasks need it, because the policy must tell apart the ketchup, the BBQ sauce and the other items. Spatial tasks don't, because every target is the same black bowl. **Noise-only student with the base head on Object (g54): 93 / 78 / 69**, the same as the plain student. **Noise training keeps object identity; blur training (σ up to 2.5 px) destroys it.** So the noise-only student (`x4dn3`) stays the board recipe. The blur + noise student is withdrawn. **Milder blur in training (g55, σ up to 1 px + noise up to 3%, `x4dnb1`), one seed:**

| Student | Object, base head (still / 5 / 10) | Spatial clean (still / random 5) | Spatial blur 1.5 px |
|---|---|---|---|
| noise-only `x4dn3` (recipe) | 93 / 78 / 69 | 89 / 76 | 74 / 55 |
| **mild blur `x4dnb1`** | **90 / 80 / 66** | **92 / 72** | **91 / 70** |
| strong blur `x4dnb3` | 30 / 18 / 12 | 84 / 72 | 85 / 71 |

Mild blur keeps object identity, matches on clean frames, and is as robust to blur as the strong version. **Candidate to replace the recipe**, pending its own self-imitation round, 3 seeds and a chip compile; not adopted yet.

**Decision rule, fixed before the confirming batch (2026-11-15 23:53 UTC, g56).** Mild-blur student + its own self-imitation round, 3 seeds, pooled, compared with the current recipe (noise-only, 3 seeds). **Adopt only if all hold:**
1. clean Spatial, every cell: no more than 3 points below the recipe;
2. 1.5 px blur, still and random 5 cm/s: at least 10 points above the recipe;
3. 2% noise: no more than 3 points below;
4. on the chip: 12 ms per frame or less, cosine ≥ 0.99.

Otherwise keep the noise-only recipe. No partial numbers are reported before the batch ends.

**Result (g56, 2026-11-16 02:34 UTC): not adopted. The noise-only recipe stays.** Mild-blur student with its own self-imitation, 3 seeds pooled, belt-collision episodes excluded, success %:

| Cell | mild blur `x4dnb1` (3 seeds) | recipe `x4dn3` | diff | rule | pass? |
|---|---|---|---:|---|---|
| clean, still | 93 (92 / 93 / 93) | 92 | +0.7 | ≥ −3 | yes |
| clean, 5 cm/s back-and-forth | 71 | 73 | −1.4 | ≥ −3 | yes |
| clean, 5 cm/s random | 75 | 76 | −1.5 | ≥ −3 | yes |
| clean, 10 cm/s random | 56 (60 / 55 / 52) | 61 (63 / 62 / 57) | **−5.0** | ≥ −3 | **no** |
| 2% noise, still / 5 random | 91 / 75 | 89 / 73 | +2.0 / +1.5 | ≥ −3 | yes |
| blur 1.5 px, still | 88 | 71 | **+16.6** | ≥ +10 | yes |
| blur 1.5 px, 5 cm/s random | 69 | 60 | **+9.0** | ≥ +10 | **no** |

Two checks fail, both narrowly, so the chip check was not run. Bootstrap 95% intervals (over task files) show the two failures are within noise: 10 cm/s clean −14 to +5; blur at 5 cm/s −4 to +23. The blur gain on still objects is clear (+6 to +28). **Reading:** the mild-blur student buys real robustness to blur on still objects, at a possible small cost on fast objects. The batch cannot tell whether that cost is real. The blur reference is one recipe seed (n≈90); the other cells are 3 vs. 3 seeds. **Decision as pre-registered: keep `x4dn3`.** If a camera on the real robot turns out blurry (slow shutter, out of focus), `x4dnb1` is the tested fallback: `~/llm_cost/hefs/x4dnb1.hef` once copied, head `si2_x4dnb1_s0.pt`.

**Follow-up with more episodes (g57, 2026-11-17 10:01 UTC; rule fixed in QUEUE.md Q3 before launch): still not adopted.** The noise-only recipe now has 3 seeds under blur, and both models got 2 more scene seeds on the two cells that failed. Pooled, 3 seeds per model:

| Cell | `x4dnb1` | `x4dn3` | diff (95% interval) | rule | pass? |
|---|---|---|---|---|---|
| clean, random 10 cm/s (n≈420) | 49 | 53 | **−3.9** (−11 to +3) | ≥ −3 | **no** |
| blur 1.5 px, random 5 cm/s (n≈535) | 70 | 57 | **+13.1** (+7 to +19) | ≥ +10 | yes |
| blur 1.5 px, still (n=299, 3 vs. 3 seeds) | 88 | 68 | **+19.7** (+12 to +28) | ≥ +10 | yes |

The new scene seeds alone replicate both: clean 10 cm/s −2.8, blur 5 cm/s +12.9. **Reading:** the blur gain is now firm (+13 to +20, intervals clear of zero). The cost on fast clean objects is small and uncertain (about −4). Which student is better depends on the real camera, so **the choice moves to Q1 (measure the camera)**: blur σ ≥ 1 px → `x4dnb1`; sharp camera → `x4dn3`. Until then the board keeps `x4dn3`, as the rule says.

## 2f. Energy per decision on the Pi (2026-11-15)

Pi SoC power read from the PMIC (`vcgencmd pmic_read_adc`, sum of current × voltage over the rails) while the full policy loop runs (`pi_x4d_e2e.py`, 4 flow steps, 1 thread). **The Hailo card is not on these rails**, so this is CPU/SoC energy only. Idle: 1.93 W.

| Encoder on the chip | ms per decision | SoC power | **SoC energy per decision** | above idle |
|---|---:|---:|---:|---:|
| `rn50x4` (teacher) | 137.9 | 5.35 W | 0.74 J | 0.47 J |
| `rn50sp` (deployed) | 73.3 | 6.65 W | 0.49 J | 0.35 J |
| MobileNetV2 | 41.7 | 7.67 W | 0.32 J | 0.24 J |
| **final student (`x4dn3`)** | **42.3** | 7.29 W | **0.31 J** | **0.23 J** |

The final student uses about 37% less SoC energy per decision than the deployed encoder and 58% less than its teacher. The CPU draws more power while it waits less, but finishes much sooner. Head time here (26-34 ms) is higher than in earlier runs (18-27 ms); the Pi's CPU clock governor is `ondemand`, so expect ±30% run to run.

## 2e. Speed sweep at the two latencies (g47)

![speed](../figures/speed.png)

SmolVLA at its real Pi latency (30 s, holding still while thinking) vs. our final recipe. SmolVLA falls 44 → 34 → 14 → 2% over 0 → 1 → 2.5 → 5 cm/s (n=50 each). Ours: 92 → 98 → 86 → 79 → 62% up to 10 cm/s. SmolVLA's still-object 44% (vs. about 70% with instant inference) comes from its 50-step open-loop chunks: 78% of its failures lift the bowl and then fail to place it. Holding still keeps the plans consistent but makes the robot replan rarely.

## Commands

```bash
# one real-time episode set (see rt_gate/rt_eval.py header for every flag)
rt_run.sh --policy sp --E 8 --d 2 --mode async --nfe 4 --rel 0.03 --belt rand --v 5 --task 0 --eps 5 --dev cuda:0 --out x.json
# record episodes for self-imitation, then fine-tune
rt_run.sh ... --vset 0,2.5,5,7.5,10 --rec c.npz --out c.json
python rt_gate/selfimit.py --recs '/SSD/dl_imp_vla/si/r1/*.npz' --out si_r1.pt     # --all 1: control; --vsel still|moving; --adv 1: advantage-weighted
# summarise a results folder
python3 rt_gate/summ.py /SSD/dl_imp_vla/rt/g9
```
