# E-0043 smoke (probe p3, stage S) -- run dry5: `launch.sh dry5 --dry 1 --tasks 1,6`, all 6 arms (OURS, PI0, TV, TV0, TV7, TVX), gs09 GPUs 1-3, then `finalize.sh`
code hash (`cd experiments/E-0043 && find code -type f | sort | xargs sha256sum | sha256sum`, without __pycache__): **b5b19a76cec593e813109c66f29d559a05393be1cb28b7d8bb68947995eb3dcd**
Status of this smoke: the numbers below; panel is 4 units x 2 tasks, so SIM-WIN here shows that the code runs and is NOT evidence.

## Inputs (exact identity)
- results/units.json 4a5c57bfb1318ad0, ranges.json c2745ffa08164b1b, config.json d7431ed23a8316c4 = {'stage': 'S', 'board_checkpoint': 'rel', 'clients_per_gpu': 7, 'note': 'checkpoint from results/pilot_tv.json (released 1.32 completions/min, BC 1.17); 7 clients per GPU measured, 8 did not leave enough GPU memory'}
- delay files: tv_pi_ms_rel.json 3cc4216e5fddb398 (667 decisions, released checkpoint on the Pi), tv_pi_ms.json df12b2cf5031adb8 (667 decisions, BC)
- delay file each arm's jobs ran with (from the result files' args): {'TV7': [''], 'TV0': [''], 'TVX': ['tv_pi_ms.json'], 'TV': ['tv_pi_ms_rel.json']}  -> TV: rel, TVX: bc, as registered by p2 step 2
- released ONNX a1cd714d5327f001, BC ONNX 7c55fc2678445bec, aux_rel 06f3db7751eece14, aux_bc e98d32d052b6fc1a, bc_weights d07be44430278109
- units eligible under the prereg: dry units come from results/units.json 'dry' lists of tasks 1 and 6 (all arms, same units: pairing check below); no registered unit was run.
- Panel complete: analyze.py refuses incomplete panels (tested: test_analyze_S.txt, missing_job / missing_unit / extra_unit).

## Run
- 48 arm-episodes (all arms, mov + s0, tasks 1 and 6, dry units) in **255 s** wall on 3 GPUs (servers start, jobs, continuations) = 0.19 episodes/s. GPU utilisation of GPUs 1-3 sampled every 10 s: mean 10 %, max 92 %; peak memory per GPU 17807 MiB (sampler file results/smoke/gpu_sample.txt).
- ETA of the registered 1200 episodes on the same 3 GPUs, if linear in episodes: 106 min; startup does not scale, so this is an upper bound; the projection in report.md (30-50 min) stands.
- Delay steps measured in the run (share of decisions): {'OURS': {'2': 1.0}, 'PI0': {'3': 1.0}, 'TV': {'24': 0.8788, '25': 0.1212}, 'TV0': {'0': 1.0}, 'TV7': {'7': 1.0}, 'TVX': {'24': 0.7748, '25': 0.2072, '29': 0.018}}
- pairing: {'units': 8, 'start_differs': 0, 'path_differs': 0}

## Sanity / known-answer / decision cases (results/test_analyze_S.txt, code/test_analyze.py, same analyze.py that finalize.sh runs, same rule rows score.py reads)
- sanity: the 28/13 = 2.15 asserted in test_analyze.py is the speed-zero ratio with the 3 s success window charged (secondary.window_charged), NOT the primary contrast; the primary moving contrast is checked in 'Moving known-answer' below, from raw counts and times.
- known-answer contrast: OURS and TV differ by a known amount in each case; ratio and difference equal the independent computation; intervals equal an independent pure-python bootstrap within tolerance.
- decision cases through analyze.py alone (test_analyze.py; the end-to-end ones through finalize.sh and score.py are in 'End-to-end decision fixtures' below) (expected = actual, all asserted): WIN, LOSS (success), LOSS (rate), OPEN, win only on task 5 -> OPEN, **review_2 counterexample -> OPEN (full panel WIN, panel without task 5 LOSS: no SIM-WIN)**, full LOSS stays LOSS, both panels WIN -> SIM-WIN; refused: missing job, missing unit, extra unit, wrong delay step, wrong checkpoint, TV step outside its own checkpoint's times, TV with BC's delay file, TVX with the released file.
- this run: panel verdicts {'full': 'WIN', 'without_task5': None}, verdict SIM-WIN, rule rows rule_win 1 rule_loss 0; per_unit.jsonl rows 148; `score.py` output: results/smoke/score.out.
- T(TV0)/T(TV) {'ratio': 0.949826989619377, 'ci': [0.11601176156107992, 4.302425106990014]}; T(OURS)/T(TV0) {'ratio': 3.6466876971608837, 'ci': [0.9394904458598726, 28.18079096045198]}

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

## Runtime identity (read from the policy processes; logged by code/rtid.py, stored in each result file under `runtime`, copied into every per_unit.jsonl row under `runtime`, summarised in stage.json `runtime`)
| arm | model device (read from the loaded tensors) | GPU name | GPU UUID (CUDA / nvidia-smi) | loaded checkpoint sha256 | runtime |
|---|---|---|---|---|---|
| OURS | cuda:1, cuda:2, cuda:3 | NVIDIA GeForce RTX 3090 | 39bbebd8-a574-78ed-6d49-d8ea8a4d25f8 / GPU-39bbebd8-a574-78ed-6d49-d8ea8a4d25f8; 6b7254f5-0396-735c-4e47-82ef3abc6b7e / GPU-6b7254f5-0396-735c-4e47-82ef3abc6b7e; 9a9f2772-daa4-b7ca-c445-d4f06c74fee6 / GPU-9a9f2772-daa4-b7ca-c445-d4f06c74fee6 | 5735f2a9581d937d58fd7e03... | rt_eval_e43.py (in process) |
| TV | cuda:1, cuda:2, cuda:3 | NVIDIA GeForce RTX 3090 | 39bbebd8-a574-78ed-6d49-d8ea8a4d25f8 / GPU-39bbebd8-a574-78ed-6d49-d8ea8a4d25f8; 6b7254f5-0396-735c-4e47-82ef3abc6b7e / GPU-6b7254f5-0396-735c-4e47-82ef3abc6b7e; 9a9f2772-daa4-b7ca-c445-d4f06c74fee6 / GPU-9a9f2772-daa4-b7ca-c445-d4f06c74fee6 | d031ad7be05a2f5d04afb319... | serve_tv43.py |
| TV0 | cuda:1, cuda:2, cuda:3 | NVIDIA GeForce RTX 3090 | 39bbebd8-a574-78ed-6d49-d8ea8a4d25f8 / GPU-39bbebd8-a574-78ed-6d49-d8ea8a4d25f8; 6b7254f5-0396-735c-4e47-82ef3abc6b7e / GPU-6b7254f5-0396-735c-4e47-82ef3abc6b7e; 9a9f2772-daa4-b7ca-c445-d4f06c74fee6 / GPU-9a9f2772-daa4-b7ca-c445-d4f06c74fee6 | d031ad7be05a2f5d04afb319... | serve_tv43.py |
| TV7 | cuda:2, cuda:3 | NVIDIA GeForce RTX 3090 | 6b7254f5-0396-735c-4e47-82ef3abc6b7e / GPU-6b7254f5-0396-735c-4e47-82ef3abc6b7e; 9a9f2772-daa4-b7ca-c445-d4f06c74fee6 / GPU-9a9f2772-daa4-b7ca-c445-d4f06c74fee6 | d031ad7be05a2f5d04afb319... | serve_tv43.py |
| TVX | cuda:1, cuda:2, cuda:3 | NVIDIA GeForce RTX 3090 | 39bbebd8-a574-78ed-6d49-d8ea8a4d25f8 / GPU-39bbebd8-a574-78ed-6d49-d8ea8a4d25f8; 6b7254f5-0396-735c-4e47-82ef3abc6b7e / GPU-6b7254f5-0396-735c-4e47-82ef3abc6b7e; 9a9f2772-daa4-b7ca-c445-d4f06c74fee6 / GPU-9a9f2772-daa4-b7ca-c445-d4f06c74fee6 | d031ad7be05a2f5d04afb319... | serve_tv43.py |
| PI0 | cuda:1, cuda:2 | NVIDIA GeForce RTX 3090 | 39bbebd8-a574-78ed-6d49-d8ea8a4d25f8 / GPU-39bbebd8-a574-78ed-6d49-d8ea8a4d25f8; 6b7254f5-0396-735c-4e47-82ef3abc6b7e / GPU-6b7254f5-0396-735c-4e47-82ef3abc6b7e | 877b3ec1130548b69af7f8ae... | serve_pi05_43.py |
analyze.py refuses an arm whose device is missing, is not one CUDA device, or has no GPU name / UUID / checkpoint sha256, a GPU name that differs between arms, and a checkpoint sha256 that differs inside an arm (tests rt_missing, rt_cpu, rt_mixed, rt_name_differs, rt_sha_differs, rt_no_uuid in results/test_analyze_S.txt). `ran_on` of every row is "sim", written only after that check passed (the prereg's `Runs on: sim (GPU)`; score.py compares the string); the device itself is in the row's `runtime`.

## Reference row per arm (launch_1 issue 6)
| arm | loaded revision | input and token identity | precision | total stored bytes (state dict) | loaded checkpoint sha256 | output match against its reference (file) | timing used |
|---|---|---|---|---|---|---|---|
| OURS | checkpoint ckpt/t2_ours_para_t.pt (sha256 in the column); runner code/rt_eval_e43.py, built from E-0041's by code/make_runner.py | 2 camera frames (crc32 2558638385) + state; text: CLIP RN50 embedding of the instruction (the policy's own clip_setup) | torch.float32 | 48,308,680 | 5735f2a9581d937d... (file hash only) | sim against board, same head, equal noise: experiments/E-0040/results/parity.json chunk_board_vs_sim {"max": 0.8279252052307129, "mean_first8_xyz": 0.007096611894667149, "mean_first8_rot": 0.001413275022059679, "p95_first8_xyz": 0.02136826515197754, "gripper_sign_differs_first8": 0.003472222222222222}; board features are int8 (cosine 0.9986 median); registered difference: board path uses int8 features | 2 steps per decision, constant (E-0040: 4,576 of 4,576 board decisions) |
| TV | H-EmbodVis/TurboVLA turbovla_libero.pth, hub commit 9cdb576ed9c56039b9c1149142ed654e876bad76, hub etag d031ad7be05a2f5d04afb3194ed26b0cb46083685edee7a5e145078a37d26bab | 2 camera frames (crc32 3390161374); text features: stored aux_rel.npz (sha256 06f3db7751eece14), the file the Pi server uses | torch.float32 | 864,292,956 | d031ad7be05a2f5d... (equals the hub etag) | official CPU implementation: results/tv_gpu_check.json: chunk difference 8.3e-07, pix / state / action 0.0, 0.0, 0.0; Pi against GPU server: results/tv_board_rel.json: 61 decisions, largest difference 1.55e-06 | delay drawn per decision from results/tv_pi_ms_rel.json (667 Pi decisions, median 1191.9 ms): 24 or 25 steps |
| TV0 | same checkpoint and server as TV | same as TV | torch.float32 | 864,292,956 | d031ad7be05a2f5d... (equals the hub etag) | same as TV (only the delay differs) | 0 steps, constant |
| TV7 | same checkpoint and server as TV | same as TV | torch.float32 | 864,292,956 | d031ad7be05a2f5d... (equals the hub etag) | same as TV (only the delay differs) | 7 steps, constant (0.34 s, an upper bound for a Hailo deployment) |
| TVX | TurboVLA-BC: bc_weights.pt (recovered from the ONNX graph; the torch checkpoint is no longer on disk) loaded over the released network; local variant, not a reproduction | 2 camera frames (crc32 3390161374); text features: stored aux_bc.npz (sha256 e98d32d052b6fc1a) | torch.float32 | 864,292,956 | d031ad7be05a2f5d... (file hash only) | agreement with its exported graph: results/tv_gpu_check.json bc, max difference 3.2e-06; Pi parity results/tv_board_bc.json; no published implementation to match (our own fine-tune): local variant, not a reproduction | delay drawn from results/tv_pi_ms.json (667 Pi decisions of this checkpoint) |
| PI0 | lerobot/pi05_libero_finetuned, hub commit 7152f13e34c6c115d808aea0e5d08aca74eac14b, hub etag 877b3ec1130548b69af7f8aeef3ec9d3fc7738040f0b9beb490857ec970997ae; local server code/serve_pi05_43.py (compile reduce-overhead), tokenizer mirror /SSD/huggingface/local/paligemma-tokenizer {'added_tokens.json': '7d0bad90030d638a', 'special_tokens_map.json': '5ef37093ae423658', 'tokenizer.json': 'ef6773c135b77b83', 'tokenizer.model': '8986bb4f423f07f8', 'tokenizer_config.json': '3259402b1d1802e0'} | 2 camera frames (crc32 3390161374); tokens from the Gemma tokenizer mirror, not the gated google/paligemma-3b-pt-224 | torch.float32 | 8,526,250,848 | 877b3ec1130548b6... (DOES NOT equal the hub etag) | none on record for this server in this experiment: local variant, not a reproduction | 3 steps, constant (120.7 ms median, sd 0.5 ms on an RTX 3090, E-0033; rounded up) |
Where no reference match exists the row says "local variant, not a reproduction" (PI0, TVX). First decision of task 1 (moving), dry4 against dry5: input crc and chunk crc equal in 6 of 6 arms {'OURS': True, 'TV': True, 'TV0': True, 'TV7': True, 'TVX': True, 'PI0': True}.

## Dry5 against dry4: logging must not change behaviour (trace_check.py, state traces step by step)
OURS: 6/8 episodes identical (outcome same 8); PI0: 4/8 episodes identical (outcome same 7); TV: 8/8 episodes identical (outcome same 8); TV0: 7/8 episodes identical (outcome same 8); TV7: 8/8 episodes identical (outcome same 8); TVX: 8/8 episodes identical (outcome same 8). Gate: OURS, TV, TV7, TVX identical in every episode (the arms p1 found deterministic); TV0 and PI0 are reported (p1: TV0 7 of 8 and PI0 4 of 8 repeat exactly). File: results/smoke/trace_check_dry4_dry5.json.

## End-to-end decision fixtures (launch_1 issue 2)
Full-size panels (240 result files: 6 arms x 10 tasks x chunks; 150 moving + 50 speed-0 units per arm), temporary copy of the experiment folder with a valid prereg.lock, `finalize.sh full` (the real script; its work-dir line is the only difference: B=/SSD/dl_imp_vla/work/E-0043/out/fx/out replaces B=/SSD/dl_imp_vla/work/E-0043/out; nothing else), then `scripts/score.py`; generated by code/fixtures.py, raw: results/smoke/fixtures.json, fixtures.out. No verdict.json was written in the real folder.
| case | expected verdict | actual verdict | expected score.py | actual score.py | claim flag expected / actual | claim scope | R, Dy | finalize rc, per_unit rows | row ok |
|---|---|---|---|---|---|---|---|---|---|
| SIM-WIN | SIM-WIN | SIM-WIN | promote | promote | False / False | released checkpoint and TurboVLA-BC | 2.3962, 6.67 pp | 0, 3604 | True |
| SIM-LOSS by success | SIM-LOSS | SIM-LOSS | kill | kill | None / True | no claim (verdict is not a WIN) | 0.7857, -26.67 pp | 0, 3604 | True |
| SIM-LOSS by rate | SIM-LOSS | SIM-LOSS | kill | kill | None / True | no claim (verdict is not a WIN) | 0.5625, 0.0 pp | 0, 3604 | True |
| OPEN | OPEN | OPEN | hold | hold | None / False | no claim (verdict is not a WIN) | 1.4714, 0.0 pp | 0, 3604 | True |
| full-panel-only WIN | OPEN | OPEN | hold | hold | None / False | no claim (verdict is not a WIN) | 1.9314, 10.0 pp | 0, 3604 | True |
| SIM-WIN, OURS/TVX interval includes 1 | SIM-WIN | SIM-WIN | promote | promote | True / True | released checkpoint only | 2.3962, 6.67 pp | 0, 3604 | True |
| review_2 counterexample | OPEN | OPEN | hold | hold | None / False | no claim (verdict is not a WIN) | 2.1472, 2.67 pp | 0, 3604 | True |
| partial panel (TV job missing) | no verdict (finalize stops) | none (no stage.json) | no per_unit.jsonl | no per_unit.jsonl | None / - | - | -, - pp | 3, - | True |
The missing-job case stops inside finalize.sh (analyze.py INCOMPLETE PANEL, rc 3); no per_unit.jsonl exists afterwards, so score.py has nothing to score and no action is authorised. The claim flag is printed for every case; it only matters for SIM-WIN.

## Moving known-answer (launch_1 issue 3): fixture 'SIM-WIN' above, moving panel, OURS against TV
- by hand from the fixture's raw result files (not through analyze.py): OURS 140 successes of 150 units in 2000 s of episode time (140 x 10 s + 10 x 60 s = 2000 s); TV 130 of 150 in 4450 s (130 x 25 s + 20 x 60 s = 4450 s).
- R = (140 / 2000 s) / (130 / 4450 s) = 2.39615 ((140 / 2000 s) / (130 / 4450 s) = 2.39615); Dy = (140 - 130) / 150 = +6.67 pp.
- analyzer (stage.json contrasts['OURS / TV | mov']): R = 2.3962, Dy = 6.67 pp; cells {'OURS | mov': [140, 2000.0, 4.2], 'TV | mov': [130, 4450.0, 1.752808988764045]}.
- 28/13 = 2.15 is a different quantity (speed 0, window charged) and is not used for this contrast.

## score.py on a copy with a valid lock, rows of dry5 (dry panel; results/smoke/score_copy.json)
verdict promote, problems [], lock_ok True, checks [('rule_win', 1.0, 'met'), ('rule_loss', 0.0, 'not met')]. On the real folder (no prereg.lock yet) score.py reports `invalid` with the single problem "prereg.lock missing" (results/smoke/score.out).
