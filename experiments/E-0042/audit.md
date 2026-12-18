audit: pass

# Audit E-0042 (view swap, 45 cells x 2 initial states x 4 arms): independent recomputation from the raw logs

**The locked verdicts stand: OPEN on the 30 Background and Sensor cells, BOTH on all 45, so no common action.**
Two points change how the result may be read:
- The "clean" arm CC is not the untagged clean condition behind the expected gap. It keeps the perturbed cell's instruction tag ("table 24", "noise 39"), which was never tested for this head.
- The image probe passes in Sensor too, where swapping the picture changes nothing. It does not show that the picture matters for success.

Own code and bootstrap seed. Items marked (post hoc) were not registered and carry no verdict.

## 1. Recomputation
Points; 95% bootstrap over cells, stratified by family, 100k draws.

| cells | PP / PC / CP / CC % | I (near picture) | S (far picture) | I - S | CC - PP | rule |
|---|---|---|---|---|---|---|
| 30 | 63.3 / 66.7 / 63.3 / 75.0 | +7.5 [-1.7, +16.7] | +4.2 [-5.0, +13.3] | +3.3 [-6.7, +15.0] | +11.7 [-3.3, +26.7] | OPEN |
| 45 | 52.2 / 66.7 / 57.8 / 78.9 | +17.8 [+8.9, +26.7] | +8.9 [+1.7, +16.7] | +8.9 [-2.2, +20.0] | +26.7 [+14.4, +38.9] | BOTH |
| Background | 56.7 / 66.7 / 60.0 / 80.0 | +15.0 [+1.7, +28.3] | +8.3 [-5.0, +23.3] | +6.7 [-10.0, +26.7] | +23.3 [+3.3, +43.3] | not registered |
| Sensor | 70.0 / 66.7 / 66.7 / 70.0 | 0.0 [-11.7, +11.7] | 0.0 [-11.7, +11.7] | 0.0 [-13.3, +13.3] | 0.0 [-20.0, +20.0] | not registered |
| Camera | 30.0 / 66.7 / 46.7 / 86.7 | +38.3 [+20.0, +56.7] | +18.3 [+5.0, +31.7] | +20.0 [-6.7, +43.3] | +56.7 [+36.7, +76.7] | descriptive |

- All point estimates match the report. Two interval ends differ by one step of the discrete bootstrap (30-cell I - S lower end -8.3 there; Sensor CC - PP lower end -23.3 there). No verdict depends on them.
- **Rule order is right:** BOTH, IMAGE, STATE, else OPEN. On the 30 cells rule_resolved = 0 and rule_nogap = 0 (upper bound 26.7, not below 10). Neither win nor kill is met, and item (6) does not apply.
- **OPEN is not "no effect".** The 30 cells still allow a gap of up to 27 points.
- **The far-picture half of BOTH is thin:** dropping one cell of the 45 brings the lower bound of S to 0.
- I - S includes 0 everywhere, so nothing shows that the near picture matters more than the far one.
- Resampling the 10 tasks instead of cells (post hoc) leaves the 45-cell signs unchanged: I [+7.6, +29.6], S [+3.4, +14.4].

## 2. Integrity
| check | result |
|---|---|
| Episodes | 360 of 360, one per cell, initial state and arm; seeds 5000 and 5001; one setting throughout; success equals the logged final goal state in all |
| Start states over arms | identical in 90 of 90 units; initial state 0 also equals the stored runs (hand within 0.005 cm) |
| Pairs identical until their views differ (state and commands) | 540 of 540, all six arm pairs |
| Lock before data | lock 12:04:06, commit 12:04:21, launch 12:04:25, first episode 12:05:58 |
| Launched code = committed code | launch hash 68c10fba943e7234 reproduced from the current files; code/ unchanged since the lock commit. The hash leaves out analyze.py and probe.py; git covers them |
| Fix-checked document | removing item (6) and its note line gives exactly the fix-checked hash 0f820423 |
| Re-run of the committed analyzer | stage.json identical byte for byte |

**The analyzer fix (11:47) came before the fix check and the lock.** The version before it was not kept, so I could not compare the two. The locked version matches the registered definitions: my code gives the same effects, and the same missed grasps and releases in 360 of 360 episodes.

## 3. Why 11.7 and not 34 points
Expected on the 30 cells: 89.4 (clean rate per task, 6 initial states) - 55.6 (three stored runs) = 33.9. Seen: 75.0 - 63.3 = 11.7. Shortfall 22.2 points:

| source | points | reading |
|---|---|---|
| CC below the clean rate | 14.4 [2.2, 27.2] | the larger part |
| - of this, two-moka-pots task (5 of the 30 cells) | 10.6 | CC solves 2 of 10, the clean run 5 of 6 |
| - of this, the other 25 cells | 3.9 | not distinguishable from 0 |
| PP above the stored runs | 7.8 [-6.1, +21.7] | not distinguishable from 0 |

**PP against the stored runs of the same cells**

| cells | E-0032 base | g301 | g311 (board) | PP, initial state 0 | PP, both |
|---|---|---|---|---|---|
| 30 | 53.3 | 56.7 | 56.7 | 63.3 | 63.3 |
| Background | 46.7 | 40.0 | 46.7 | 53.3 | 56.7 |
| Sensor | 60.0 | 73.3 | 66.7 | 73.3 | 70.0 |
| Camera | 33.3 | 33.3 | 40.0 | 33.3 | 30.0 |

**The candidate reasons**
- **Choice of cells:** a family-level effect only. All 15 sampled cells of each family were kept, but the families were picked because they looked bad in these same runs. The stored runs are also not three independent draws: base and g301 differ on 3 of 45 cells, PP differs from each on 10-11. Background cells that failed all three now give 5 of 14 in PP. Some regression to the mean is likely; its size is not resolved.
- **Forced decisions:** no sign of a large effect on PP. On the 14 smoke cells PP solves 8 with them and 7 without, but the noise stream changed too. Their effect on CC was not measured.
- **Second initial state:** it does not shrink the gap. CC - PP is +3.3 on state 0 and +20.0 on state 1 (30 cells). The clean run also fails two moka pots at state 0, so the 6-state clean rate overstates what state 0 can reach.
- **Instruction tag kept in CC: the leading untested reason.**
  - CC episodes of the same task and initial state start from the same state with the same noise and the clean scene; only the tag differs (174 pairs; stored step-0 pictures identical in all 18 pairs that have one). The outcome still differs in 29 of 174.
  - The tag alone moves the hand by 1.2 cm at step 40 (median). The picture swap moves it by 2.1-2.9 cm (post hoc).
  - Cells 1492 and 1519 are the same clean scene, "noise 10" against "noise 39": CC solves 2 of 2 and 0 of 2. Cell 1519 with its foggy picture is solved 2 of 2; the smoke run repeats this (PP 2 of 2, CC 0 of 2).
  - The head was trained on perturbed rollouts with their exact tags. CC therefore pairs a tag with a picture it normally does not come with.
  - An earlier head lost 13.1 points [8.1, 17.8] to tags (docs/QUEUE.md, P-BENCH-IC; LIBERO-10 part +14.4 [5.6, 23.3]). On the 30 cells here it solved 5 without and 4 with tags, near its floor. Its size for this head is unknown.
  - These pairs compare one tag with another. They show sensitivity, not the cost of having a tag.

**Sensor, no gap: it fits the earlier failures.** Three Sensor cells were lost to pi0.5:
- 1879 is two moka pots and fails in all four arms.
- 1707 is now solved 2 of 2 in PP.
- 1788 fails in PP, PC and CP, and once in two in CC.

The earlier Sensor gap was thus largely one hard task plus run-to-run variation. CC itself fails 9 of 30, 4 of them on two moka pots. The interval (+-20) excludes the expected 23 points only narrowly.

## 4. Camera (descriptive)
**Supported: in these 15 cells the moved viewpoint causes most failures.** Same start and noise; the clean third-person picture raises success from 9 to 26 of 30. The wrist picture does not change in this family.

- **Cells:** 11 gain, 4 unchanged, 0 lose. The 4 are 736, 800 and 1090 (already solved) and 1047 (two moka pots, never solved). Both initial states agree (+53, +60). Sign-flip p = 0.001.
- **Both pictures matter:**

| swap | points | cells up / down |
|---|---|---|
| near picture, far perturbed (PC - PP) | +36.7 [+16.7, +56.7] | 8 / 0 |
| near picture, far clean (CC - CP) | +40.0 [+16.7, +63.3] | 8 / 1 |
| far picture, near perturbed (CP - PP) | +16.7 [-3.3, +36.7] | 6 / 2 |
| far picture, near clean (CC - PC) | +20.0 [+6.7, +36.7] | 5 / 0 |

- **Tasks (PP -> CC):** soup + cheese 1 -> 6 of 6, book 0 -> 4 of 4, mug + pudding 0 -> 2 of 4, stove + pot 2 -> 4 of 4, soup + tomato 0 -> 2 of 2, bowl in drawer 4 -> 6 of 6, mug in microwave 2 -> 2 of 2, two pots 0 -> 0 of 2. No task carries it alone.
- **Camera changes (first, third, and last two numbers of the tag):**

| change | cells | PP | CC |
|---|---|---|---|
| first number only | 800, 817, 827, 950, 1012, 1047, 1090 | 7 of 14 | 11 of 14 |
| third number only (123, 152, 174) | 736, 877, 971 | 2 of 6 | 6 of 6 |
| last two numbers | 685, 744, 934, 982 | 0 of 8 | 7 of 8 |
| first and second (298, 15) | 920 | 0 of 2 | 2 of 2 |

  Change and task are confounded; this is a pattern to test, not a ranking.
- **Grasp agrees, placement offset does not add evidence:**

| Camera | PP | PC | CP | CC |
|---|---|---|---|---|
| first closing holds an object, of 30 | 12 | 19 | 14 | 24 |
| episodes with an empty close | 11 | 5 | 15 | 2 |
| an object was ever lifted, of 30 | 17 | 26 | 20 | 30 |
| first release on target | 10 of 15 | 15 of 20 | 16 of 19 | 21 of 22 |
| median offset, cm (8-10 releases) | 1.3 | 1.0 | 2.3 | 2.2 |

  The gain is mainly in grasping. Offset exists for few releases and its median does not fall, while the broader "release on target" improves.

## 5. Background
**Worth a hypothesis, not a finding.**
- One of three families read after the fact, with two effects each. An exact sign-flip test gives p = 0.09 for I and for CC - PP, before any correction for that choice.
- 6 cells gain, 1 loses, 8 are unchanged. Cells 42 and 99 give 2.0 of the net 3.5 cells.
- Leaving out one cell removes the lower bound above 0 in 7 of 15 cases for I and 6 of 15 for CC - PP.
- In its favour: both initial states agree (+20, +27), and the first release is off target in 8 of 24 in PP against 2 of 24 in CC.
- S is not resolved, so near against far is open.

## 6. Image probe
**Supported as registered; too small, and not specific enough, to explain 3 cm errors.**
- Excess 0.23 cm [0.19, 0.27] over a noise distance of 0.46 cm: 8% of the 3 cm limit. Only 1.6% of entries exceed 1 cm, none 3 cm.
- The excess understates a steady shift. If shift and noise add in squares, the shift is about 0.6 cm per plan (my estimate), still a fifth of the limit. With the fitted scale (1.07 instead of 1.27 cm per unit) all values are 16% smaller.
- It is taken at entry, 8 cm away, not at the release. A median of 6 decisions follow before the first close, so small shifts can add up: the real P and C paths are 1.0 cm (Background) and 1.3 cm (Sensor) apart after 32 steps, 10% of them 1.8 and 3.8 cm or more.
- **It does not track success:** Sensor has the larger excess (0.26) and no gap, Background the smaller (0.20) and a gap of 23. Over the 30 cells its rank correlation with I is 0.04.
- The probe shows that the picture changes the plan. It does not license an action.

## 7. Claims
**May be claimed**
- On the 30 appearance cells the test did not separate the near picture from the arrival state, nor show a picture effect at all (+11.7 [-3.3, +26.7]).
- On the 15 Camera cells a moved third-person viewpoint causes most of this head's failures, through both the far and the near picture, mainly by spoiling the grasp (simulation, tagged instruction, descriptive).
- The 45-cell BOTH comes from Camera.

**May not be claimed**
- That appearance changes do not matter, or that Sensor robustness is shown (+-20 points).
- That Background failures are caused by the picture, or that the near picture matters more than the far one.
- That BOTH holds for appearance, that S means missing training states (coverage probe not run), or that training picture invariance would help.
- That CC is this head's clean performance, or that the full gap to pi0.5 was tested: pi0.5 was not run here, and Language, Robot and Object cells are outside.

**Which explanation of the gap to pi0.5 survives**
- *One picture-driven cause for all perturbed scenes*, the leading account: not supported. Sensor shows nothing, Background is unresolved.
- *Viewpoint sensitivity*: survives for Camera, but explains little of the gap to pi0.5, which itself solves only 8 of these 15 cells (head 5-6).
- *Arrival states outside the training data*: neither supported nor ruled out.
- *A mix of causes* survives best: viewpoint (Camera), possibly texture (Background), one task hard for the head under any picture (two moka pots, CC 2 of 12), run-to-run variation, and **sensitivity to the instruction tag**. The last is the only one with a direct sign in these data that has not been tested for this head. Against it: the head does well on Light cells, which carry tags too.

**Cheapest next test (not run): remove the tag.**
- Same runner, seeds and forced decisions, plain training instruction, arms PP and CC. CC without a tag depends only on task and initial state, so it needs 20 episodes; PP needs 90.
- Compare with the stored tagged PP and CC: 110 episodes, about 0.6 GPU-h at this run's rate.
- If the tag matters, CC returns to about 92% and PP rises as well. If not, both stay, and two moka pots and Background textures are the next targets.
- No stored run of this head without tags on these cells was found in the result folders (/SSD/dl_imp_vla/rt).

## Limits of this audit
Read only: no simulation, no GPU. The picture checks and the image probe were not re-run; its numbers were re-read from probe_image.jsonl. Sections 3 to 6 beyond the registered quantities are post hoc.
