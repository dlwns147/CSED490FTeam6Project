# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot VLAs are too slow on a Raspberry Pi 5 + Hailo-8L: π0.5 (3.6B) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s (0.34 s with its vision on the NPU). **Our answer:** a ~12M policy split across NPU and CPU, distilled from π0.5, deciding in 32 ms.

*Updated 2026-11-29 00:40 UTC.*
- *Board results come first.*
- *"On the board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the simulator.*
- *Numbers: success %, no exclusion, [95% paired bootstrap CI], checked with `cmp.py` or a bootstrap over tasks.*
- *"Trend" = partial data, shown with n / N.*
- *Notebook: `docs/QUEUE.md`. Full record: [pi_progress_261113_full.md](pi_progress_261113_full.md) and the [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **Board check 16 / 16:** the LIBERO-10 camera-fix head scores **61.0 on the Pi vs. 61.0 in simulation** (100 episodes, +0.0 [−11, +11]). No check has been more than 10 points worse on the board.
2. **Appearance DAgger is now fully confirmed:** +36.7 Spatial / +13.3 Object on unseen tasks, and **no cost on the normal belt** (+2.0 [−1.5, +5.5] / −0.7 [−3.5, +2.5]). It is the first fix to pass every rule on two suites.
3. **But it does not carry over to a different generator:** on LIBERO-PRO's new-object suites, −2 / −2 (near ceiling, 86-94). The fix is specific to image-level noise / background.
4. **Swap DAgger fails on object identity (Object, complete):** 0 vs. 2 %. In 48 of 50 episodes the head lifts the *wrong* object.
5. **Two of last tick's proposals were adopted:** P-APP on the board (Q-Pi22, after Q-Pi21) and a combined head (P-MIX, queued).

---

## 1. Board

![board](../../figures/board_fix.png)

*(b) 16 board-vs-simulation checks on the same episodes; the new dot is "L10 camera 30°, fixed", on the diagonal.*

| On the real Pi | Board | Simulation, same episodes |
|---|---|---|
| **LIBERO-10, camera turned 30°, fixed head (new, 100 episodes)** | **61.0** | 61.0, +0.0 [−11, +11] ✓ rule (b) |
| Same cell, old head (Q-Pi21 rule (a)) | trend 0 / 15 episodes (3 / 20 jobs) | 15.0 |
| *Earlier:* LIBERO-PRO object + reworded instructions | 73.8 | 73.8 |
| *Earlier:* LIBERO-Plus sensor noise (60 tasks) | 21.7 | 21.7 |
| *Earlier:* ours vs. TurboVLA, both on the Pi (Object, moving) | 83 vs. 53 | – |

- **The camera fix holds on the hardware on both suites it was built for** (Spatial 94 vs. 92; LIBERO-10 61 vs. 61).
- Next board run, **Q-Pi22**: the appearance head vs. its control on the 60 held-out noise / background tasks (sim 81.7).

## 2. Appearance DAgger: complete, and where it stops

![fix record](../../figures/fix_record.png)

| P-APP rule | Spatial | Object |
|---|---|---|
| (a) unseen LIBERO-Plus noise / background tasks | **+36.7 [+25, +48]** ✓ | **+13.3 [+1.7, +25]** ✓ |
| (b) no harm on the 10 cm/s belt, 400 episodes | +2.0 [−1.5, +5.5] ✓ | −0.7 [−3.5, +2.5] ✓ |
| (X) LIBERO-PRO new objects (other generator) | −2.0 [−12, +6] ✗ | −2.0 [−6, 0] ✗ |

- **Reading of (X):** the controls already score 86-94 there, so new object *textures and shapes* barely hurt our student. Its weakness is *image-level* (sensor noise, background), and that is what P-APP fixes. "No transfer" here means "nothing to fix", not a failure of the method.
- **Pattern across all rows:** every fix works inside its own perturbation family, and none transfers to a different one (red ✕ and squares).

## 3. Object identity: swap DAgger (P-SWAP, Object complete)

![swap](../../figures/swap.png)

- **Setup:** in collection, right after reset the target swaps places with another object, and π0.5 labels the states the student reaches. Tested on the official LIBERO-PRO Object swap suite (10 tasks × 5 init states).
- **Result:** swap head 0 / 50 vs. clean control 1 / 50, −2.0 [−6, 0]. **Rule (a) fails on Object.** LIBERO-10 is still running (4 / 10 tasks, trend 0 vs. 0).
- **Example:**
  - "Pick up the butter", with the objects rearranged by the benchmark.
  - The swap head first closes on the tomato sauce (1.3 cm away; butter 23 cm away) and lifts it.
  - Rule (c): the first close is on the target in **0 / 50** episodes for both heads.
- **Training on swaps made it *more* decisive, not more correct:** it lifts some object in 48 / 50 episodes (control 38), always the wrong one.

## 4. Claims

| Claim | Verdict | Change since 21:45 |
|---|---|---|
| Ours beats TurboVLA on the real board | **Yes, Object +30.0** | – |
| Official benchmarks and fixes reproduce on the board | **Yes, 16 / 16 checks within 10** | ▲ L10 camera |
| Ours ≥ TurboVLA on official benchmarks (no-latency protocol) | **Yes, 2 / 2** | – |
| Appearance DAgger fixes noise / background, no harm | **Yes, all rules, 2 / 2 suites** | ▲ (b) passed |
| …and generalises to another generator | **No** (−2 / −2, near ceiling) | ▼ new |
| Data alone (swap DAgger) teaches object identity | **No on Object** (0 / 50 on target) | ▼ new |

## 5. Constructive criticism (00:40 UTC)

1. **P-SWAP's teacher cannot teach the skill it is asked to teach.**
   - π0.5 itself solves only ~22% of official swap episodes, so most of the swap labels the student copies are wrong-object grasps.
   - Before blaming the student's FiLM text path, **check how often π0.5's own labelled swap episodes in `dagger_obj_sw1` lift the target.** If it is ~20%, P-SWAP was a teacher-limited test, and its failure says little about the student.
   - That points to the text-attention candidate, but only with its **privileged target-position loss** from the simulator, which does not depend on π0.5. Drop the π0.5-only baseline version of it.
2. **Do not read P-APP-X as a failure of the method.** The controls were at 86-94, so there was no gap to close. The cross-generator question is still open for *image-level* corruptions (blur, JPEG, colour shift), which is where P-APP gains. That evaluation-only test (no new collection) remains the clean test of "robustness vs. memorising the generator".
3. **P-MIX leaves out the one fix that passed every rule.** It mixes camera + layout + jump on LIBERO-10, while appearance DAgger was trained on Spatial / Object. The demo needs one head per suite with all fixes. Either add an appearance quarter to P-MIX or run the mix on Spatial, where camera and appearance both have data.
4. **Still open from last tick:** any new official LIBERO-Plus score must leave out the even-id noise / background tasks P-APP trained on. Say so in every table.
5. **Q-Pi21's remaining arm (old head on the Pi) adds little:** rule (b) has already passed, and the old head is at 15 in simulation. If board time is short, Q-Pi22 matters more. This is a recommendation only; finishing the arm costs nothing but time.

## 6. Next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Q-Pi21** | LIBERO-10 camera fix on the Pi | (a) CI > 0; (b) within 10 of sim | (b) ✓ 61 vs. 61; (a) 3 / 20 jobs |
| **Q-Pi22** | Appearance fix on the Pi | CI > 0; within 10 of sim (81.7) | pre-registered, after Q-Pi21 |
| **P-SWAP** LIBERO-10 | Swap DAgger, second suite | official swap CI > 0 | 4 / 10 tasks, trend 0 vs. 0 |
| **P-MIX** (g268) | One round, three perturbations | (a) mix > d3; (b) within 5 of single; (c) no harm | queued after P-SWAP |
| Teacher check (#1) | Is P-SWAP teacher-limited? | π0.5 target-lift rate on swap labels | proposal, no GPU |
| Text attention + target loss | Object identity | official swap CI > 0 | proposal, prior art checked |
| Unseen corruptions (#2) | Robustness vs. generator memory | – | proposal, eval only |

**Closed since 21:45:**
- P-APP: (b) passed on both suites, so it is complete.
- P-APP-X: not supported; both arms near ceiling.
- P-SWAP Object: not supported; wrong object in 48 / 50.
- Q-Pi21 rule (b): passed.

Earlier: [full record](pi_progress_261113_full.md#9-next).
