# E-0025 prep_2 (2026-12-12) — fix round, board chain still NOT started

No Pi contact, no board job, no jobs.jsonl line. gs09 was used read-only for the chain files plus one CPU/EGL reset-only check in `dlimp` (GPUs idle, none selected).
Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, in experiments/E-0025): `cb93e4ea2fb5f81f34076ba52db090867bf409874343497c9bd0a604fe2dae95`.

## (1) --reset-seed
- Changed **outside the experiment folder**: `rt_gate/rt_eval_exp.py` (login checkout, uncommitted): new arg `--reset-seed` (dest `reset_seed`, default None) and the reset line now reads `env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep])`. `--seed` still drives torch/np/other client streams. With no flag nothing changes.
- Which copy runs: rt_run_plus.sh (`/SSD/dl_imp_vla/rt_run_plus.sh` in dlimp) execs `/NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py` = the **gs09 run checkout**, a separate copy (md5 14d04470…, no `reset_seed`). **The PI must commit and pull this file on gs09 before launch.** I did not touch that copy. `launch.sh` refuses (exit 3) and `g380.sh` aborts (exit 3, writes g380.fail) if that file lacks `A.reset_seed`; g380.sh also records its sha256 as `runner` in manifest.txt.
- `code/make_jobs.py` now writes `--reset-seed 5000 --seed <fresh>`; `code/g380.jobs` regenerated: 180 lines, outputs and order identical to the frozen version (checked), only `--reset-seed 5000` added.

## (2) Reset-only check — `results/sanity/reset_check.txt` (code/reset_check.py, code/run_reset_check.sh, code/inner.sh)
4 cells (Language t1002, t1009; Robot-init t270, t291), env_plus in dlimp on gs09, no policy/Pi, same env construction as rt_eval_exp (suite libero_spatial, init0 0, ep 0). Reset seeds 5000 (control), 5101, 5207, 5349, 5000 again.
- Computed start_sha256 equals the g339 record in **20 of 20** resets (4 cells x 5 reset seeds), after the check's own rounding bug was fixed (first run double-rounded positions; fixed, rerun).
- **Fact that changes prep_1 fact 2: the reset seed does not change the start at all.** 5101/5207/5349 give the same start as 5000 in every cell. The realized start is fixed by the init state (init0+ep), not by the reset seed. So the "5101 gives a different start" teeth check cannot be shown with the seed; `--reset-seed 5000` is harmless but also not what keeps the starts identical. Teeth instead: init_state_id 1 gives a different hash in 4 of 4 cells (that is the only change that moves the start).
- Limits: the check recomputes the simulator-derived columns (obj xyz, eef xyz, finger joints) of tr[0]; columns 0, 7-9, 12-14 (t, gripper cmd, belt v, held, executed xyz action at t=0) are taken from the g339 record, not recomputed. It does not run the real runner file (no policy-free mode); it asserts the reset line text of the edited rt_eval_exp.py contains `A.reset_seed`.
- Other consequence: since scene resets are seed-independent, the fresh seeds can differ only through the client torch/np seeds (which, with the Pi policy, reach nothing that drives the Pi head: see (5)) and the Pi server rng stream. Whether repeats will differ at all beyond the Pi noise/timing is open; this is a risk for the prereg's manipulated variable.

## (3) Seed-aware provenance (`code/reversal_scorer.py`)
- `COMMAND_KNOBS` gains `reset_seed` (dropped from the record when None/absent, so original g339 records and frozen_provenance.json are unchanged).
- `verify_panel_provenance(..., seed_aware=False)`; default strict behaviour is unchanged. With `seed_aware=True`: realized start required and identical (missing start is an error), instruction identical, all knobs except `seed`/`reset_seed` identical, and the effective reset seed (`reset_seed` else `seed`) must equal the original cell's. Anything else is an issue.
- `finalize_scores.py` now actually calls it (prep_1's finalize did not call provenance at all) for all 6 panels with `seed_aware=True`; any issue writes results/provenance_issues.txt and exits non-zero with no finalize.done.
- `code/sanity_test.py` extended with planted cases: seed-only difference accepted; different start rejected; other knob (nfe) rejected; moved reset seed rejected; missing start rejected; strict mode still flags a seed difference. Run on gs09 (needs g339): **SANITY PASSED 20/20** (13 earlier checks + 7 new), result in results/sanity/sanity_result.json. New fixture dirs under results/sanity/fixtures/prov_*.

## (4) Finalize smoke on planted g380-format files (temp dir, deleted)
`code/plant_g380.py` builds 180 files from frozen_provenance.json (6 complete panels, seed-only differences, reset_seed 5000), `finalize_scores.py` run with `E25_DIR=<tmp>`:
- complete planted: passes, writes finalize.done; gaps {5101: -1, 5207: -1, 5349: -2}, placements per panel 18-22, reversals 10-14 per pair (planted random outcomes, not data).
- one Robot-init start changed: rejected ("realized start differs"), no finalize.done.
- one Language cell missing (179 files): rejected by the loader (frozen cell set), no finalize.done.
- reset_seed 5101 on one cell per family: rejected (2 issues), no finalize.done.
- `python scripts/score.py experiments/E-0025 --results <tmp>/results` on the complete planted set: no problems (verdict none, 0 win/kill rows, lock ok).
Not run end to end: the ssh/rsync/`g380.done` part of finalize.sh (needs a finished chain); `bash -n` passes. Temp dirs deleted.

## (5) Deviation to carry into the report
The Pi flow-head noise comes from the server's rng (`np.random.default_rng(0)` at server start, `rt_gate/pi_policy_server.py:43`), continuing over the chain; it is **not** driven by the evaluation seed. Repeats of a cell differ through that stream (a function of run order and call count) and through the client seeds, and through timing/measured delay. With (2), the evaluation seed does not move the scene either.

## (6) launch.sh
Rewritten: starts the chain with `docker exec -d dlimp bash -c 'exec bash …/g380.sh > …/g380_launch.log …'`, then reads the **gs09 host pid** from `docker top dlimp` (pattern `[g]380.sh`), records `host` = `hostname -s` of gs09 and `pid_ns`. Exits 4 without a line if the chain is not found. The capture pattern was tested on a `sleep 77` started the same way (host pid returned, then killed by exact match); the chain itself was not started, so the `docker top` line for g380.sh is untested.

## Remaining risks
1. The runner change must be pulled on gs09 (guards in launch.sh / g380.sh).
2. Seeds change neither scene nor Pi noise: fresh repeats may differ only via the server rng stream and timing. Report as deviation; the PI may want a different handle (e.g. a seed sent to the server) — not done, outside this brief.
3. The start fingerprint covers only the t=0 row; planted checks cover it, real fresh files untested.
4. Rest of g380.sh/finalize.sh not run end to end (no board).

## Files changed
Outside the folder: `rt_gate/rt_eval_exp.py`. Inside: code/{make_jobs.py, g380.jobs, g380.sh, launch.sh, reversal_scorer.py, sanity_test.py, finalize_scores.py} (changed); code/{reset_check.py, run_reset_check.sh, inner.sh, plant_g380.py} (new); results/sanity/{reset_check.txt, sanity_result.json, fixtures/prov_*}.

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0025 (copies of code + test dir, <1 MB), scratchpad plant dirs / g339.jobs copy / old g380.jobs copy, __pycache__. Left: everything in code/ and results/sanity (cited above).
