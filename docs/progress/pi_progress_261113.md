# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot VLAs are too slow on a Raspberry Pi 5 + Hailo-8L: π0.5 (3.6B) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s (0.34 s with its vision on the NPU). **Our answer:** a ~12M policy split across NPU and CPU, distilled from π0.5, deciding in 32 ms.

*Updated 2026-11-28 18:45 UTC.*
- *Board results come first.*
- *"On the board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the simulator.*
- *Numbers: success %, no exclusion, [95% paired bootstrap CI], checked with `cmp.py` or a bootstrap over tasks.*
- *"Trend" = partial data, shown with n / N.*
- *Full record: [pi_progress_261113_full.md](pi_progress_261113_full.md) and the [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **The official LIBERO-Plus benchmark gives the same result on the real Pi as in simulation:** board 48.3 vs. sim 44.2 on the same 120 tasks, +4.2 [−4.2, +12.5] (pass). LIBERO-PRO on the Pi is tracking too (trend, 40 / 80: 77.5 vs. 75.0).
2. **LIBERO-PRO is complete: ours 38.3 ≈ TurboVLA 37.5 (+0.8 [−3.3, +4.8], pass) < π0.5 52.3.** On both official benchmarks, ours matches TurboVLA while TurboVLA runs with no delay.
3. **Even π0.5 manages only 22.5% when objects swap places** (ours 0.8). Swap is a weakness of the whole LIBERO-trained family, ours more so. A swap-training round (P-SWAP) has been pre-registered.
4. **Instruction-tag augmentation (P-TXT):** +6.7 [−3.3, +17.8] on 90 tasks, not significant, and no harm (−1.0 [−4, +2]). It is underpowered, not refuted.
5. **The board's only weak spot is sensor noise:** 15 vs. 25 in simulation (n = 20). The int8 encoder on the NPU is the suspect; Q-Pi20 is testing 60 tasks.

---

## 1. Board

![board](../../figures/board_fix.png)

*(b) Each dot is one board-vs-simulation check on the same episodes. The hollow dot is a trend.*

| On the real Pi | Board | Simulation, same episodes |
|---|---|---|
| **Official LIBERO-Plus** (120 tasks, 6 categories, **new**) | **48.3** | 44.2, +4.2 [−4.2, +12.5] ✓ |
| Official LIBERO-PRO, reworded + new object looks (trend, 40 / 80) | 77.5 | 75.0 |
| Camera fix, layout fix ×2, jump fix | 94, 78, 66, 86 | 92, 76, 59, 91 |
| Ours vs. TurboVLA, both on the Pi (Object, moving) | 83 vs. 53 | – |

**Board LIBERO-Plus by category** (board / sim, 20 tasks each):

| Background | Camera | Light | Layout | Robot init | **Sensor noise** |
|---|---|---|---|---|---|
| 55 / 45 | 30 / 30 | 70 / 70 | 40 / 30 | 80 / 65 | **15 / 25** |

- **Example: failure phases match** between board and sim: no close 8 / 9%, no lift 24 / 24%, after lift 30 / 34%.
- The Pi is not failing differently; it is running the same policy at the measured 1-2 step delays (30% two-step).

## 2. Official benchmarks: complete (simulation)

![benchmarks](../../figures/benchmarks.png)

*(a, c) Ours runs with its deployment delay; TurboVLA and π0.5 run with none (the benchmark protocol). (b) Ours with the official tagged instruction vs. the plain training instruction.*

| | Ours | TurboVLA | π0.5 | ours − TurboVLA |
|---|---|---|---|---|
| LIBERO-Plus (420 tasks) | 47.1 | 46.0 | 84.5 | +1.2 [−4.6, +7.0] ✓ |
| LIBERO-PRO (160 tasks × 3) | 38.3 | 37.5 | 52.3 | +0.8 [−3.3, +4.8] ✓ |

**Where ours trails π0.5 most:**
- LIBERO-Plus: sensor noise −68 and background −53. These are appearance changes.
- LIBERO-PRO: swap −22, new object looks −20, reworded instructions −15. On new tasks, all three policies are near 0.

**Example, swap:**
- In all 100 LIBERO-PRO Object-swap episodes, our first grasp lands nearest a *non-target* object.
- Our own harness reproduces it: the instruction names the alphabet soup, the tomato sauce now sits at the soup's old spot, and dagger2 closes on the tomato sauce (2 / 2).
- π0.5 succeeds in 22.5% of swap tasks.

## 3. Methods in flight

| Method | Idea | Result / state |
|---|---|---|
| **P-TXT** (done) | Append random tokens to instructions during distillation, so tags stop confusing the head | +6.7 [−3.3, +17.8] n.s. (90 tasks); no harm −1.0 [−4, +2]. Sensor noise 47 vs. 13, robot init 53 vs. 73 (15 tasks each) |
| **P-SWAP** (pre-registered) | DAgger round where the target trades places with another object, π0.5 labels | Smoke: dagger2 grabs the swapped-in object 2 / 2, reproducing LIBERO-PRO in our harness. Collection waits for GPU memory |
| **P-APP** (pre-registered) | DAgger under sensor noise / background, held-out tasks | Collection running; no results yet |
| **Q-Pi20** (board) | LIBERO-PRO on the Pi, plus 60 sensor-noise tasks | 50 / 120 |

- **Side check passed:** the control head retrained with today's code reproduces the old head exactly (63.5 vs. 63.5 per cluster), so code changes since 2026-11-23 did not alter results.

## 4. Claims

| Claim | Verdict | Change since 15:45 |
|---|---|---|
| Ours beats TurboVLA on the real board | **Yes, Object +30.0** | – |
| Official robustness benchmark reproduces on the board | **Yes, LIBERO-Plus +4.2** (within 10) | ▲ new |
| Ours ≥ TurboVLA on official benchmarks (no-latency protocol) | **Yes, 2 / 2** (LIBERO-Plus, LIBERO-PRO) | ▲ PRO |
| Ours close to π0.5 on official benchmarks | **No:** −37 Plus, −14 PRO | – |
| Swap failure is ours alone | **No:** π0.5 also 22.5% | new |
| Tag augmentation helps | **Not shown:** +6.7, n.s. | new |

## 5. Constructive criticism (18:45 UTC)

1. **P-SWAP's teacher is wrong most of the time.**
   - π0.5 gets the swapped object right in only 22.5% of LIBERO-PRO tasks. DAgger copies its labels everywhere, including the ~78% of states where π0.5 itself reaches for the wrong object.
   - The P-VP-L10 lesson ("the teacher only needs to be better") came from a teacher at 59%, not 22%.
   - **Cheap check before collecting:** in our `--swappos` harness, measure π0.5's first-close accuracy on 20 episodes. If π0.5 is mostly wrong there too, the round will teach the student to imitate π0.5's errors. Then keep only the labelled states from episodes π0.5 got right.
2. **Don't replicate P-TXT at 270 tasks yet.**
   - The tag is a benchmark-specific cost; the appearance gap (−68, −53) is the real one, and it is P-APP's job.
   - Use the GPU there first. P-TXT's per-category swing (+33 on noise, −20 on robot init at n = 15) is too noisy to justify three more heads.
3. **The sensor-noise int8 question can be answered without the board.**
   - Run the 60 noise tasks in simulation with the *int8-emulated* encoder, which already exists from the camera probes.
   - If it also drops to ~15, quantisation is the cause and the fix is calibrating int8 on noisy images, no new training.
   - That separates quantisation from board timing, which Q-Pi20(b) cannot.
4. **The strongest demo number is still missing: TurboVLA on the board on official tasks.**
   - Both official comparisons give TurboVLA zero delay. On the Pi it takes 1.2 s per decision.
   - A board run on even 30 official tasks would turn "ties under the benchmark protocol" into "wins on the device", the project's actual claim.
5. **The board scores at or above simulation in 10 of 13 checks.** The other three are 2-5 points below: Object 10 cm/s, layout before, and the jump.
   - Report it plainly as "the board matches simulation, often slightly above".
   - Stop treating each instance as a surprise.
   - A delay-replay probe would explain it if the final report needs that.

## 6. Next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Q-Pi20** | LIBERO-PRO + sensor noise on the Pi | within 10 of sim; noise CI reported | 50 / 120 |
| **P-APP** | Appearance DAgger | held-out CI > 0; no harm | collecting |
| **P-SWAP** (g265) | Swap DAgger | official swap CI > 0; no harm | waits for GPU |
| π0.5 first-close check under swap (#1) | Is the teacher usable? | – | proposal |
| int8-emulated noise run (#3) | Quantisation vs. board | – | proposal |
| TurboVLA on the board, official tasks (#4) | Demo headline | ours − TurboVLA, CI | proposal |

**Closed since 15:45:**
- Q-Pi19: pass.
- LIBERO-PRO: all three policies complete; ours ≥ TurboVLA ✓; predictions ✓ (largest gap on swap; new tasks ≈ 0 for every policy).
- P-TXT: (a) ✗ (underpowered), (b) ✓.

Earlier: [full record](pi_progress_261113_full.md#9-next).
