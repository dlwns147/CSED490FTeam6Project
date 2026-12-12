# E-0039 smoke (call 1, 2026-12-13). Code hash (experiments/E-0039/code, sha256 of sorted file hashes, 16 hex): 20b7af09e31e445d
Runs: E-0039-smoke2 (gs09 dlimp GPUs 0,1 render, Pi 5 + Hailo, one board job at a time; 6 chains, wall 366 s, rc 0; first launch E-0039-smoke not started: host mkdir denied). Scenes: Backg_t15_i49 and Robot_t270_i26 (panel scenes), both arms, both pairs with the manifest seeds; plus ref chains (pair 1). Details: results/smoke/analysis.md, manifest.md.

## Sanity test (identical applied-tick schedules across arms) — expected: identical on the common prefix; request ticks 8k, applied = request + 2
Actual: 4/4 (scene, pair): applied-tick lists identical and request-tick lists identical across HEF and float; all 8 executions request = 8k and applied = request+2, holds = 2 (analysis.md). Tolerance: exact. PASS.

## Production scorer on 2 units (finalize.sh smoke -> collect39.py -> score39.score, then scripts/score.py --results results/smoke)
8/8 keys present, 0 dispatch faults, all D = 0 (all 8 executions succeeded, t 74-82), decision "inconclusive" with V_hat 0.0 interval [0,0] (n = 2 scenes; degenerate rule needs n = 210, so inconclusive is the code's answer on this 2-scene panel). scripts/score.py: verdict "none", problems [] (the prereg's registered predictions row has no `role`, so score.py has no win / kill row to show; see manifest.md). per_unit.jsonl, metrics.json, verdict_record.json, executions.jsonl, outputs.jsonl in results/smoke.

## Reference match (unmodified E-0038 runner rt_eval_exp31.py sha256[:16] 3df9335454519569, same chain scripts / Pi server / seeds / dtype, pair 1, both arms, 2 scenes)
- Model revision / precision: same Pi head t2_ours_para_t_pi_full.pt sha 6ff9e84f..., HEF e68560fc... (int8 on Hailo-8L), float onnx 68ae55ce... fp32 onnxruntime CPU; pi_policy_server39.py sha cca09ae6... (identical in ours and ref chains); stored bytes per value: HEF int8 (1 B), float fp32 (4 B), both as in E-0038.
- Rendered input: instruction text identical (desc "pick up the black bowl between the plate and the ramekin and place it ..." logged per execution); token ids were not dumped separately (both paths call the same server text table g339_names); not independently verified at token level.
- Scorer output: success identical in 4/4. Steps / acts / holds / first close identical in 3/4; Backg_t15_i49 HEF: ref t 75, ours t 76 (both success; robot trace diverges from tick 10, gripper cmd -0.98 vs -0.98 then -0.99 vs -1.0 at tick 11, i.e. small action differences). float: traces identical in 2/2, Robot HEF trace identical. In p2 the same effect appeared once in 12 HEF/float executions (1 step). I did not find its cause; it is run-to-run HEF repeatability, not the DECL logging (the diff of rt_eval_exp39.py vs rt_eval_exp31.py adds only the DECL list and `cap`). End-of-episode positions of static objects (wooden_cabinet_1, flat_stove_1) differ by 0.3-1.0 cm between ref and ours in Robot float although robot trace and success are identical (not investigated).
- Runtime that served it: same Pi (Hailo-8L HEF server / onnxruntime CPU float), gs09 MuJoCo EGL.

## Known-answer contrast (decision-case run, results/smoke/decision_cases.json)
10 scenes with HEF success / float fail in both pairs, all other scenes success in both arms (D1 = D2 = +1 on 10 scenes): formula V = 10/210 - (10/210)^2 = 0.045351; actual V_hat 0.045351 (decision inconclusive, interval [0.0278, 0.0622]). Sign and size match.

## Decision cases (through code/finalize.sh case + scripts/score.py, synthetic chain folders in the real json layout, real panel, 20,000 draws)
| case | expected | actual | V_hat | interval |
|---|---|---|---|---|
| homogeneous noise | KILL | KILL | 0.0094 | [-0.0003, 0.0233] |
| constant shift d=-0.2 | not WIN | KILL | -0.0088 | [-0.0448, 0.0272] |
| diffuse V=0.08 | WIN or inconclusive | inconclusive | 0.0572 | [-0.0003, 0.1143] |
| concentrated V=0.08 (17 flips) | WIN | WIN | 0.0809 | [0.0619, 0.0951] |
| all zero | KILL (degenerate 3/210) | KILL | 0 | [0, 0] |
| planted tick mismatch (float_r1 scene 5, applied tick +1) | no verdict (dispatch fault) | no verdict (dispatch fault), 2 faults listed | - | - |
| applied tick = request+3 (hef_r2 scene 7) | no verdict (dispatch fault) | same, 2 faults | - | - |
| missing arm (float_r2 chain absent) | no verdict (incomplete) | same, n_missing 210 | - | - |
| one key missing | no verdict (incomplete) | same, n_missing 1 | - | - |
finalize.sh returned rc 0 for verdict cases and rc 2 for no-verdict cases; the p1 fixture rerun with planted mismatch is this table (score39.py check_dispatch=True); the p1 operating-characteristic fixtures (check_dispatch off, no DECL in simulated rows) are unchanged by the added function (the new code only runs when check_dispatch=True).

status: smoke passed with one recorded residual: 1/4 HEF reference unit differs by 1 step (same outcome).
