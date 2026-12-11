# E-0027 smoke (gs09 GPU 7, 2026-12-12)
Code hash (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0027): 938bdf91db604e43a1f73ff35f1023407595ea4acc90d10404cf14678812af64
Runs: E-0027-smoke4 (10 rollouts: cells 412, 270 x [pert n1,n2; nom n0,n1,n2], all exit ok, 0 failed), E-0027-smoke-repro (pert draw 0). Earlier attempts smoke2 (CUDA_VISIBLE_DEVICES misuse), smoke3 (missing turbo_ft/pi05feat_spatial.npz) failed before any rollout.

## Sanity tests
| test | expected | actual | tolerance / status |
|---|---|---|---|
| (a) planted 5 discordant (teacher succeeds / BCall fails) cells in the join | 5 cells, exactly the planted ones | 5, identical set | exact; PASS (results/smoke/test_finalize.out) |
| (b) permuted teacher outcomes (one failing BCall cell swapped with a succeeding one) | teacher_failure_rate_on_board_failures 0.5 -> 0.4 (shift -1/10) | 0.4 | 1e-9; PASS |
| (c) teacher checkpoint | hash equals the distillation source record | model.safetensors sha256 877b3ec1130548b69af7f8aeef3ec9d3fc7738040f0b9beb490857ec970997ae (gs09 /SSD/huggingface/lerobot/pi05_libero_finetuned); NO distillation-source hash record found in the repository (grep) | NOT VERIFIED: hash recorded only; the serve log prints "Missing key ... language_model.embed_tokens.weight" at load (same checkpoint and loader as g360) |
| (d) teacher nominal success rate (smoke cells only) | >= 0.5 (below = harness warning) | 412: 0/3, 270: 2/3 -> 2/6 = 0.33 on 2 cells | 2 cells only; the warning applies to the 30-cell run, to be evaluated by the full run |
| (e) pair check (only the robot start differs) | per pert x nom draw pair: instruction + view/lighting + initstate text (desc) equal, task/suite/seed/init0 args equal, target + target start position + z0 equal, arm start differs, AND full non-robot scene state at reset equal | fix round (launch_1 issue 2): instruction, desc, args, target, start position, z0 and arm columns pass on all 9 pairs of cells 412 and 270; the full non-robot scene state is NOT recorded by the rollout code (no `scene0` key in any smoke or g360 row; `scene0` exists only in rt_eval_e24.py with --rtraj, not in the rt_gate/rt_eval_exp.py runner this experiment uses) -> scene_state='unrecorded' -> both smoke cells UNVERIFIED and excluded (results/smoke/pair_check.jsonl) | rule applied as registered ('exclude cells where equality cannot be established'); the full run with the current rollout code would exclude every cell (see report Problems) |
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

## Fix round (after launch_1, ok_to_launch false) - 2026-12-12
Code hash after the fix round (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0027): 938bdf91db604e43a1f73ff35f1023407595ea4acc90d10404cf14678812af64 (previous c6a5180a). No rollout code changed (run_teacher.py, serve_pi05_e27.py, launch.sh unchanged), so no new GPU smoke; finalize.py / finalize.sh / test_finalize.py changed and were re-run on the existing smoke rollouts.
1. Teacher identity: gs09 checkpoint /SSD/huggingface/lerobot/pi05_libero_finetuned, `.cache/huggingface/download/model.safetensors.metadata`: revision 7152f13e34c6c115d808aea0e5d08aca74eac14b, etag 877b3ec1130548b69af7f8aeef3ec9d3fc7738040f0b9beb490857ec970997ae (= LFS sha256) = the sha256 computed on the file (sanity c above). gs11 actquant HF hub ref (models--lerobot--pi05_libero_finetuned/refs/main) = 7152f13e34c6c115d808aea0e5d08aca74eac14b: SAME REVISION. The gs11 cache has no snapshot/blob (only refs/main), so the weights' sha256 cannot be compared there. No distillation config or log in the repo or in /SSD/dl_imp_vla (distill_*.log are encoder distillation x4*) records the teacher path / revision / hash; README.md:56 and docs/CLAIMS.md:49 name the teacher as `lerobot/pi05_libero_finetuned` without a revision. Result: repo id equal, revision equal to gs11's ref (the only other record), weights hash not independently compared with a distillation-time record: PARTLY VERIFIED; no distillation-source hash record exists (the PI decides).
2. Pair verification: finalize.py pair check now compares per pair instruction + view/lighting + initstate (desc), task/suite/seed/init0 args, target / start position / z0, arm start differs, and the full non-robot scene state (`scene0` sha). Unrecordable equality = unverified = excluded and the panel incomplete. Tests f, g, g2, g3 (test_finalize.out).
3. Board outcomes: every included cell needs a valid g339 and g338 row; a missing one is labelled `missing` in per_unit by.board_g339 / metrics.board_missing, the panel is incomplete (no finalize.done). Tests h, h2.
4. Signed penalties: metrics per_cell.teacher_pose_penalty = nominal - perturbed success rate; BCall penalty = T01 nominal - g338 outcome; test i asserts both per cell (+1 on planted cells, 0 elsewhere) and a synthetic complete BCall nominal panel gives Pearson r = 0.7 (expected 0.7 = (30*8-10*10)/(30*10-100)) through finalize.py; the opposite BCall sign gives -0.7 (test i2).
5. T01 forwarding: finalize.sh passes --bcall-nom when results/bcall_nom.json (or $BCALL_NOM) exists; r is reported only if all registered cells are verified, have a valid g338 and a nominal value; else status `deferred`, with missing_cells (tests j, j2, j3).
6. BCall stages: per_cell.bcall_g339_stage / bcall_g338_stage (none / pre_lift / post_lift / unavailable / missing_record) next to the teacher stages, metrics.bcall_stage_counts, BCall nominal stage marked unavailable (T01 gives a success rate only). Test k.

Re-run: code/test_finalize.py -> results/smoke/test_finalize.out: ALL PASS (21 checks). `bash code/finalize.sh smoke` on the existing smoke rollouts: exit 1, complete false, n_cells 0, unverified [412, 270] (scene state unrecorded), no finalize.done (the old smoke finalize.done was removed); per_unit.jsonl has no rows; `score.py --results results/smoke`: verdict none, problems [] (results/smoke/score.out). The earlier smoke outcomes (412 / 270 above) are no longer in outputs.jsonl / per_unit.jsonl (finalize writes only verified cells); the raw rollouts stay in results/smoke/rollouts.
