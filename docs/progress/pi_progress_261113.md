# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot VLAs are too slow on a Raspberry Pi 5 + Hailo-8L: π0.5 (3.6B) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s (0.34 s with its vision on the NPU). **Our answer:** a ~12M policy split across NPU and CPU, distilled from π0.5, deciding in 32 ms.

*Updated 2026-11-28 21:45 UTC.*
- *Board results come first.*
- *"On the board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the simulator.*
- *Numbers: success %, no exclusion, [95% paired bootstrap CI], checked with `cmp.py` or a bootstrap over tasks.*
- *"Trend" = partial data, shown with n / N.*
- *The repo was reorganised at 18:51: the notebook is now `docs/QUEUE.md` (public GitHub repo, Pi details replaced by placeholders).*
- *Full record: [pi_progress_261113_full.md](pi_progress_261113_full.md) and the [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **Every official-benchmark run on the real Pi matches simulation:** LIBERO-Plus +4.2, LIBERO-PRO **+0.0** (73.8 vs. 73.8), sensor noise **+0.0** (21.7 vs. 21.7).
2. **The sensor-noise dip on the board was sampling noise,** not the int8 encoder. With 60 tasks, the board equals simulation.
3. **New method works: appearance DAgger closes much of our biggest gap.**
   - On held-out official LIBERO-Plus noise / background tasks: Spatial **45 → 82, +36.7 [+25, +48]**; Object 73 → 87, +13.3 [+1.7, +25].
   - Spatial sensor noise alone: 27 → 77 (π0.5 ~90).
4. **What it fixes is the grasp, not the aim.** Failed lifts drop from 18 to 2 per 60 episodes, while misses were ~0 in both arms.
5. **Next on the board (Q-Pi21, running):** the LIBERO-10 camera fix (61 vs. 15 in simulation), about 8 h.

---

## 1. Board

![board](../../figures/board_fix.png)

*(b) 15 board-vs-simulation checks on the same episodes. None is more than 10 points lower; the new official-benchmark dots sit on the diagonal.*

| On the real Pi (new this tick) | Board | Simulation, same episodes |
|---|---|---|
| LIBERO-PRO object looks + reworded instructions (80 episodes) | **73.8** (67.5 / 80.0) | 73.8 (65.0 / 82.5), +0.0 [−8.8, +8.8] ✓ |
| LIBERO-Plus sensor noise (all 60 tasks) | **21.7** | 21.7, +0.0 [−8.3, +8.3] |
| *Earlier:* LIBERO-Plus 120 tasks | 48.3 | 44.2, +4.2 ✓ |
| *Earlier:* ours vs. TurboVLA, both on the Pi (Object, moving) | 83 vs. 53 | – |

- **Example of a hypothesis that failed honestly:**
  - At n = 20, the board looked 10 points worse on noisy images (15 vs. 25). That suggested the int8 NPU encoder was fragile.
  - Q-Pi20 tested it on all 60 tasks: 21.7 vs. 21.7. Failure phases also match (no lift 21 / 22%, after lift 23 / 20%).
- **The int8 encoder is not a source of error on any benchmark we have.**

## 2. New method: appearance DAgger (P-APP)

![appearance DAgger](../../figures/app.png)

**How it works:**
- The student drives on even-id LIBERO-Plus sensor-noise / background tasks, and π0.5 labels the states it reaches.
- It is tested against an equal-data clean round on **odd-id tasks it never trained on** (60 per suite).

- **Example:**
  - On Spatial with sensor noise, the clean head closes on the bowl and then fails to lift it (18 of 60 episodes).
  - The appearance-trained head lifts it: 2 of 60 fail at that phase.
  - The noise wasn't making the policy look in the wrong place; it was breaking the fine grasp.
- **Scope:** the held-out tasks come from the *same* perturbation generator (same noise and texture families). It is "unseen instances", not "unseen kinds of perturbation".
- Rule (b), no harm on the normal 10 cm/s belt (400 episodes), is running.

## 3. Training under a perturbation: full record

![fix record](../../figures/fix_record.png)

- **Pattern:** the fix works whenever training and test share the perturbation family. That covers camera, layout shift, jump, and now noise / background (diamonds). It fails when the benchmark lumps a different perturbation under the same name: LIBERO-Plus "layout" adds distractors (red).

## 4. Claims

| Claim | Verdict | Change since 18:45 |
|---|---|---|
| Ours beats TurboVLA on the real board | **Yes, Object +30.0** | – |
| Official benchmarks reproduce on the board | **Yes, 3 / 3** (Plus +4.2, PRO +0.0, noise +0.0) | ▲ PRO, noise |
| Ours ≥ TurboVLA on official benchmarks (no-latency protocol) | **Yes, 2 / 2** | – |
| Appearance DAgger fixes noise / background on unseen tasks | **Yes, 2 / 2 suites** (+36.7, +13.3); no-harm pending | ▲ new |
| int8 NPU encoder hurts under noise | **No** (21.7 vs. 21.7) | ▼ rejected |

## 5. Constructive criticism (21:45 UTC)

1. **P-APP trained on LIBERO-Plus tasks, so any new official LIBERO-Plus score must exclude them.**
   - The appearance head saw the even-id noise / background tasks.
   - If it is re-run on the official sample, report **only the odd-id tasks** (or all categories except those two). Say so in every table.
   - Otherwise the "ours vs. TurboVLA / π0.5" comparison mixes training and test tasks.
2. **Test a perturbation family P-APP never saw.**
   - Run the existing heads under a few image corruptions LIBERO-Plus does not generate (blur, JPEG artefacts, colour shift), in our harness.
   - That is evaluation only, no new collection, and it answers whether the head learned robustness or the generator's textures.
3. **Q-Pi21 (8 h of board time) has low information value.**
   - The camera fix is already confirmed on the board for Spatial (+15), and every board check matches simulation.
   - **Putting P-APP on the board next** is more informative: it is a new perturbation family, and the gain lives in grasp execution, the part most sensitive to int8 and timing. It is also the biggest gap.
   - If Q-Pi21 is already half done, finish it, but put P-APP first in the board queue.
4. **Four fixes, four heads per suite: the combined model is now the main gap.**
   - The proposal's first plan item is "one model for every change".
   - Camera + layout + appearance can share one DAgger round; their data already exist.
   - A combined head trained on the union, with the same no-harm rule, is the run that turns these results into a demo.
5. **Watch no-harm.** The jump head paid −4 on the normal belt. Appearance training changes the visual input distribution more than any earlier fix. If rule (b) shows a cost, the half-mix used for the jump (−2) is the known remedy.

## 6. Next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Q-Pi21** | LIBERO-10 camera fix on the Pi | CI > 0; within 10 of sim (61) | running (2 / 40 jobs) |
| **P-APP (b)** | No harm at 10 cm/s | lower bound > −5 | running |
| **P-SWAP** (g265) | Swap DAgger | official swap CI > 0 | waits for GPU |
| P-APP on the board (#3) | Appearance fix on the hardware | board within 10 of sim | proposal |
| Unseen corruptions (#2) | Robustness vs. generator memory | – | proposal, eval only |
| Combined head (#4) | One model for the demo | keeps each fix; no harm | proposal |

**Closed since 18:45:**
- Q-Pi20: pass, with the int8-noise hypothesis rejected.
- P-APP (a): pass on both suites, after a training fix (benchmark task ids mapped to base instructions).
- Repo published.

Earlier: [full record](pi_progress_261113_full.md#9-next).
