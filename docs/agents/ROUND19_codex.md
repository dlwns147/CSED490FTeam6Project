**Latest board decision — keep NFE4.** Q-1STEP-PI stage 1 reproduced the timing gain, but NFE1 won 9 paired cells and lost 18. Its success difference was **−8.6 percentage points [−18.1, +1.0]**. The interval crosses the registered −5-point margin, so the verdict is **inconclusive**.

**Largest unresolved board failure — position swaps.** BCall scored **0/30 on each of Spatial, Object and LIBERO-10**. Spatial has the largest demonstrated teacher gap, 0/30 versus π0.5’s 14/30 on the same cells. The board lifted the target bowl in 83% of Spatial swaps and left it a median 23.7 cm from the plate. On Object swaps it never lifted the target, and on LIBERO-10 swaps it lifted the tracked target in 10%. Those observations distinguish placement from pickup as failure sites. They do not establish a shared cause.

**Next free board hours — after Q-Pi39 and P-USE HEF replay.** Q-Pi39 started at 21:13 UTC for 210 episodes. As a rough planning analogue, g332 took about seven hours for 210 longer LIBERO-10 episodes. Equal throughput would put the Q-Pi39 handoff near **04:13 UTC on Dec 2**. Spatial episode duration can differ, and the P-USE duration is unspecified, so there is no firm UTC start for an uncommitted run. P-CONF and P-DCAD are at their GS11 sim gates. The queue gives P-CONF priority if both qualify.

### Observation — what stage 1 measured

| g332, same 105 LIBERO-10 cells at init 2 | NFE1 | NFE4 | NFE1 − NFE4 |
|---|---:|---:|---:|
| Success | 53/105 | 62/105 | −9 cells |
| Own wins on discordant pairs | 9 | 18 | −9 cells |
| Failures without lift / after lift | 23 / 29 | 19 / 24 | +4 / +5 |
| Median steps among successes | 242 | 243 | −1 |
| Median encode-now / encode-prev | 15.8 / 19.2 ms | 15.8 / 19.2 ms | 0 / 0 ms |
| Median head / round trip | 11.9 / 57.2 ms | 31.2 / 76.4 ms | −19.3 / −19.2 ms |
| Two-step decisions / mean selected delay | 0% / 1.000 | 24.5% / 1.245 | −24.5 points / −0.245 steps |

The board establishes a **net** trade-off. The faster controller returned its chunk about 19 ms sooner and completed nine fewer tasks on this panel. The harness selects delay from encode-now plus head time. An NFE1 decision can therefore receive a one-step delay even though its median round trip exceeds 50 ms. The timing gate reproduced in rollouts, with a smaller change in threshold crossings than stage 0’s 45.9-point change.

Claude’s prediction crossed its **pre-registered point-estimate falsifier** of less than −5. That call stands. The reported interval also contains the predicted 0 to +1 range, so stage 1 did not statistically exclude that range. The deployment rule and the prediction rule answer different questions.

### Research gap — the missing board comparison

Let \(S_{1,F}\) and \(S_{4,N}\) denote episode success under the two native controllers. Let \(S_{1,M}\) denote NFE1 under a scheduler matched to NFE4’s delivery timing. In percentage points,

\[
\underbrace{S_{1,F}-S_{4,N}}_{\text{observed }-8.6}
=
\underbrace{(S_{1,F}-S_{1,M})}_{\text{benefit of faster delivery at NFE1}}
-
\underbrace{(S_{4,N}-S_{1,M})}_{\text{benefit of four steps at matched timing}}.
\]

**Stage 1 measured neither component separately.** If faster delivery helps, the point estimate implies that the matched-timing solver benefit exceeds the delivery benefit by 8.6 points. Even the sign of the delivery benefit on this panel is unmeasured. Thus “the delay term is small” and “the solver cost is evidently larger than 0–2 points” are hypotheses. The 24.5% is a fraction of **decisions**. A single late decision can change a grasp and every subsequent state in an episode. Also, g316 used a different head, suite and motion condition, and did not measure fixed \(d=1\). Its slope cannot identify a Pi-specific penalty or a LIBERO-10 delay benefit.

### Hypothesis — choose solver depth by the value of meeting the next control tick

**One card:** Before starting the head, choose NFE1 only when its earlier delivery has greater expected value for **terminal task success** than the extra integration at NFE4. Keep the frozen checkpoint. This tests a different proposition from g316’s teacher-nearest-action scheduler, which ran all three solvers at fixed delay.

**Theory.** At dispatch, let \(x\) contain the measured encode time, queue contents, time to the next control tick and current robot state. For depth \(k\), estimate \(P_k(d\mid x)\) from decision-level board timings. Let \(V_k(x,d)\) be the probability of eventual success when the queued prefix runs for \(d\) ticks, the depth-\(k\) chunk executes, and the incumbent NFE4 controller resumes. Choose the depth with the larger \(\sum_d P_k(d\mid x)V_k(x,d)\). Both terms are in units of success probability, so the rule needs no arbitrary price per millisecond. It can legitimately choose NFE4 everywhere.

### Falsification → Minimal PoC → Board

| Stage | Cheapest decisive test | Decision |
|---|---|---|
| **Timing replay, zero new board hours** | Replay the g332 dispatch and queue records through the actual scheduler on GS11. Using only information available before the head starts, predict each depth’s delivery tick on held-out tasks. Verify the observed 24.5% and 0% rates, the round-trip distributions, and which queued commands actually execute. The supplied medians alone cannot do this. | Stop before policy fitting if the records cannot reconstruct command delivery or if pre-dispatch information gives no reproducible separation in deadline-crossing risk. |
| **Paired continuation probe on GS11** | On fresh LIBERO-10 snapshots sampled across predicted crossing risk, preserve the queued prefix and gripper state. Use the same flow noise in three continuations: native NFE1, NFE1 with NFE4’s sampled delivery schedule, and NFE4 on that same schedule. Change one dispatch, then resume NFE4 to termination. Estimate both contrasts above by risk stratum, holding tasks out when fitting the decision rule. | Advance only if the held-out estimates identify a stratum favoring NFE1 and a frozen rule improves closed-loop success over fixed NFE4 in fresh, whole-episode timing replay. A gain in action similarity alone earns no board slot. |
| **Board decision after existing commitments** | Interleave the frozen rule and fixed NFE4 on identical fresh cells, with randomized order and matched head/HEF hashes. Record selected depth, actual delivery tick, action age, round-trip p95 and episode success. Include the selector’s own runtime. | Proposed promotion gate: paired success gain **≥5 points with 95% lower bound >0**, and p95 round trip no higher than NFE4. Otherwise retain NFE4. |

The first probe asks whether the scheduler can predict **which action will reach the robot a tick earlier**. The paired continuation then asks whether that tick changes the outcome enough to pay for reduced solver depth. Those are the two quantities the failed delay mixture treated as known.