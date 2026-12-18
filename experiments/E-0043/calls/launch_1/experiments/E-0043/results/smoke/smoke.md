# E-0043 smoke (probe p2, stage S) -- run dry4: `launch.sh dry4 --dry 1 --tasks 1,6`, all 6 arms (OURS, PI0, TV, TV0, TV7, TVX), gs09 GPUs 1-3, then `finalize.sh`
code hash (`cd experiments/E-0043 && find code -type f | sort | xargs sha256sum | sha256sum`, without __pycache__): **bba7de7fed095e8b37d6827c9955edb4a0f05d5d01579ab22406de8e79bf4f55**
Status of this smoke: the numbers below; panel is 4 units x 2 tasks, so SIM-WIN here shows that the code runs and is NOT evidence.

## Inputs (exact identity)
- results/units.json 4a5c57bfb1318ad0, ranges.json c2745ffa08164b1b, config.json d7431ed23a8316c4 = {'stage': 'S', 'board_checkpoint': 'rel', 'clients_per_gpu': 7, 'note': 'checkpoint from results/pilot_tv.json (released 1.32 completions/min, BC 1.17); 7 clients per GPU measured, 8 did not leave enough GPU memory'}
- delay files: tv_pi_ms_rel.json 3cc4216e5fddb398 (667 decisions, released checkpoint on the Pi), tv_pi_ms.json df12b2cf5031adb8 (667 decisions, BC)
- delay file each arm's jobs ran with (from the result files' args): {'TV7': [''], 'TV0': [''], 'TVX': ['tv_pi_ms.json'], 'TV': ['tv_pi_ms_rel.json']}  -> TV: rel, TVX: bc, as registered by p2 step 2
- released ONNX a1cd714d5327f001, BC ONNX 7c55fc2678445bec, aux_rel 06f3db7751eece14, aux_bc e98d32d052b6fc1a, bc_weights d07be44430278109
- units eligible under the prereg: dry units come from results/units.json 'dry' lists of tasks 1 and 6 (all arms, same units: pairing check below); no registered unit was run.
- Panel complete: analyze.py refuses incomplete panels (tested: test_analyze_S.txt, missing_job / missing_unit / extra_unit).

## Run
- 48 arm-episodes (all arms, mov + s0, tasks 1 and 6, dry units) in **244 s** wall on 3 GPUs (servers start, jobs, continuations) = 0.20 episodes/s. GPU utilisation of GPUs 1-3 sampled every 10 s: mean 7 %, max 80 %; peak memory per GPU 17807 MiB (sampler file results/smoke/gpu_sample.txt).
- ETA of the registered 1200 episodes on the same 3 GPUs, if linear in episodes: 102 min; startup does not scale, so this is an upper bound; the projection in report.md (30-50 min) stands.
- Delay steps measured in the run (share of decisions): {'OURS': {'2': 1.0}, 'PI0': {'3': 1.0}, 'TV': {'24': 0.8788, '25': 0.1212}, 'TV0': {'0': 1.0}, 'TV7': {'7': 1.0}, 'TVX': {'24': 0.7748, '25': 0.2072, '29': 0.018}}
- pairing: {'units': 8, 'start_differs': 0, 'path_differs': 0}

## Sanity / known-answer / decision cases (results/test_analyze_S.txt, code/test_analyze.py, same analyze.py that finalize.sh runs, same rule rows score.py reads)
- sanity (arm values known): case `win`, ratio 2.15 = 28/13 computed by hand, diff +6.7 pp: asserted to 1e-9 in the test.
- known-answer contrast: OURS and TV differ by a known amount in each case; ratio and difference equal the independent computation; intervals equal an independent pure-python bootstrap within tolerance.
- decision cases (expected = actual, all asserted): WIN, LOSS (success), LOSS (rate), OPEN, win only on task 5 -> OPEN, **review_2 counterexample -> OPEN (full panel WIN, panel without task 5 LOSS: no SIM-WIN)**, full LOSS stays LOSS, both panels WIN -> SIM-WIN; refused: missing job, missing unit, extra unit, wrong delay step, wrong checkpoint, TV step outside its own checkpoint's times, TV with BC's delay file, TVX with the released file.
- this run: panel verdicts {'full': 'WIN', 'without_task5': None}, verdict SIM-WIN, rule rows rule_win 1 rule_loss 0; per_unit.jsonl rows 148; `score.py` output: results/smoke/score.out.
- T(TV0)/T(TV) {'ratio': 0.949826989619377, 'ci': [0.11601176156107992, 4.302425106990014]}; T(OURS)/T(TV0) {'ratio': 3.652448657187994, 'ci': [0.9365079365079365, 28.18079096045198]}

## Reference match (TV = released checkpoint, the arm's own checkpoint)
| item | GPU server (arm in the sim) | Pi (board) |
|---|---|---|
| model | released TurboVLA 216M, FP32, turbovla_libero.pth, ONNX a1cd714d5327f001 | same ONNX file on the Pi, onnxruntime, 4 threads |
| input / output code | tv_io.py, identical to the official evaluator (tv_gpu_check.json: pix / state / action diff 0.0, 0.0, 0.0; chunk vs official CPU 8.3e-07) | the same tv_io.py |
| agreement with the exported graph | released: max diff 2.9e-06 (normalised, 24 pairs) | -- |
| parity of the Pi's chunk against the GPU server | -- | **61 real decisions: largest difference 1.55e-06, mean 1.26e-07, gripper signs differing 0 of 732**, repeat difference 0.0e+00 (results/tv_board_rel.json) |
| time per decision | server ms per decision as the arm's delay is NOT used in sim: the delay is a draw from tv_pi_ms_rel.json | released on the Pi: median 1191.9 ms, 50 ms steps {'24': 604, '25': 63}; BC: median 1198.2 ms, {'24': 478, '25': 183, '26': 1, '27': 2, '29': 1, '30': 1, '31': 1} |
| precision / stored bytes | FP32, 4 bytes per value (no quantisation; the budget of this experiment is time, not bytes) | FP32 |
Differences between the sim path and the deployed path (named): decision time is injected (draw from the Pi's times), the model runs on a GPU with full FP32 (no autocast); the Pi's text features are the same stored ones; network and queue time are left out for all arms (registered delay rule).

## Addendum (written by hand after the run; the generated ETA line above is superseded)
- Throughput: the 24 jobs took 91 s (run.log "wall 91 s 24 jobs"), servers about 1.5 min before them and the 10 s continuations 43 s after; 244 s in all for 48 episodes. The dry run is startup-bound (GPU use mean 7 %, max 80 %, 17.8 GB peak per GPU with servers and clients), so 102 min (linear) is not a forecast. The registered run's ETA stays the report.md projection (240 jobs, 21 clients, about 30-50 min, 1.5-2.5 GPU-h); no full-size run was timed in p2.
- Panel verdict: tasks 1 and 6 only, so "without task 5" does not exist (None) and SIM-WIN here follows from the full panel alone; the rule code treats that case as the registered "task 5 not in the panel". Not evidence.
- Decision cases were run through analyze.py (the file finalize.sh calls) and the rule rows that score.py reads, in test_analyze.py, with synthetic result files; they were not run through finalize.sh itself (it needs a finished run directory). finalize.sh on the real dry4 run: finalized, per_unit.jsonl 148 rows, rule rows present; score.py: rule_win met (1.0), rule_loss not met (0.0), the only problem is "prereg.lock missing" (the prereg is not locked yet).
- Code state: code/ without __pycache__ hashes to the value above on login node and gs09 checkout alike (verified after the run). board_rel_timing.sh (the p2 board job) is kept as results/boardlogs_tv_rel/board_rel_timing.sh, not in code/.
