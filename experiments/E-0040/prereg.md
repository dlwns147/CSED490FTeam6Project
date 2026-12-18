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

```predictions
- {role: win, metric: rule_holds, group: BOARD, vs: SIM, direction: above, threshold: 0.5}
- {role: kill, metric: rule_gap, group: BOARD, vs: SIM, direction: above, threshold: 0.5}
```
