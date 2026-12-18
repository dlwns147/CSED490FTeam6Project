# E-0040 — Moving targets with the real Pi 5 + Hailo-8L in the loop: does the simulated board hold? (project track, G-5/G-7)

- Id: E-0040
- Track: project. Runs on: pi5-hailo8l (encoder and head on the board, environment on gs09), compared with the same units in sim.
- Gap: every dynamic-target number so far (E-0033, E-0034, E-0038) uses a simulated board: GPU encoder and a drawn one-to-two-step delay. The board-vs-sim gap (T-3) was only measured on static suites. This is not the E-0038 board stage (that needed GO) and makes no claim against TurboVLA.
- Estimand: B = success@60 s (board) - success@60 s (sim) for the method in use (t2_ours_para_t with the 9.5M int8 encoder) on E-0038's M2 moving units, paired by unit.
- Hypothesis: int8 features and real delays cost little: B within +-10 pp.
- Rival mechanism: int8 feature error or delay spikes hurt more when a grasp must be timed, so the board loses grasps that sim keeps.
- Arms: BOARD moving; BOARD speed 0; SIM = the E-0038 OURS rows of the same units, with a re-run of 10 units as a drift check.
- Code change: small: E-0038's environment and success check joined to the E-0031 board client and seeded threaded server.
- Units: the 97 M2 units and seeds of E-0038, each moving and at speed 0 (194 board episodes).
- Interval: two-sided 95% bootstrap of paired units stratified by task (20k, seed 20261201), five tasks as a fixed panel; per-task values reported.
- Rule: HOLDS if the interval of B lies inside (-10, +10) pp; GAP if its upper bound < 0; else OPEN.
- Secondary: measured decision latency (median, p95, max) and delay in control steps against the simulated mix; first-grasp success; throughput; failures found on the board only.
- Sanity test: same image and seed give the same action chunk twice on the board; board and sim features agree as in E-0029's parity record; 5 static Spatial episodes succeed as in E-0029.
- Board rules: one board job at a time (D-006); free space checked first (3.2 GB free on 2026-12-18); access values never written to a tracked file or log; files added to the Pi are removed at the end.
- Timing: the clock is the environment's control step. A decision's real round trip is converted to steps as in E-0031; if queueing or gs09 load changes the delay distribution, use fewer clients.
- Budget: <= 3 board-h, <= 2 GPU-h.
- Actions: HOLDS -> the simulated board may stand in for the board in dynamic screens. GAP -> find whether features or delay cause it before any further dynamic claim. OPEN -> report it; dynamic claims stay "simulation".
- Scope: the target moves until it is touched (E-0038).

- Revision after review_1 (2026-12-18, before any registered data; overrides conflicting lines above). All five issues accepted:
  (1) DELAY: the primary BOARD arm runs one client. Steps = max(1, ceil((NPU-now + head + on-board pre/post-processing) / 50 ms)), with the two-camera resize on the Pi measured once and added as a constant. Network, queue wait and previous-frame encoding are left out, and every component is logged; the step shares under the full round trip are reported beside it.
  (2) SIM is rerun on all 97 units, moving and speed 0, with the merged runner: same renderer, flags and job grouping as BOARD, flow noise from the board server's key (seed*1000003 + episode, decision). This is the comparator; the stored E-0038 rows are a drift report only.
  (3) Added arm BOARD-MIX (97 moving units, parallel clients allowed): board encoder and head with the simulated delay draws (--dauto 1 --dd_mix 0.07). BOARD-MIX - SIM = features and on-board arithmetic; BOARD - BOARD-MIX = delay; both secondary, with intervals. The feature check is >= 50 stored frames of moving episodes through the board and the float encoder: cosine similarity and action-chunk difference at equal noise (the "E-0029 parity record" named above does not exist).
  (4) OUTCOMES, exclusive, in this order: GAP if the upper bound of B < 0 and the lower bound <= -10 pp; SMALL LOSS if the upper bound < 0 and the lower bound > -10 pp; HOLDS if the interval lies inside (-10, +10) pp and contains 0; else OPEN. rule_holds = 1 only for HOLDS, rule_gap = 1 only for GAP, both 0 for SIM. Action for SMALL LOSS: sim may screen, and every dynamic number carries the measured offset.
  (5) CLAIM: "for this policy on M2 (target moves until touched, 10 cm/s), success@60 s with the policy running on the Pi 5 + Hailo-8L is within 10 pp of simulation; the environment is simulated and waits for the board". Sim may stand in for first-grasp or throughput statements only if those agree too: first-grasp difference inside (-10, +10) pp and BOARD / SIM throughput ratio inside (0.8, 1.25). First grasp uses E-0039's label (3-step closed command, no time window), because E-0039's review showed that the 4 s window counts second attempts. Nothing is said about TurboVLA or pi0.5.
  Known before the run (review_1, from E-0029 decisions): with one client the board gives a one-step delay in 55-74% of decisions, against 93% in E-0038's simulated mix, so E-0038 may have flattered OURS.

- The registered verdict is the one code/analyze.py writes, recomputed by the audit; scripts/score.py (14b8358) marks single-row rule metrics "invalid" and is not used (as E-0039).

- Decisions after the interim exec_1 report (2026-12-18, before any registered unit): (1) the resize constant is the client's own resize, timed on the Pi at robot pace (11.8 ms), because that is the preprocessing the policy was validated with; a faster resize changes the features and would be a separate test. With it nearly every decision takes 2 steps, against 93% one-step in the simulated mix: that difference is what BOARD - BOARD-MIX measures. (2) BOARD requests are paced at no more than 20 Hz (--pace 1), since that is the spacing a robot would give (the resize is slower at that spacing, 11.8 against 7.5 ms; the policy server is faster, 54.0 against 62.6 ms; the delay is 2 steps either way). (3) The throughput bounds (0.8, 1.25) stay: failing them only withholds the throughput statement. (4) The feature and chunk checks have no threshold and are reported as measured: median cosine 0.9986, minimum 0.9947 over 144 moving frames.

```predictions
- {role: win, metric: rule_holds, group: BOARD, vs: SIM, direction: above, threshold: 0.5}
- {role: kill, metric: rule_gap, group: BOARD, vs: SIM, direction: above, threshold: 0.5}
```

- Fix-checked: fixcheck_1, sha256 30138249f8565ca32201ff2e6370610260756e45dd4951b09770c9ccea472392 (this line added after it)
