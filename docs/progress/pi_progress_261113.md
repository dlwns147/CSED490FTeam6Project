# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot VLAs are too slow on a Raspberry Pi 5 + Hailo-8L: π0.5 (3.6B) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s (0.34 s with its vision on the NPU). **Our answer:** a ~12M policy split across NPU and CPU, distilled from π0.5, deciding in 32 ms.

*Updated 2026-11-29 03:40 UTC.*
- *Board results come first.*
- *"On the board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the simulator.*
- *Numbers: success %, no exclusion, [95% paired bootstrap CI], checked with `cmp.py` or a bootstrap over tasks.*
- *"Trend" = partial data, shown with n / N.*
- *Notebook: `docs/QUEUE.md`. Full record: [pi_progress_261113_full.md](pi_progress_261113_full.md) and the [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, the LIBERO-10 camera fix beats the old head by a wide margin:** 63.3 vs. 6.7, +56.7 [+40, +73] (trend, 90 / 100 episodes). It matches simulation (61 vs. 61). Q-Pi22, the appearance fix on the Pi, is next.
2. **One mixed training round fixes three perturbations at once** (LIBERO-10):
   - camera 30°: +34 over the clean round;
   - object moved 8 cm: +12.6 (trend);
   - normal belt: **+11**, a gain, not just no harm.
   It matches the single-fix head on layout but loses 12 on camera, all of it in reaching.
3. **Object identity is still unsolved.** Swap data (P-SWAP), text attention (P-TSA), and both together each reach the target first in **0-3 of 100** episodes.
4. **Why:** the attention head ignores the words and looks *away* from the target (0.08 of its mass vs. 0.18 for uniform). And π0.5, the teacher, reaches for the right object first in only **5 / 30** official Object swaps.
5. **Next for identity:** P-GND, a grounding loss from the simulator's true target position, with a pre-registered interpretation map.

---

## 1. Board

![board](../../figures/board_fix.png)

| On the real Pi | Board | Simulation |
|---|---|---|
| **LIBERO-10, camera 30°: fixed head vs. old head** | **63.3 vs. 6.7, +56.7 [+40, +73]** (trend, 18 / 20 jobs) | 61 vs. 15 |
| Fixed head alone (complete, 100 episodes) | 61.0 | 61.0 ✓ |
| *Earlier:* LIBERO-PRO / sensor noise / LIBERO-Plus | 73.8 / 21.7 / 48.3 | 73.8 / 21.7 / 44.2 |
| *Earlier:* ours vs. TurboVLA, both on the Pi (Object, moving) | 83 vs. 53 | – |

- **Watch:** the old head scores 6.7 on the board vs. 15 in simulation. That is within the 10-point rule, but it is the second-largest board-below-sim gap so far. Check its failure phases when the arm completes.
- **Q-Pi22 is ready:** the appearance head vs. its control. Board files were checked bit-exact against the Q-Pi19 export. The two arms alternate in blocks of 15 tasks, so drift over the 8 h cannot favour one arm.

## 2. One mixed round (P-MIX, LIBERO-10)

![mix](../../figures/mix.png)

- **Recipe:** one round of 400 episodes, a quarter each of camera turns, layout shifts, jumps and clean episodes; the same total data as one single-fix round.

| Rule | Result | Verdict |
|---|---|---|
| (a) mix > clean round | 30°: +34.0 [+20, +48]; 8 cm: +12.6 [+3, +22] (trend 95 / 100) | ✓ / trend ✓ |
| (b) within 5 of single-fix | 30°: −12.0 [−25, 0]; 8 cm: ±0 [−13, +13] (trend) | ✗ / trend open |
| (c) no harm at 10 cm/s (200 episodes) | **+11.0 [+4.5, +18.0]** | ✓ |

- **The prediction was half wrong:** it expected camera to tolerate the smaller dose better than layout. The reverse happened.
- **Example (30°):**
  - The mixed head never closes on an object in 28 of 100 episodes; the camera-only head, in 11.
  - Once the gripper is on the object, the two heads are equal (failed lifts 10 / 11, drops 4 / 4, place failures 9 / 13).
  - So a quarter dose teaches grasping under rotation, but not *finding* the object.
- **Belt gain:** failed lifts drop from 13% to 5%, consistent with the jump data teaching re-grasps.

## 3. Object identity: three attempts, and why they fail

![identity](../../figures/identity.png)

| Attempt (Object, in-harness swap, 100 episodes) | First close on target | Success |
|---|---|---|
| FiLM, clean / + swap data (P-SWAP) | 0 / 3 | 0 / 0 |
| Text attention, clean / + swap data (P-TSA) | 0 / 0 | 0 / 1 |
| Official LIBERO-PRO swap, both suites (P-SWAP) | Object 0 vs. 0; LIBERO-10 **16 vs. 5** of 50 | 0 / 0 |

- **Mechanism (probe, 20 held-out swap episodes):**
  - The attention puts its mass on the floor and the table edges, 0.08 on the target vs. 0.18 for uniform attention.
  - It barely depends on the words: the attention maps for different instructions differ by only 0.02 nats (JS divergence).
  - Words already reach the head through FiLM, so imitation never pushes the attention to ground them.
- **Teacher limit (a):** π0.5 reaches for the right object first in 59 / 120 official swaps overall, but in only **5 / 30 on Object**.
- **Closed:** P-SWAP (a) ✗ on both suites; P-TSA ✗ on all rules (no-harm −2.2 [−6.5, +1.8] misses the strict bound by 1.5).
- **P-GND (pre-registered 03:00):**
  - Training: attention heads with a cross-entropy loss pulling the attention toward a map of the simulator's true target position, with an equal-data λ = 0 control.
  - Test: an oracle arm feeds the true map at test time.
  - Manipulation check: at least 0.5 of the attention mass on the target before any verdict is read.

## 4. Claims

| Claim | Verdict | Change since 00:40 |
|---|---|---|
| Fixes reproduce on the board | **Yes, 16 / 16 within 10**; L10 camera +56.7 on the Pi (trend) | ▲ |
| Appearance DAgger fixes noise / background, no harm | **Yes, all rules, 2 / 2 suites** | – |
| One mixed round fixes several perturbations | **Yes vs. clean** (+34, +12.6, belt +11); **no** at full single-fix strength on camera (−12) | ▲ new |
| Data or attention alone teaches object identity | **No** (≤ 3 / 100 target-first) | ▼ P-TSA added |

## 5. Constructive criticism (03:40 UTC)

1. **P-GND is run on the one suite where the teacher is almost always wrong.**
   - On Object swaps π0.5 reaches for the target first in only 5 / 30 episodes (Spatial 26 / 30).
   - The grounding loss will pull attention toward the target while π0.5's action labels pull the hand toward another object. The two signals conflict, so a GND failure could be the labels, not the method.
   - The interpretation map has no branch for this case. Add it, and log π0.5's target-first rate on the re-collected `dagger_obj_sw1g` labels before reading (a)-(c). This is free: the logged runs already record it.
2. **On Spatial, identity is not the bottleneck.** Ours already reaches for the target first in 19 / 30 official Spatial swaps, but succeeds in 0. The Spatial swap failure happens after the grasp. Look at its failure phases before calling swap "an identity problem" in the write-up.
3. **P-MIX's camera loss is a dose question, so test it as one.** Reaching under rotation needs more camera-turn states than a quarter dose gives. The data for a dose curve already exists: the camera-only round is full dose and the mix is a quarter. One half-dose collection would locate the knee, and dose could then be set by measured gain per episode, not by equal quarters.
4. **The +11 belt gain depends on which clean baseline it is measured against.** Against the clean head re-run on P-SWAP's cells (120 episodes), it is +7.5 [0, +15.8]. Report it as "no harm, likely gain" until the other baseline agrees.
5. **Still open:** unseen image corruptions (blur, JPEG, colour) for the appearance head, evaluation only; and leaving P-APP's training tasks out of any new official LIBERO-Plus score.

## 6. Next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Q-Pi21** | LIBERO-10 camera fix on the Pi | (a) CI > 0; (b) within 10 | (b) ✓; (a) trend +56.7, 18 / 20 jobs |
| **Q-Pi22** | Appearance fix on the Pi | CI > 0; within 10 of 81.7 | starts after Q-Pi21 |
| **P-MIX** 8 cm | Layout part of the mix | (a), (b) | 19 / 20 jobs |
| **P-GND** | Grounding loss for identity | Manipulation check, then (a)-(d) | collection pending |
| P-GND teacher branch (#1) | Separate method from teacher failure | π0.5 target-first on sw1g | proposal, no GPU |
| Camera dose (#3) | Where the mix loses | half-dose vs. quarter / full | proposal |
| Unseen corruptions | Robustness vs. generator memory | – | proposal, eval only |

**Closed since 00:40:** P-SWAP (both suites ✗), P-TSA (✗), P-MIX (a), (c) ✓ and (b) ✗ at 30°, Q-Pi21 (b) ✓.

Earlier: [full record](pi_progress_261113_full.md#9-next).
