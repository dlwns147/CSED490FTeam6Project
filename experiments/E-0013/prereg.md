# Preregistration — E-0013: matched-frame Hailo-8L replay of E-0010's reset decision (board diagnostic; Codex rounds 25 / 27)

- Type: diagnostic (hardware transfer of a plan-level result; no closed-loop qualification). Target claims: C-0003, C-0018.
- Question: does the reset-level name response of the E-0010 heads survive the deployed visual features (int8 x4dn3 HEF on the Hailo-8L, both views)?

## Design
- Frames: the locked g345 P-REACH panel (Object, 10 tasks × init 35-49 × layouts 0 / 1; 272 geometry-eligible), both camera views encoded on the real Pi 5 + Hailo-8L (rt_gate/pi_hef_panel.py through npu_server, the same HEF as deployment), features scaled by the head's Is.
- Heads: frozen BCall, E-0010 ρ1 (t2_obj_hmix_r1.pt), E-0010 UNP (t2_obj_hmix_unp.pt); float head on GS11 with HEF features (identical weights to the deployed CPU head); 4 common flow-noise draws, NFE4; scoring = P-REACH (rt_gate/analysis/p_reach.py, REACH_HEF=...), paired with the float-feature result on the same frames.
- Runs after Q-Pi40 completes (the Pi runs one job at a time).

## Decision rule (per layout)
- **Transfers:** UNP H ≥ 0.75 with lower bound > 0.50, C_plan ≥ 0.60, and C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0, on HEF features.
- **Does not transfer:** UNP C_plan on HEF upper bound < 0.60 while the float result on the same frames passes.
- Otherwise inconclusive. Reported: float − HEF C_plan per head and layout, per-frame hit discordances, mean feature error (HEF vs. float), NPU time per frame.
- A pass licenses nothing beyond hardware transfer of the reset decision (E-0010 failed its closed-loop gate).
