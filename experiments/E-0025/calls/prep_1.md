# E-0025 prep_1 (2026-12-12) — board chain prepared, NOT started

Nothing was launched; the Pi and gs09 were not contacted for writing (read-only ssh to gs09 to read rt/g339*.sh, g339.jobs, file mtimes). No jobs.jsonl line added. Nothing copied to gs09 yet (launch.sh does it).

## Files written (all in experiments/E-0025/code/)
- `make_jobs.py` — builds `g380.jobs` from the g339.jobs line of each frozen cell (same flags, same `--dev`), replacing `--seed 5000` with the fresh seed and the output with `/SSD/dl_imp_vla/rt/g380/pibcallSp_<Langu|Robot>_sc<seed>_t<task>.json` (the names reversal_scorer.py globs).
- `g380.jobs` — 180 lines. Seed blocks in order 5101, 5207, 5349; within a block the 60 lines (30 Language + 30 Robot-init) are shuffled with `random.Random(seed)`. Counts 30 L / 30 R per seed; 60 distinct tasks; 180 distinct outputs.
  Orders (L=Language, R=Robot-init):
  - 5101 RRRLLLRLLLRRRLLRLRLRRRLRRRRRRLRLLLLRRRRRLLLLRLLLRRLLLLRLLLRR
  - 5207 RLRLRLRLRRLRRLRLRRLRLRRLRLRRRRRLLRLLRLLRLLRLRRLLRLRLRLLRLLL
  - 5349 LRLRLLLRLLRRRLLRLRRRRRRRRLLLLLRRLLLRRRRLLRLLLLLRRRRRLLRLRRLL
- `g380.sh` — copy of the g339/g379 pattern. Pi.env sourced, variables only (nothing printed). scp of the BCall head `t2_ours_dagger3bcall_q39_pi_full.pt`; manifest `rt/g380/manifest.txt` with local and Pi sha256 of head and `x4dn3.hef`. Aborts (writes `rt/g380.fail`, exit 4/5) if local and Pi hashes differ or differ from the frozen ones (8ecc2aec…1f1fa head, e68560fc…ec79 HEF). Starts NPU server and pi_policy_server, tunnel on 9912, `xargs -P 1` over `g380.run.jobs`, then stops both servers, removes the head and the logs it made on the Pi, kills the tunnel and writes `rt/g380.done`.
- `launch.sh` — refuses if rt/g380 or g380.done already exists; rsyncs g380.sh and g380.jobs to gs09 rt/; starts `docker exec dlimp setsid nohup bash rt/g380.sh` detached; appends the launch line to jobs.jsonl (run_id `E-0025-board-g380`, where `ssh:gs02-gs09`, done_file `gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380.done`, results `gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380/`).
  The container pid capture (`echo $$ > g380.pid` inside the container) is a pid of the container's namespace, not the gs09 host, and the exact docker-detach form has not been run. Check it at launch; g379's launch line used `docker exec dlimp setsid nohup bash …` the same way.
- `finalize.sh` + `finalize_scores.py` — pull g380 jsons/logs/manifest to `results/g380/`, load the 6 panels (3 seeds x 2 families) through `reversal_scorer.load_panel_from_dir` with the frozen cell ids (raises on any missing/extra cell), write `results/metrics.json` (min/max gap, gap by seed, placements, within-cell reversals for every seed pair and family), `results/per_unit.jsonl`, `results/finalize.done`; then runs scripts/score.py. **Not exercised end-to-end** (no fresh data exists); only `py_compile` and `bash -n` passed. The smoke step (rule 7) should run it on planted files.

## Dry run
`bash -n` ok on g380.sh, launch.sh, finalize.sh; `python3 make_jobs.py` produced the 180 lines above; no Pi contact.

## Seed path
`--seed S` -> `rt_gate/rt_eval_exp.py:466` `env.reset(seed=[A.seed+ep])` (ep=0: scene realization of the cell) and `:459` `torch.manual_seed(A.seed+ep+…)`, `np.random.seed(A.seed+ep)` (client side). It does reach the episode (the E-0027 problem was a flag that never reached the server).
Facts the PI should weigh:
1. The Pi flow-head noise is `rng=np.random.default_rng(0)` created at server start (`rt_gate/pi_policy_server.py:43`); the client's seed is not sent to it, so repeats differ in noise only through the server's continuing rng stream (a function of run order and call count). This is not a seed-controlled quantity.
2. Seed changes the reset of the scene, so each fresh seed's realized start differs from the sc5000 start. The scorer's `verify_panel_provenance` compares `start_sha256` and the command knobs (which include `seed`) against the original; with fresh seeds it will flag differences by design. Either the prereg's "realized starts" check is meant to be a record of deviation (then use it that way) or the check needs a seed-aware variant — PI decision; I did not edit reversal_scorer.py.
3. `--dev cuda:N` differs between cells in the original g339.jobs (cuda:0-2), kept as in the original. Only the sim renders on gs09 and the policy runs on the Pi, but gs09 GPUs must exist in the container.

## Board-hour estimate
g339: 210 episodes finished in a span of 79.4 s/episode (first to last json mtime, includes the 20 s/ep-class startup spread). 180 x 79.4 s = 3.97 h, plus ~2 min setup. The g379 chain (210 eps) took ~6.5 h = 111 s/ep, so a range of 4.0–6.2 h; inside the 12 board-hour cap.

## Cleanup
Deleted the scratch copy of g339.jobs and `__pycache__`. Kept everything in code/ and this file.
