# Preregistration — E-0039: does the int8 Hailo encoder redistribute which scenes succeed? (C-0055 confirmation)

**In plain words**: the board's int8 encoder and the float encoder it was built from give the same average success,
but a few scenes come out differently. We run every scene twice per encoder with independent noise and ask whether
the same scenes keep differing (a real encoder effect on those scenes) or the differences never repeat (noise). The
answer decides whether failure examples for corrective training must be collected with the deployed int8 encoder or
can come from the cheaper float / sim encoder.

- Type: discriminative
- Target claims: C-0055 (T-3)
- Depends on: E-0038 (feasibility, probes p1, p2: results/probes in E-0038)
- Source: scouts/261213-0640-G9b12 K2; gates Codex PARK moderate, Claude PARK moderate (dispositions.md there).
- Gates' shown (quoted, batch 261213-0640-G9b12): Codex: "None of the cited comparisons establishes independently repeated scene-level HEF-minus-float placement probability variance on the current Pi manipulation policy. C-0028's discordance is compatible with both zero and substantial persistent heterogeneity." Claude: "No source estimates Var_i of persistent HEF-minus-float scene success effects. C-0028's 13.3% discordance cannot separate V = 0.04 from 0, because V adds only about V/2 = 2 pp to expected discordance."
- Gates' open (the contribution): "Is V > 0.04 on fresh incumbent Spatial cells, and does it persist after representative calibration?"
- Question: is V = Var_i[p_HEF(i) - p_float(i)] above 0.04 on 210 fresh LIBERO-Plus Spatial cells for t2_ours_para_t?

## Premises (from E-0038, checked by measurement there)
- Float reference = x4dn3_raw.onnx, the exact input the HEF x4dn3.hef was compiled from (opt level 2, 1,536 LIBERO calibration frames); same preprocessing; cosine to the build reference 0.9999999 (p1 a).
- Identical-input replay HEF vs float: median first-chunk action error 0.018 action std (p1 b); the HEF is repeatable (cos 0.9999999).
- Same seeds reproduce a run exactly; changing the client seed or the reset seed each changes the trajectory without changing the cell's scene (p2 independence test, one cell).
- Dev slice (30 cells at init 40): D nonzero in 3/60 (cell, pair) values, all in pair 1; 0/30 cells with both nonzero; V_hat = 0 (p2).
- Time: screening chain HEF 2.6 s, float 8.6 s per execution; 840 executions about 1.3 board-h (p2).

## Machine-readable predictions
```predictions
- claim: C-0055
  metric: V_hat
  group: hef_minus_float
  direction: above
  threshold: 0.04
  why: "lower 95% bound above 0.04 = persistent scene-level redistribution of RMS > 20 pp; upper bound below 0.04 retires it"
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0055: the int8 encoder changes success probability by scene, V > 0.04 | many cells with D nonzero in both pairs and same sign; V_hat lower bound > 0.04 | D nonzero cells do not repeat across pairs; V_hat upper bound < 0.04 |
| Rival (noise + common shift): equal per-scene effect, outcome flips are rollout noise | — | E[D1*D2] = mean shift^2 only (about 0 at aggregate parity) |

## Design
- Units: 210 fresh cells = LIBERO-Plus Spatial panel tasks x 7 families x 30 (3 per base task per family where the panel allows; balanced over the 10 base tasks as clusters), at inits never used before in E-0029, E-0038 or the board panel (state the init list in the run manifest before running; no init 0, no init 40).
- Arms: HEF (x4dn3.hef on the Hailo-8L) vs float (x4dn3_raw.onnx, onnxruntime CPU on the Pi), same head t2_ours_para_t, NFE 4, E8, same server (E-0038 pi_policy_server38.py), fixed dispatch clock --dauto 0 --d 2 (isolates the encoder from its compute time; this experiment makes no timing claim).
- Pairs: per cell 2 independent pairs r = 1, 2; pair r uses its own client seed and its own reset seed, identical across the two arms within the pair; seeds per (cell, pair) derived from seed 20261213 and written in the manifest before running. Chain order and cell order randomized (seed 20261213). One board job at a time; the 4 chains (HEF r1, float r1, HEF r2, float r2) run one after another.
- Chain: E-0031 round-2 screening chain (GPU EGL render on gs09, persistent workers), both arms on it.
- Stage 2 (only if WIN): the same 210 cells x 2 pairs with a HEF rebuilt with representative policy-visited calibration frames (the gates' "persists after representative calibration"), vs the same float draws; budget charged below. Not run on KILL or inconclusive.
- Strongest simple baseline / rival: noise plus a common shift (above). Known-answer test: simulate cells with planted persistent flips (V = 0.08) and with pure noise (rate 0.05) through the scorer; it must return lower bound > 0.04 and upper bound < 0.04 respectively.
- Seeds: as above (the unit of replication is the cell, 210 cells x 2 pairs).

## Metrics
- Primary: V_hat = mean over cells of D_i1 * D_i2, D_ir = Y_HEF,ir - Y_float,ir (binary success at the 282-step cap); 95% interval by task-cluster bootstrap (10 base tasks, 20,000 draws, seed 20261201; all four outcomes of a cell kept together).
- Secondary: rate of cells with both D nonzero, and with both nonzero and the same sign; per family and per task V_hat; aggregate HEF - float success; within-arm flip rates between pairs; for every cell with both D nonzero: step counts, first divergent decision, gripper and placement events.
- Breakdown: family, base task.

## Decision rule (outcome -> next action)
| Outcome | Interpretation | C-0055 | Next |
|---|---|---|---|
| lower 95% bound of V_hat > 0.04 | int8 deployment reshuffles solvable scenes | supported (stage 1) | stage 2 (calibrated HEF); corrective-data qualification moves to the deployed HEF |
| upper 95% bound < 0.04 | no large persistent scene effect | refuted | keep sim / float failure mining (E-0032 practice); T-3 records that the encoder is not a source of scene-level board-sim gap |
| interval spans 0.04 | inconclusive | stays open | report; no further runs without a new reason |
If the bootstrap is degenerate (every cell product 0), report V_hat = 0, the rule-of-three upper bound on the both-nonzero rate, and the bound V <= P(both D nonzero); the decision uses the bootstrap upper bound only if it is non-degenerate, else the analytic bound (stated here before data): V_upper = 3/210 = 0.0143 when 0 cells have both D nonzero.

## Budget
- Board: stage 1 840 executions, about 1.3 h (screening chain) plus startup; stage 2 about 0.9 h more. Cap 4 board-h in all.
- GPU: gs09 GPUs for render only (2 GPUs, < 4 GPU-h). Wall: within 4 h for stage 1.

## Pseudocode
```
cells = fresh_cells(seed=20261213)  # 210, manifest written first
for (arm, r) in shuffled([(hef,1),(float,1),(hef,2),(float,2)]):
    run_chain(arm, cells, client_seed[cell,r], reset_seed[cell,r], dauto=0, d=2)
D[i,r] = Y[hef,i,r] - Y[float,i,r]
V_hat = mean(D[:,1]*D[:,2]); CI = cluster_bootstrap(task, 20000, 20261201)
```
