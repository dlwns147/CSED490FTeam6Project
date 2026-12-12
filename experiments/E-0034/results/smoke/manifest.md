# Manifest (E-0034 stage S)
Prereg has no predictions rows; the quantities and the stage-S rule are computed in code/analyze.py:
- success within deadline (20 s = t_ok <= 400, 30 s = 600, none = 1200-step cap): analyze.py rows loop (`s20s`, `s30s`, `snone`); t_ok = rt_eval_e34.py `t_ok` (first env step with env success, holds counted; line `if ok and t_ok is None: t_ok=t`).
- paired seed difference OURS - TV with task-cluster bootstrap (20k, seed 20261201, 2.5 / 97.5 percentiles): analyze.py `bdiff`; GO / FUTILE / INCONCLUSIVE rule: analyze.py `go`, `fut`, `dec` lines. Seed missing in any arm: dropped from all arms (analyze.py `dropped`), counted in stageS.md.
- Units: LIBERO-Spatial tasks 0-9 x init states 5-14 (`--init0 5 --eps 10`), seed 8000 + 100 x task (E-0033 used init 0-4, seed 7000 + 100 x task). Scorer: analyze.py (score.py has no rows). Split: none.
- Runner: code/rt_eval_e34.py = E-0033 rt_eval_e33b.py with `maxs=10**9` (code/make_runner.py); `--wallcap 1200` bounds the episode in env steps.
- Jobs: code/gen_jobs.py (arms: OURS `--ckpt t2_ours_para_t.pt --d 2 --dauto 1 --dd_mix 0.07 --mode async`; TV `--policy remote --d 24 --mode sync --E 12` against serve_turbovla2.py; PI0 `--policy remote --d 2 --dauto 1 --dd_lo 2 --dd_mix 0.414 --mode async` against serve_pi05.py; F2 `--f2 8,8 --tstar 26`; F3 `--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03`), code/run_stage.sh, pool.sh, servers.sh, run_job.sh. Config files loaded: none beyond the arguments.
- Smoke rows: results/smoke/per_unit.jsonl (6 units x 3 metrics).
