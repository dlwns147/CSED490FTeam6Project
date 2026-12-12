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
- Question: on a fixed panel of 210 fresh LIBERO-Plus Spatial scenes, is V = Var_i[p_HEF(i) - p_float(i)] (the across-scene variance of the incumbent's HEF-minus-float success probability, success by the 282-step cap, fixed dispatch) above 0.04?
- Scope (review 1 issue 3): the verdict updates C-0055 only for t2_ours_para_t, x4dn3.hef vs x4dn3_raw.onnx, fixed dispatch, 282-step cap, this panel. It does not by itself qualify or disqualify float / sim as a corrective-data source: WIN opens a direct comparison of the failures each source finds; KILL removes encoder-level scene redistribution as a reason to run that comparison.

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
- Units: the fixed panel `manifest/panel.json` (sha256[:16] 6b5f1932763a6f57, probe p1): 210 unique (board-panel variant task, init) scenes, 30 per family, 21 per base task; 190 distinct variant tasks, 20 of them with two different fresh inits (the exact 30 x 21 layout cannot be met with one init per task: 15-30 panel tasks per base task); inits from 1-49 excluding 0 and 40; seeds per scene and pair in the manifest (840 distinct values); equal weights; expected keys manifest/result_keys.json. Every scene needs all four outcomes (HEF r1, float r1, HEF r2, float r2); missing keys and cap terminations are recorded separately; any missing outcome -> no verdict (rerun only the missing keys, same seeds).
- Arms: HEF (x4dn3.hef on the Hailo-8L) vs float (x4dn3_raw.onnx, onnxruntime CPU on the Pi), same head t2_ours_para_t, NFE 4, E8, same server (E-0038 pi_policy_server38.py), fixed dispatch clock --dauto 0 --d 2 (isolates the encoder from its compute time; this experiment makes no timing claim).
- Pairs: per cell 2 independent pairs r = 1, 2; pair r uses its own client seed and its own reset seed, identical across the two arms within the pair; seeds per (cell, pair) derived from seed 20261213 and written in the manifest before running. Chain order and cell order randomized (seed 20261213). One board job at a time; the 4 chains (HEF r1, float r1, HEF r2, float r2) run one after another.
- Chain: E-0031 round-2 screening chain (GPU EGL render on gs09, persistent workers), both arms on it.
- No stage 2 (review 1 issue 4: removed). The calibration-persistence half of the gates' open question stays open; it needs its own held-out paired comparison with a rebuild matched to the original build (1,536 frames, opt level 2) and is not part of this prereg.
- Strongest simple baseline / rival: noise plus a common shift (above). Fixtures for the locked analyzer `code/score39.py` (built and run in probe p1: results/probes/p1.md, p1_fixtures.json): homogeneous noise (rate 0.05, V = 0) -> KILL; constant nonzero shift (every scene d = -0.2, V = 0) -> not WIN; diffuse V = 0.08 -> WIN; concentrated V = 0.08 (17 deterministic flips in one task, balanced signs) -> report its WIN rate; all-zero products -> KILL by the stated bound; (+1,-1) gives a negative product, (+1,0) zero; incomplete data -> no verdict; interval touching 0.04 -> inconclusive. Each fixture over 200 simulated panels: report WIN / KILL / inconclusive rates and interval coverage.
- Timing check (review 1 issue 5): every execution logs request tick, applied-action tick, executed chunk length, holds, cap termination, first-chunk actions, gripper and placement events; the smoke shows identical applied-action tick schedules for HEF and float on the same scene and seed; probe p1 reads the p2 traces of the capped cases (Objec_t1947, Robot_t432, Senso_t1463) for the same fields.
- Seeds: as above (the unit of replication is the cell, 210 cells x 2 pairs).
- Operating characteristics of the locked analyzer (probe p1, 200 simulated panels per fixture on this layout): homogeneous noise V = 0: KILL 199/200, coverage 0.96; constant shift d = -0.2 (V = 0): WIN 0, KILL 114/200, inconclusive 86; concentrated V = 0.08 (17 flips in one task): WIN 200/200; diffuse V = 0.08 at p = 0.5 (worst case): WIN 47/200, inconclusive 153, KILL 0. So the design can decide on noise-like data (the dev slice pattern) and on concentrated effects, never KILLs a true V = 0.08, but is likely inconclusive for a diffuse effect at p = 0.5; an inconclusive result is reported as such and does not justify more units (a larger panel is a new prereg with its own value case).
- Logging (review 1 issue 5): run with code/rt_eval_exp39.py (records request, applied and next-request ticks per plan and the cap flag); the launch call makes E-0039 copies of the E-0038 server / chain scripts, and the smoke shows identical applied-tick schedules for both arms on one scene and seed. Measured in probe p2 (12 executions, per-plan logs): request ticks 8k and applied ticks 8k+2 identical for HEF and float in every (cell, pair) over the common prefix.
- Dispatch validity on the scored runs (review 2 issue 1): score39.py reads every execution's DECL log; for each (scene, pair) the HEF and float applied-tick lists must be identical over their common prefix and every applied tick must equal request tick + 2. Any scene-pair that fails is a dispatch fault: it is listed, its four keys are rerun with the same seeds after the fault is fixed, and until then the panel is incomplete -> no verdict. A verdict (WIN, KILL or inconclusive) is issued only when all 420 scene-pairs pass this check, so no V_hat contribution can come from a timing difference.

## Metrics
- Primary (review 1 issue 1, centered): V_hat = mean_i(D_i1 D_i2) - mean_i(D_i1) * mean_i(D_i2), D_ir = Y_HEF,ir - Y_float,ir (success by step 282). 95% interval (review 1 issue 2: fixed panel, not sampled tasks): bootstrap of scenes stratified by base task (21 per task resampled within task, all four outcomes of a scene together), 20,000 draws, seed 20261201, both terms recomputed per draw. The charter's task-cluster bootstrap is reported as a secondary interval (population over tasks), not the decision.
- Secondary: rate of cells with both D nonzero, and with both nonzero and the same sign; per family and per task V_hat; aggregate HEF - float success; within-arm flip rates between pairs; for every cell with both D nonzero: step counts, first divergent decision, gripper and placement events.
- Breakdown: family, base task.

## Decision rule (outcome -> next action)
| Outcome | Interpretation | C-0055 | Next |
|---|---|---|---|
| lower 95% bound of V_hat > 0.04 | int8 deployment reshuffles solvable scenes on this panel | supported | scout a direct comparison of failures mined under HEF vs float; calibration persistence prereg |
| upper 95% bound < 0.04 | no large persistent scene effect | refuted | encoder-level redistribution retired as a reason for HEF-specific failure mining; T-3 records it |
| interval spans 0.04 | inconclusive | stays open | report; no further runs without a new reason |
If the bootstrap is degenerate (every scene product 0), the KILL uses the bound V <= E[d^2] <= P(both D nonzero) with the rule-of-three upper bound 3/210 = 0.0143 (valid because the two pairs use independent client and reset seeds per scene, the conditional independence the smoke checks).

## Budget
- Board: 840 executions, about 1.3 h at measured mean lengths, up to 2.75 h if all reach the cap (review 1 projection), plus startup. Cap 4 board-h.
- GPU: gs09 GPUs for render only (2 GPUs, < 4 GPU-h). Wall: within 4 h for stage 1.

## Pseudocode
```
cells = load('manifest/panel.json')  # frozen by probe p1 before lock
for (arm, r) in shuffled([(hef,1),(float,1),(hef,2),(float,2)]):
    run_chain(arm, cells, client_seed[cell,r], reset_seed[cell,r], dauto=0, d=2)
D[i,r] = Y[hef,i,r] - Y[float,i,r]
V_hat = mean(D1*D2) - mean(D1)*mean(D2); CI = stratified_bootstrap(by=task, 20000, 20261201)  # code/score39.py -> results/verdict_record.json
```

## Review dispositions
- Review 1 issue 1: accepted — centered estimand in Metrics; constant-shift fixture must not WIN.
- Review 1 issue 2: accepted — fixed panel, bootstrap stratified by base task; concentrated and diffuse fixtures with WIN/KILL rates and coverage run in probe p1 before lock.
- Review 1 issue 3: accepted — Scope line: the verdict is about encoder heterogeneity on this panel; data-source qualification needs its own comparison.
- Review 1 issue 4: removed — stage 2 deleted.
- Review 1 issue 5: accepted — tick and event logging, smoke shows identical applied-action schedules; p1 reads the capped p2 traces.
- Review 1 issue 6: accepted (probe p1 done: panel, keys, scorer, fixtures) — panel frozen in manifest/panel.json by p1 (counts by base task x family, unique keys, 840 result keys), scorer score39.py and results/verdict_record.json named, incomplete data -> no verdict.
- Review 2 issue 1: accepted — timing replay (3 capped dev cells x 2 arms x 2 pairs on the E-0039 chain with per-plan tick logging) run as probe p2 before lock. Result (results/probes/p2.md): request ticks 8k and applied ticks 8k+2 identical across arms in all 6 (cell, pair) on the common prefix; 11/12 outcomes reproduce E-0038 p2 exactly; capped episodes end mostly with a bowl released 3-11 cm from the plate (not scored by the env predicate) — endpoint stays success by step 282.
