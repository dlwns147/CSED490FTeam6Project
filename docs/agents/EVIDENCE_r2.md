# Evidence excerpts for round 2 (verbatim from docs/QUEUE.md and docs/CLAIMS.md)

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

---
[2026-11-29 04:12 UTC] **P-SWAP complete (g265 done). LIBERO-10:**
- **(a) official LIBERO-PRO swap (50 episodes): sw 0 vs. d3 0 → NOT SUPPORTED** (Object: 0 vs. 2, also ✗).
- **(b) no harm at 10 cm/s (400 episodes): sw 68.2 vs. d3 65.2, +3.0 [−2.5, +8.7] → SUPPORTED.**
- **In-harness swap:** 20 vs. 17, +3 [−2, +8], n.s.
- **(c) identity at the first close** (hand nearer the moved target than the swapped-in object; a two-way split of the traces, coarser than the 02:30 nearest-object count):
  - LIBERO-10: sw 35 / 100 on target vs. d3 29 / 100;
  - Object: 7 vs. 0 (the 02:30 nearest-object count was 3 vs. 0).
- **Beyond success, LIBERO-10 in-harness swap:** sw cuts never-closing from 79 to 61 of 100. Most of that becomes failed lifts (3 → 12), not successes. The swap data makes the hand commit to *an* object more often, but not to the right one.
- **P-SWAP overall:** ✗ on the primary rule on both suites; ✓ no harm on both (Object strict ✗ at −5.0 exactly). The teacher-ceiling reading stands, and P-GND tests a non-teacher signal.

---
[2026-11-30 04:53 UTC] **P-BOARDGAP arm T (board-like delays in sim, 8 cm, 100 episodes each):**
- **hyb_T 61** (sim fixed-delay 57; board 46); **lr_T 60** (sim 59; board 66).
- **(a) "timing explains the gap" required hyb_T ≤ 49 → NOT SUPPORTED.** With the board's delay distribution the hybrid scores 61, still +15 [+5, +26] above its board result.
- **Failure profile unchanged by timing:** hyb_T failed lifts 13 (board 21).
- **So the board's shorter, variable delays do not cause the mixed heads' layout loss.** The remaining candidate is the encoder numerics (int8 HEF features), arm N.
- Arm N starts after Q-Pi31, when the Pi's NPU is free; its jobs are pre-registered here (hyb and lr, 8 cm, `--npu 1`, fixed delay 2).

---
[2026-11-30 10:44 UTC] **P-BOARDGAP arm N verdict (real Hailo HEF features in the sim loop, fixed delay 2, 8 cm, 100 episodes each):**
- **hyb_N 48** (float sim 57, −9 [−18, −1]; board 46, +2 [−7, +11]); **lr_N 63** (float sim 59, +4 [−7, +14]; board 66, −3 [−14, +7]).
- **(b) "numerics explain the gap" (hyb_N ≤ 49 and lr_N ≥ 59) → SUPPORTED.** With the chip's int8 features and no other board factor, the hybrid falls to its board level and the lr head does not.
- **Failure profile:** hyb_N reproduces the board's: failed lifts 19 (board 21, float sim 13), place 9 (board 10).
- **Mechanism, combining both arms:** the mixed heads' layout behaviour is sensitive to the int8 encoder's feature error; the single-factor lr head's is not. Timing plays no role (arm T).
- **Board-vs-sim discrepancies are now explained:** sim with HEF features reproduces the board within 3 points for both heads.


---
[2026-11-30 13:12 UTC] **Diagnosis of the LIBERO-10 gap (BCall vs. π0.5, 105 tasks, traces):**
- **BCall's 26 no-lift failures are grasp-retry loops:** 11.7 gripper closes per episode, against 2.7 in BCall's successes and 3.2 in π0.5's own (6) no-lift failures.
- **The closes happen far from the tracked object:** median xy 21 cm, 92% beyond 4 cm. In multi-object LIBERO-10 tasks the tracked object is not always the one being grasped, so this is a coarse measure.
- **Reading:** the student falls into closed-loop retry states that π0.5's own rollouts never visit. That is a coverage problem, which is the textbook case for on-policy data. It fits P-CAP: capacity did not help.


---
[2026-11-30 18:28 UTC] **P-MEM rule (a) (105 LIBERO-10 tasks): MEM 61.9 vs. BCall 57.1, +4.8 [−3.8, +13.3] → NOT SUPPORTED.**
- **(b):** no-lift 24 vs. 26; closes per no-lift failure 9.1 vs. 11.7; after-lift failures 16 vs. 19.
- (c) (10 cm/s) is finishing.
- **Pattern across four LIBERO-10 interventions:** a 2-3× head (+6 / +7), DAgger (+5), more BC (+5) and a stage memory (+5) each give about +5, none significant, and none touches the 24-point gap to π0.5.
- **Most likely cause:** the student's perception of LIBERO-10's scenes (two-object, long-horizon kitchens / living rooms), i.e. the 9.5M x4dn3 encoder's 7×7 grid. Not the head, the data or the memory.
- **Principled test, proposed:** the encoder-upgrade arm with the same BCall data and the 14×14 grid (`--feat rn50l3`). It requires re-encoding the BC frames, so the raw frames would have to be re-collected. Cost: ~3 h of π0.5. To pre-register when the board / GPU queue allows.

---
[2026-11-30 18:37 UTC] **P-MEM rule (c), no harm at 10 cm/s on standard LIBERO-10 (200 episodes): MEM 62.5 vs. BCall 65.0, −2.5 [−11.5, +6.5] → NOT SUPPORTED by the strict bound.** BCall itself vs. the round-3 DAgger head: +2.5 [−4.5, +10.0]. P-MEM is closed: (a) ✗, (c) ✗ strict.

---
- [13:23] **P-QAT step 1 complete:** 2,448 paired frames (10 LIBERO-10 tasks × 3 episodes, rand 8 cm shifts). int8 − float residual: per-channel sd mean 0.057 (feature sd 0.966, i.e. 5.9%), |bias| mean 0.005. Noise model saved (`turbo_ft/hef_noise.npz`); the hybqat head is training. Q-Pi33 (TurboVLA-BC on the Pi CPU) has started on the board.

---
| 4 | **At the board's 100 ms delay, the inference-time latency fixes from related work add nothing** (ACT ensembling, bidirectional decoding, prefix pinning; training-time RTC helps only at delays 6-8); the moving-object gains come from training data (self-imitation, finding 10), not from execution. Single-seed cells on an older base (C16) | [figures/baselines.png](../figures/baselines.png), [RELATED.md](RELATED.md) |

---
| 6 | **The whole policy runs on the Pi at ~45 ms per decision with 4 flow steps** (the setting all simulation results use; 2 steps run in ~35 ms but cost 6.5 points at 10 cm/s, g93). Pi-in-the-loop success matched simulation within 2-3 points on clean frames (n ≈ 45 per cell, so only large differences are ruled out) | [figures/pi_loop.png](../figures/pi_loop.png) |