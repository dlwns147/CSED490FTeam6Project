# E-0027 smoke (gs09 GPU 7, 2026-12-12)
Code hash (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0027): c6a5180a5b9e303b6c190df1e8719246ed5b3950b0ee46b5ea9ae7cd5ba230d1
Runs: E-0027-smoke4 (10 rollouts: cells 412, 270 x [pert n1,n2; nom n0,n1,n2], all exit ok, 0 failed), E-0027-smoke-repro (pert draw 0). Earlier attempts smoke2 (CUDA_VISIBLE_DEVICES misuse), smoke3 (missing turbo_ft/pi05feat_spatial.npz) failed before any rollout.

## Sanity tests
| test | expected | actual | tolerance / status |
|---|---|---|---|
| (a) planted 5 discordant (teacher succeeds / BCall fails) cells in the join | 5 cells, exactly the planted ones | 5, identical set | exact; PASS (results/smoke/test_finalize.out) |
| (b) permuted teacher outcomes (one failing BCall cell swapped with a succeeding one) | teacher_failure_rate_on_board_failures 0.5 -> 0.4 (shift -1/10) | 0.4 | 1e-9; PASS |
| (c) teacher checkpoint | hash equals the distillation source record | model.safetensors sha256 877b3ec1130548b69af7f8aeef3ec9d3fc7738040f0b9beb490857ec970997ae (gs09 /SSD/huggingface/lerobot/pi05_libero_finetuned); NO distillation-source hash record found in the repository (grep) | NOT VERIFIED: hash recorded only; the serve log prints "Missing key ... language_model.embed_tokens.weight" at load (same checkpoint and loader as g360) |
| (d) teacher nominal success rate (smoke cells only) | >= 0.5 (below = harness warning) | 412: 0/3, 270: 2/3 -> 2/6 = 0.33 on 2 cells | 2 cells only; the warning applies to the 30-cell run, to be evaluated by the full run |
| (e) pair check (same scene, only robot start differs) | scene identical, arm start differs, all 9 pert x nom draw pairs per cell | 412: 9/9 verified, 270: 9/9 verified (results/smoke/pair_check.jsonl; scene = target object position tr[0][1:4], z0, target; intervention = arm columns tr[0][4:7] differ by >1e-3) | PASS |
| known answer: reproduce g360 draw 0 through the same runner (code/repro_*) | same outcome as g360 | 412: fail = fail (t 280 = 280); 270: success = success (t 167 vs 166) | outcomes identical on 2/2; traces NOT bit-identical (arm columns differ up to 0.14, gripper columns differ at flips): GPU nondeterminism of the 3.6B server; results/smoke/repro_compare.json |

## Known-answer contrast (finalize.py on synthetic rollouts; test_finalize.out)
Arm values differ by a known amount: teacher perturbed fails 5 of the 10 planted BCall-failure cells, teacher nominal fails 0 of 30. Registered quantities: teacher_failure_rate_on_board_failures = 0.5 (expected 0.5), teacher_nominal_failure_rate = 0.0 (expected 0.0); difference 0.5, sign and size as the prereg's formula predicts. PASS.

## Decision cases through finalize.py / finalize.sh / score.py
| case | expected | actual |
|---|---|---|
| complete panel (synthetic 30 cells x 5 arm-draws) | exit 0, finalize.done | exit 0, finalize.done present |
| one missing nominal draw | exit 1, no finalize.done | exit 1, absent |
| broken pair (scene differs on one cell) | cell flagged unverified, excluded (29 cells), no finalize.done | as expected |
| correlation metric without BCall nominal panel | metric recorded 'deferred', not an error (prereg decision row) | metrics.json: deferred |
| finalize.sh smoke on the real smoke rollouts + score.py --results results/smoke | exit 0, no problems | exit 0, problems [] |
The prereg's round-1 counterexample cases are not enumerated in the prereg text; the prereg has no win / kill rows (no `role`), so score.py returns verdict "none" with no checks: the registered metrics are read from results/metrics.json.

## score.py output (results/smoke/score.out)
verdict none, problems [], checks [] (no role: win|kill rows in the prereg), lock_ok true.

## Smoke results (facts)
Perturbed arm cell 412 (BCall failure): draws g360 fail (post_lift), n1 success, n2 success -> majority success. Cell 270: 3/3 success. Nominal arm: 412 0/3 (all post_lift failures), 270 2/3 (one post_lift failure). Per-rollout wall time after the first-request compile (~10 min on first start): ~320-390 s at 3 parallel clients on one RTX3090.
