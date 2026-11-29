# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot VLAs are too slow on a Raspberry Pi 5 + Hailo-8L: π0.5 (3.6B) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s (0.34 s with its vision on the NPU). **Our answer:** a ~12M policy split across NPU and CPU, distilled from π0.5, deciding in 32 ms.

*Updated 2026-11-29 06:40 UTC.*
- *Board results come first.*
- *"On the board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the simulator.*
- *Numbers: success %, no exclusion, [95% paired bootstrap CI], checked with `cmp.py` or a bootstrap over tasks.*
- *"Trend" = partial data, shown with n / N.*
- *Notebook: `docs/QUEUE.md`. Full record: [pi_progress_261113_full.md](pi_progress_261113_full.md) and the [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **Q-Pi21 passed on the Pi:** LIBERO-10 camera 30°, fixed head **61 vs. old head 6, +55 [+39, +71]**. Board = simulation (61 vs. 61), and the failure phases match too.
2. **The appearance fix on the Pi (Q-Pi22) is also clearly ahead (trend):** board **79.4 vs. 38.2, +41.2 [+26, +59]** on 34 / 60 tasks. The fixed head matches simulation (84.4 vs. 82.2).
3. **Object identity: we found the cause, and it is the teacher.** On our student's states, **69% of π0.5's labels point to the place where the target *used to be***; only 14% point to the target. Two independent label samples agree (ICC 0.84), so this is a bias, not noise.
4. **That explains every failed fix.** A grounding loss made the attention find the target (mass 0.85 vs. 0.08), but the head ignores it (moving the map changes the action by 1.4× noise). It still reaches the target first in only 4%.
5. **New label-side fix (P-CFQ, trend):** π0.5 is queried on a counterfactual of the scene with the swap undone. It reaches the target first in **15 / 30 vs. 6 / 30** episodes; success 20 vs. 10, +10 [−3, +20], 6 / 20 jobs.

---

## 1. Board

![board](../../figures/board_fix.png)

*(b) 17 complete checks (filled) plus 2 trend points (hollow, Q-Pi22). None is more than 10 points below simulation.*

| On the real Pi | Board | Simulation, same episodes |
|---|---|---|
| **Q-Pi21: L10 camera 30°, fixed vs. old head (100 each)** | **61 vs. 6, +55 [+39, +71]** ✓ | 61 vs. 15 ✓ |
| **Q-Pi22: Spatial noise + background, appearance head vs. control** | **79.4 vs. 38.2, +41.2 [+26, +59]** (trend, 34 / 60 tasks) | 76.5 vs. 29.4 on the same tasks |
| *Earlier:* LIBERO-PRO / sensor noise / LIBERO-Plus | 73.8 / 21.7 / 48.3 | 73.8 / 21.7 / 44.2 |
| *Earlier:* ours vs. TurboVLA, both on the Pi (Object, moving) | 83 vs. 53 | – |

- **Example (Q-Pi21):** with the camera turned, the old head never closes on an object in 58 of 100 board episodes; the fixed head in 13.
- **Measured board timing:**
  - encoder 15.8 ms + head 30.3 ms per decision;
  - round trip 73.5 ms;
  - the action lands **1 step late in 81%** of decisions and 2 steps late otherwise. Simulation always uses 2 steps.

## 2. Object identity: the cause is the teacher's labels

![identity](../../figures/identity.png)

- **Example:**
  - "Pick up the alphabet soup." The soup has been swapped with the tomato sauce.
  - On 10,686 pre-grasp frames our student visited, π0.5's next 8 actions head for the **tomato sauce, at the soup's old place**, in 69% of frames. In the first 40 steps, 77%.
  - Even when the soup is closer to the hand, the labels go to the old place in 96.7% of frames.
- **So the student learned exactly what it was taught:**

| Attempt (Object, in-harness swap, 100 episodes) | Target first | Success | What it shows |
|---|---|---|---|
| Swap data (P-SWAP, FiLM) | 3 | 0 | More data from a biased teacher = more bias |
| Text attention (P-TSA) | 0 | 1 | Attention never ties the words to the target |
| + grounding loss (P-GND) | 4 | 0 | Attention ✓ (0.85), but the head ignores it |
| + true map at test (ORACLE) | 4 | 0 | Even a perfect map is not used |

- **P-CFQ (live):**
  - Before the grasp, π0.5 is asked about a copy of the scene with the swap undone and the hand at the same offset from the target. The simulator state is restored exactly afterwards.
  - **Step H (headroom, teacher level):** CF-π0.5 vs. plain π0.5, both driving. Trend on the same 30 episodes: target first 15 vs. 6, success 20 vs. 10.
- **Two more results:** P-SWAP on LIBERO-10 is ✗ (official 0 vs. 0; no harm +3.0 ✓). P-MIX is complete: (a) ✓ on both 30° (+34) and 8 cm (+13), (b) ✗, (c) ✓.

## 3. Claims

| Claim | Verdict | Change since 03:40 |
|---|---|---|
| Fixes reproduce on the board | **Yes: 17 / 17 within 10**; camera L10 +55 on the Pi | ▲ Q-Pi21 |
| Appearance fix works on the board | **Trend yes**, +41.2 (34 / 60) | ▲ new |
| One mixed round fixes several perturbations | **Yes vs. clean**; not at single-fix strength on camera | complete |
| Student fixes teach object identity | **No**, ≤ 4% target-first in every variant | ▼ P-GND |
| …because the teacher's labels are location-anchored | **Yes**, 69% to the old place, deterministic | ▲ new |

## 4. Constructive criticism (06:40 UTC)

1. **Step H measures where π0.5 reaches, but success is what matters.**
   - The trend has target-first at 50% but success at only 20%. So in about half the right-object approaches π0.5 still fails afterwards, maybe because the counterfactual hand pose is wrong for the grasp, or because P-CFQ uses the counterfactual only before the grasp.
   - Report the failure phases *conditional on a correct first close* before deciding on the student round. A student trained on these labels can at most reach the 20%, so if grasps after a correct approach fail, fix that first.
2. **The board runs at 1 step of delay; simulation assumes 2.**
   - Q-Pi21 measured 1 step in 81% of decisions.
   - That probably explains why weak heads score *above* simulation on the board: the Q-Pi22 control is +8.8 [−3, +21] (trend), and the old Spatial camera head was 79 vs. 60.
   - Every "board = sim" check is then slightly favourable to the board. Re-run one sim cell at d = 1, or with the measured delay mix, to settle it. That is one cell and no new data.
3. **The behaviour-cloning baseline (P-BCVP) is the right control, but it is on the wrong fix.** It tests viewpoint on LIBERO-10. The headline result is appearance (+36.7, and +41 on the board). Without a BC arm there, we cannot say on-policy labelling is what fixes noise / background. If GPU time allows only one, run BC-appearance on Spatial.
4. **Write the identity finding up now; it is a result, not a dead end.**
   - "Distilling from a VLA inherits its location bias, measured at 69% wrong labels with ICC 0.84, and no student-side change undoes it" is a clean negative result with a mechanism.
   - It belongs in PI_RESULTS and the final report whatever P-CFQ does.
5. **The demo model still does not exist.**
   - P-MIX was LIBERO-10 only, and the appearance fix is Spatial / Object only.
   - One mixed round per suite, with camera, layout and appearance, is still the missing step from results to a demo. It needs no new method, only the existing recipes.

## 5. Next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Q-Pi22** | Appearance fix on the Pi | CI > 0; within 10 of sim | trend ✓, 79 / 120 jobs |
| **P-CFQ step H** | Can a counterfactual query fix the teacher? | CF − plain success, CI > 0 | 6 / 20 jobs, +10 trend |
| **P-GND** (c), (d) | Official swap, no harm | – | running |
| **P-BCVP** (g272) | On-policy vs. domain-randomised BC | vp − BC CI > 0 | queued |
| Delay-matched sim (#2) | Is the board-above-sim effect delay? | sim d = 1 vs. board | proposal, one cell |
| BC-appearance (#3) | Same control for the headline fix | app − BC CI > 0 | proposal |
| Mixed round per suite (#5) | The demo model | keeps each fix; no harm | proposal |

**Closed since 03:40:** Q-Pi21 ✓✓; P-MIX complete; P-SWAP ✗ (both suites); P-GND M ✓, (a) ✗, (b) ✗, ORACLE = no use.

Earlier: [full record](pi_progress_261113_full.md#9-next).
