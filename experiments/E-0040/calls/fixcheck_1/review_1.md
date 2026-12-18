# Review 1 of E-0040 (design review, Claude Opus subagent)

Verdict: **5 blocking issues.** All are fixable within hours and inside the registered budget, without adding units or seeds.
Numbers marked [calc] were computed for this review from stored rows (E-0038 `out/full`, E-0029 `results/g379`); no experiment was run.

## 1. The delay rule is ambiguous, and parallel clients make the board look faster than it is
**Wrong.** The prereg says "a decision's real round trip is converted to steps as in E-0031". E-0031 does not use the round trip: the client uses `ceil((NPU-now + head ms)/50)`, leaving out network, queue, previous-frame encoding and image resize. The two readings give different experiments. From 3418 board decisions of E-0029 [calc]:

| quantity converted | median ms | 1 step | 2 steps |
|---|---|---|---|
| NPU-now + head (the code) | 49.5 | 0.55 | 0.45 |
| full round trip (the prereg text) | 76.4 | 0.00 | 0.996 |

The median sits on the 50 ms step edge, so a few ms matter: adding 3 ms for work the code leaves out cuts the 1-step share from 0.55 to 0.34 [calc]. E-0031 measured a 1-step share of 0.70-0.74 with one client and 0.93-0.98 with eight, because the head runs faster under back-to-back requests. The simulated mix is 0.93 (`dd_mix 0.07`), which is the eight-client value. The prereg reduces clients only "if queueing or load changes the delay distribution", but names no reference. Compared with the simulated mix, the eight-client chain passes and hides the problem.

**Flip.** HOLDS with eight clients, GAP or OPEN with one. A robot has one client.
**Bound.** 2-step decisions are 7% in sim (208 of 2791 moving OURS decisions [calc]), about 26-45% with one client, and about 100% if the round trip is used. If the extra 2-step decisions cost 6 units of 97, B moves by -6.2 pp, enough to change the verdict.
**Fix.**
- Run the primary BOARD arm with one client. The 97 moving OURS episodes took 968 s of summed process time in E-0038 and the speed-0 ones 648 s [calc], so this should fit in 3 board-h; confirm in the smoke.
- Register the formula: `steps = max(1, ceil((NPU-now + head + on-board pre/post-processing)/50 ms))`. Measure the two-camera resize once on the Pi and add it as a constant. Exclude SSH network, queue wait and previous-frame encoding, and say so.
- Log every component per decision and report the step shares, including the share if the full round trip were used.

## 2. The stored sim rows are not a matched comparator
**Wrong.** Beyond the board itself, BOARD and the stored rows can differ in three ways:
- **Flow noise:** sim draws from the torch stream (`torch.manual_seed(seed+ep)`, on the GPU). The board server draws from numpy, keyed by (seed, episode, decision). The same unit therefore gets different noise.
- **Renderer:** E-0038 used NVIDIA EGL. The E-0031 reference chain uses CPU rendering, and E-0031 found that GPU and CPU rendering give different action chunks in 10 of 10 cells. The prereg does not name a renderer.
- **Runner:** E-0040 merges two runners. The 10-unit drift check has no pass criterion and no consequence, and re-running the old sim code would not test the merged runner.

**Flip.** A difference caused by the renderer or the merge is reported as a board GAP. Noise differences can also turn a true HOLDS into OPEN.
**Bound.** No same-policy noise repeat exists. The nearest proxy, OURS vs N (a different head) on the same moving units, has 11 discordant units of 97 [calc]. With 5.7% discordance each way and a true B of 0, the registered interval gives HOLDS only about 62% of the time; at 3% each way, about 91% [calc]. So the +-10 pp rule is reachable, but depends on removing avoidable discordance.
**Fix.** Re-run SIM on all 97 units, moving and speed 0, with the merged runner, and make this the registered comparator:
- same renderer and same flags as BOARD;
- same job grouping (seed 13000 + 100*task + init0, episode index 0-9), because the belt's random stream depends on it;
- flow noise drawn with the server's key, `default_rng([seed*1000003+ep, decision])`, in place of `torch.randn`.

The stored rows become a drift report only. Expected cost is well under 1 GPU-h.

## 3. A gap cannot be attributed, and the feature check it relies on does not exist
**Wrong.** BOARD differs from SIM in both features and delay. SIM ran with `npu=0`, the float GPU encoder, so int8 error is absent from it. GAP then requires finding "whether features or delay cause it", which this design cannot do. The sanity test also cites "E-0029's parity record" for features; E-0029's report, prereg and audit contain no feature comparison.

**Flip.** With GAP, the next step (requantize, or cut latency) is a guess. With HOLDS, a feature loss and a delay gain may cancel.
**Bound.** Features -7 pp and delay 0, or features 0 and delay -7 pp, give the same B and opposite actions.
**Fix.** Add one arm, **BOARD-MIX**: board encoder and head, but with the delays drawn as in sim (`--dauto 1 --dd_mix 0.07`, same seeds), 97 moving units. The runner already lets `dd_mix` override the measured delay with the Pi policy, so this is a flag. Its delays are not measured, so it may use parallel clients.
- BOARD-MIX - SIM = features and on-board arithmetic. BOARD - BOARD-MIX = delay. Report both with intervals, as secondary results.
- Replace the parity sanity test with a defined one: at least 50 stored frames from moving episodes through the board and the float encoder; report cosine similarity and the action-chunk difference at equal noise.

## 4. HOLDS and GAP can both be true
**Wrong.** HOLDS needs the interval inside (-10, +10). GAP needs its upper bound below 0. An interval such as (-8, -1) meets both, so the win row and the kill row both fire, and their actions contradict each other.

**Flip.** The same data allow "sim may stand in for the board" and "no further dynamic claim".
**Bound.** 4 units lost and 0 gained, in four different tasks, gives B = -4.1 pp [-8.2, -1.0] [calc]: both rules true.
**Fix.** Register four exclusive outcomes, checked in this order:
1. **GAP**: upper bound < 0 and lower bound <= -10. Action as registered, using the issue 3 contrasts.
2. **SMALL LOSS**: upper bound < 0 and lower bound > -10. Sim may be used for screening, but every dynamic number carries the measured offset.
3. **HOLDS**: interval inside (-10, +10) and containing 0.
4. **OPEN**: everything else, including a board that scores higher.

Make `rule_holds` and `rule_gap` in the predictions block follow these definitions.

## 5. The HOLDS action claims more than is measured
**Wrong.** HOLDS lets "the simulated board stand in for the board in dynamic screens". What is measured is one policy, one motion family (the target moves until touched), one belt speed and success within 60 s. That endpoint forgives missed grasps, because the policy can retry. The rival mechanism is about lost first grasps, which are only secondary. The environment is also paused while the Pi computes, so this is hardware in the loop, not real-time operation.

**Flip.** HOLDS on success can coexist with a clear loss in first grasps and time, the quantities behind the project's throughput claims.
**Bound.** In sim, 93 of 97 first closes work. If the board dropped to 78 of 97 and 12 of the 15 extra misses recovered, success would fall by only about 3 pp, while first grasps fell by 15 pp.
**Fix.**
- Limit the HOLDS wording to: "for this policy on M2 (target moves until touched, 10 cm/s), success@60 s with the policy running on the Pi 5 + Hailo-8L is within 10 pp of simulation; the environment is simulated and waits for the board".
- Allow sim to stand in for first-grasp or throughput claims only if those also agree. Register now: first-close success difference with its interval inside (-10, +10) pp, and a BOARD/SIM throughput ratio with its interval inside (0.8, 1.25). Use E-0038's audit definition of a working first close (bowl rises > 3 cm within 4 s).
- No statement about TurboVLA or pi0.5, which are not run here.

## Checked, not blocking
- 97 units are enough for the +-10 pp rule once issue 2 is fixed; no more units are needed.
- The speed-0 arm is at ceiling in sim (97/97). It can show a static loss on the board but not a gain; report it as description.
- E-0038's code has no uncommitted changes and no committed changes since its launch commit, so code drift in the old runner is not a concern. The merged runner is (issue 2).
