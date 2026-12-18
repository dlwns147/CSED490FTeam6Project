audit: pass

# Audit E-0040 (BOARD against SIM, M2, 97 units): independent recomputation from the raw jsons

**HOLDS is confirmed under the locked rule.** B = -1.0 pp [-5.2, +3.1]. It rules out a loss of about 7 pp or more, not a loss of 5 pp. Throughput agreement is not shown.
Items marked (post hoc) were not registered and carry no verdict.

## 1. Recomputation (own code, own bootstrap seed)
| cell | success | first grasp | completions/min | success by task t0 / t1 / t2 / t6 / t8 | first grasp by task |
|---|---|---|---|---|---|
| units | 97 | 97 | | 18 / 20 / 19 / 20 / 20 | same |
| BOARD moving | 88 | 73 | 4.39 | 15 / 20 / 17 / 20 / 16 | 14 / 17 / 13 / 18 / 11 |
| BOARD-MIX moving | 91 | 74 | 5.05 | 16 / 20 / 18 / 19 / 18 | 15 / 16 / 12 / 18 / 13 |
| SIM moving | 89 | 71 | 4.84 | 15 / 19 / 19 / 20 / 16 | 13 / 17 / 11 / 18 / 12 |
| BOARD speed 0 | 97 | 97 | 9.75 | all | all |
| SIM speed 0 | 97 | 97 | 9.43 | all | all |

| contrast [95%] | success pp | units won / lost | first grasp pp | throughput ratio |
|---|---|---|---|---|
| B: BOARD - SIM | -1.0 [-5.2, +3.1] | 2 / 3 | +2.1 [-3.1, +7.2] | 0.908 [0.719, 1.151] |
| features: MIX - SIM | +2.1 [-4.1, +8.2] | 6 / 4 | +3.1 [-1.0, +7.2] | 1.044 [0.759, 1.425] |
| delay: BOARD - MIX | -3.1 [-9.3, +3.1] | 3 / 6 | -1.0 [-6.2, +4.1] | 0.869 [0.662, 1.165] |
| speed 0: BOARD - SIM | 0 [0, 0] | 0 / 0 | 0 [0, 0] | 1.035 [0.996, 1.091] |

| BOARD - SIM by task | t0 | t1 | t2 | t6 | t8 |
|---|---|---|---|---|---|
| success pp (won / lost) | 0 (1/1) | +5.0 (1/0) | -10.5 (0/2) | 0 (0/0) | 0 (0/0) |
| first grasp pp | +5.6 | 0 | +10.5 | 0 | -5.0 |
| completions/min, ratio | 1.04 | 1.37 | 0.48 | 0.99 | 0.95 |

- Order of outcomes: the upper bound is +3.1, so GAP and SMALL LOSS do not apply; the interval is inside (-10, +10) and contains 0, so HOLDS.
- First-grasp gate: passes. Throughput gate: fails, because the lower bound 0.719 is below 0.8.
- All point values equal stage.json; interval ends differ only by bootstrap noise. A score interval for paired proportions, which suits five discordant units better, gives [-7.0, +4.6] for B: the same outcome.
- No single task is shown to hold: t2 lost 2 of 19, and 18-20 units per task cannot test a 10 pp margin.

## 2. Integrity
- **Complete:** 485 episodes (5 cells x 97), no duplicate, no missing or extra unit, equal to the set derived from m2_ranges.json. The copies in results/raw are byte-identical to the launch output. That folder is git-ignored, so only per_unit.jsonl and stage.* are under version control.
- **Settings:** arms differ only in policy, checkpoint file, delay mix, pacing and resize constant. All seeds are 13000 + 100*task + init0.
- **Start states:** identical to the logged 4 decimals in all 291 comparisons with SIM.
- **Belt paths until first contact:** identical (0.2 mm) up to the logged first touch in 83/97 BOARD and 78/97 MIX units. The other 33 separate 1-8 steps before it, by at most 10.2 mm; 4 speed-0 units do the same. In all 37 the hand was already within 11 cm of the bowl (hand point to bowl centre), and in 32 of the 33 moving ones the belt was in its touch mode at the split. The likely cause is contact inside a control step that the once-per-step flag misses. No path differs before the hand reaches the bowl. After contact the paths are not paired, by design.
- **Flow noise:** the code uses the same key in all arms. The data agree: the first plan's executed xyz actions differ from SIM by 0.0055 on average in BOARD and MIX, against 0.041 for the stored E-0038 rows, which use another noise stream. MIX and SIM use the same delay draws in 97/97 units (first 8 decisions).
- **Lock:** prereg.md matches prereg.lock. The lock file dates from 09:49:42, the launch from 09:49:47, the first result from 09:52:52 (UTC), and launch.sh refuses to run without a valid lock. The lock was committed only at 10:13:56, after the first results, so its priority rests on file times and the launcher, not on git. The text committed at 09:47:29 differs only in the stated reason for pacing and the fix-check line; units, formula and rule are the same.
- **Code:** the launch hash d6942b05e7daec3e is reproduced from the present files, which have no difference from HEAD or from commit 75fa32d, made before the launch.
- **Board use:** every BOARD and MIX decision has its own NPU, head and server times. The board manifest shows the expected head, encoder and server hashes; the repository copy of the server has the same hash. All 7256 plans that arrived were executed as the server returned them. SIM has no board timing, ran policy `sp`, and started after the servers were stopped.
- **Gap in the evidence:** the server's own logs were deleted by `board.sh stop`. Board use is shown by client-side records, which are strong but not independent of the client.
- **Access values:** none found in E-0040 files. The board user name, or a path containing it, is in older committed files, among them docs/PI_ACCESS.md, scripts/example_board_chain_qpi19.sh, experiments/E-0031/code/board_chain31.sh, experiments/E-0025/code/g380.sh, rt_gate/board_chain31.sh and many files under cost_study/raw. The key's file name is in experiments/E-0031/calls/exec_1.jsonl.

## 3. Delay
Recomputed as server total - previous-frame encoding + 11.8 ms, rounded up to 50 ms steps.

| | decisions | decision time min / median / max, ms | steps | plan arrival equals the steps |
|---|---|---|---|---|
| BOARD moving | 3042 | 52.5 / 54.5 / 76.3 | all 2 | yes |
| BOARD speed 0 | 1534 | 52.7 / 54.4 / 73.6 | all 2 | yes |

**Dependence on the resize constant.** The server part alone is at least 40.7 ms (40.9 at speed 0).

| constant, ms | 0 | 4.7 | 7.5 | 8.5 | 9.0 | above 9.3 | above 35.5 |
|---|---|---|---|---|---|---|---|
| 1-step share, BOARD moving | 0.93 | 0.62 | 0.46 | 0.03 | 0.004 | 0 | 0, and 3-step decisions appear |

- **Correction:** report.md and fixcheck_1.md say 2 steps needs a constant above about 11.4 ms. Their own minimum (52.5 ms) gives 9.3 ms. The margin is 2.5 ms, not 0.4 ms.
- "All decisions take 2 steps" is a property of this resize at this pace. The back-to-back time (7.5 ms) or the PIL resize (4.7 ms) would make about half one-step. A slower resize inside the server would not change the result until it reached 35 ms.
- The HOLDS verdict depends on the constant less than the step count does. MIX, with 93% one-step delays, also has an interval against SIM inside +-10 pp. But the registered rule was applied only to the 2-step case, and a mixed delay was not run on the board.

**Time left out of the delay.**
- Network: median 6.9 ms, 95th percentile about 22 ms, maximum 460 ms moving and 659 ms at speed 0. Queue wait is 0 with one client.
- The round trip exceeded 100 ms in 107 of 3042 moving decisions and 76 of 1534 at speed 0. The time on the board stayed flat over the run (median 54.2-54.8 ms), so these spikes come from the link or the client machine.
- With the full round trip plus resize, 5.2% of moving decisions would take 3 or more steps, up to 11.
- Previous-frame encoding (19 ms) is left out because a live robot would have done it already. If that encoding and its resize were charged too, 37 of 3042 decisions would take 3 steps and the rest 2.
- Camera capture and actuation delay are not modelled.

**The environment really waited.** Policy calls are synchronous and the belt moves only in control steps. After every round trip above 100 ms the next decision still came exactly 8 steps later and the charged delay stayed 2, while wall time overran by up to 337 ms (moving). This is hardware in the loop, not a real-time run.

## 4. Is HOLDS informative?
Yes, moderately.
- **Units that differ:** 95 of 97 moving episodes end at a different time or place, but only 5 differ in success (86 succeed in both, 6 fail in both). The verdict rests on those 5.
- **Same policy twice in simulation** (stored E-0038 rows against SIM, other noise): 5 / 5, so 10 discordant units, net 0, [-6.2, +6.2] pp. So the board changes no more outcomes than a redraw of the noise does.
- **The 5 may be a lucky low count.** Shared noise does not explain it: MIX shares both noise and delay draws with SIM and still has 10. With about 10 discordant units and the same net loss of one, the interval would be about [-7.4, +5.4] pp, still HOLDS.
- **Could the margin be met trivially?** No (post hoc, normal approximation). With a true loss of 10 pp, HOLDS would appear in about 1-4% of runs. With no loss it appears in 93% at 5 discordant units and 73% at 10. With a true loss of 5 pp it still appears in about 30-40%. So HOLDS is good evidence against 10 pp and weak evidence against 5 pp.
- **Speed 0** is at ceiling in both arms (97/97). It shows no large static loss and nothing more, and must not be quoted as support for the moving result.
- **Cancelling effects are possible:** features +2.1 and delay -3.1 pp have opposite signs. Neither is resolved, and the delay interval reaches -9.3 pp.

## 5. Throughput
**Too wide to tell, not a shown difference.** The interval [0.72, 1.15] contains 1 and reaches below 0.8.
- The same policy run twice in simulation also fails this gate: SIM / stored rows gives [0.69, 1.43]. The gate cannot be passed at this size, because each failure adds 60 s: failures are 540 of 1202 s in BOARD and 480 of 1104 s in SIM.
- There is a hint that the board is slower (post hoc). On the 86 units both solve, BOARD takes 0.60 s longer on average [0.03, 1.27], with a median difference of 0; two units of about 16 s carry most of it. Against MIX it is 0.76 s longer [0.23, 1.44], while MIX against SIM is 0.04 s [-0.18, 0.33]. This points to the delay, not the features, and needs its own test.

## 6. Claims
**May be claimed**
- For this policy on M2 (target moves until touched, 10 cm/s), success within 60 s with the policy running on the Pi 5 + Hailo-8L is within 10 pp of simulation: 88/97 against 89/97, -1.0 pp [-5.2, +3.1]. The environment is simulated and waits for the board.
- First-grasp success also agrees within 10 pp.
- Decision time is 54.5 ms median and 76.3 ms maximum, including an 11.8 ms resize measured separately; that is 2 control steps.

**May not be claimed**
- That board and simulation are equal, that the loss is below 5 pp, or that any single task holds.
- That throughput agrees, or that the board is slower.
- Real-time operation, a target that keeps moving after touch, other speeds, or other policies.
- That delay or int8 features have no effect.
- That the simulated delay mix is right. It is 93% one-step and the board is 100% two-step under the registered formula; success merely did not separate them.

**What would bias the coming comparison of three policies on this setup**
1. **Unequal delay rules.** This policy is charged resize, encoding and head, but not network, queue, previous-frame encoding or capture. The other two need the same inclusions, at the same pacing. A delay taken from a round trip would penalise them; one without preprocessing would favour them.
2. **The old delay mix favours this policy.** Rows with `dd_mix 0.07` (E-0038, SIM, MIX) give it mostly one-step delays. Use the 2-step delay for the main comparison. Do not pick MIX's 91/97 because it is the highest.
3. **Board against GPU.** If only this policy runs on the board, the contrast also contains int8 features and the board path; B's interval (up to about 5-7 pp) is the uncertainty to carry.
4. **Reused units.** These 97 units were already used in E-0038 to E-0040, and this policy's result on them is known (88-91). Fresh units are needed for a confirmatory claim.
5. **An endpoint that forgives misses.** The bowl nearly stops once touched and 60 s allows retries: this policy succeeds on 88 units with 73 first grasps. Slow or retrying policies are treated gently. Register first grasp and time as well.
6. **Noise alone moves 10 of 97 units.** Expect at least that many discordant units between different policies, so an interval wider than here. Differences of a few points, and throughput ratios, will not be resolved at this size.
7. **The belt is paired only until contact.** Policies that arrive later meet another phase of the motion.
