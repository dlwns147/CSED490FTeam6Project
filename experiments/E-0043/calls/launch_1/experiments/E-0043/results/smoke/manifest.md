# Manifest (E-0043 stage S, code hash bba7de7fed095e8b37d6827c9955edb4a0f05d5d01579ab22406de8e79bf4f55)
Launch: `bash experiments/E-0043/code/launch.sh full` (after the lock; `launch.sh dry4 --dry 1 --tasks 1,6` for this smoke), then `bash experiments/E-0043/code/finalize.sh full`. Loaded files: results/config.json, units.json, ranges.json, tv_pi_ms.json, tv_pi_ms_rel.json (all hashed into CODE_REV by launch.sh).
Smoke run: `bash experiments/E-0043/code/smoke.sh` (results/smoke/smoke.out).
| registered quantity | computed at | scorer / data | smoke rows |
|---|---|---|---|
| episode time, T = solved / total time per minute | code/analyze.py `load` (q[k]['s'], 'ok') and `rate` | analyze.py reads results of rt_eval_e43.py | results/smoke/per_unit.jsonl metrics success_60s, episode_s |
| R = T(OURS)/T(TV), Dy = Y(OURS) - Y(TV), moving | code/analyze.py `contrast` (X = OURS, Y = TV; ratio = rate(X)/rate(Y), diff = X.ok - Y.ok) via `main` C['OURS / TV | mov'] | 95% two-level bootstrap `Boot`, 20000, seed 20261218 | stage.json contrasts |
| per-panel ordered verdict (LOSS, then WIN, else OPEN) | code/analyze.py `panel` | same | stage.json panel_verdicts |
| rule: SIM-LOSS if full panel LOSS; SIM-WIN only if both panels WIN; else OPEN | code/analyze.py `verdict`, used in `main` (V) | scripts/score.py reads rule_win / rule_loss rows (`unit: rule`) | per_unit.jsonl rows metric rule_win / rule_loss, groups OURS and TV |
| leave-one-task-out | analyze.py `main` loo | same bootstrap | stage.json leave_one_task_out |
| T(TV0)/T(TV), T(OURS)/T(TV0) (no cause sentence) | analyze.py `main` ratios_moving | same | stage.json ratios_moving |
| delay of TV / TVX per decision | code/make_runner.py (patched into rt_eval_e43.py: DDF draw with u = DMR.random()) with --dd_file from code/gen_jobs.py `DF(k)`; allowed steps checked in analyze.py `load` ('delay rule', 'delay file') | tv_pi_ms_rel.json (TV), tv_pi_ms.json (TVX) | result files args.dd_file |
| TV checkpoint | results/config.json board_checkpoint; gen_jobs.py ARM; analyze.py `load` 'checkpoint' (rck) | -- | args.rck |
| units, seeds | code/gen_jobs.py `chunks`, seed = seed_base + 100 task + init0 | results/units.json | analyze.py `load` 'seed' |
