# E-0036 smoke manifest

Code: `experiments/E-0036/code/` (hash in smoke.md). Runner = copy of `experiments/E-0035/code/rt_eval_e35.py` with 3 additions (marked "E-0036"): `--rc`, `--actlog`, per-decision / release logging.

| registered quantity | computed at | scorer / units / split | smoke rows |
|--|--|--|--|
| env success at 60 s (F3 v10), per arm | rt_eval_e36.py: `ok` (rows[].ok, env `is_success`, wallcap 1200 steps = 60 s) -> `analyze.py:build` (metric `success_60s`, group E8/RC, unit `F3_t{task}_i{init}`) | score.py rows win/kill; no split; 200 units per arm in the full run | per_unit.jsonl: F3 2 units x 2 arms |
| RC - E8 paired difference, task-cluster bootstrap | `analyze.py:decide` / `boot` (20k, seed 20261201); score.py computes the same row difference | verdict_record.json + score.py | smoke verdict_record.json; cases.json |
| static RC - E8 lower bound > -5 pp | `analyze.py:decide` (family `static`, metric `success_220steps_static`, wallcap 220) | analyze.py only (score.py has no row for it) | per_unit.jsonl: static 5 units x 2 arms |
| F2 d8t descriptive | same, family F2 (`success_60s_F2`) | descriptive | none |
| RC rule (execute through predicted open at index k > E+d-1 while closed) | rt_eval_e36.py:740-748 (`_kop`, `_post`, `nxt=max(nxt,min(t_plan+_kop,t_plan+P.H-2))`) | per decision `rc.dec[]` | all |
| release events (predicted-open index, executed/postponed, offset at release) | rt_eval_e36.py:822-826 (`rc.rel[]`: t, plan index, hand/target/receptacle pos, off_tgt_rec_xy, off20); `rc.dec[]` has kopen, postponed_by_e8, extended, req, exec_prefix, grip_ch | outputs.jsonl, breakdown.md | all |
| failure phase | `analyze.py:phase` (grasp = never lifted; carry = lifted, no release while lifted; place = released while lifted, not success) | breakdown.md | F3 rows |

Launch commands: smoke `code/smoke.sh` (detached docker exec on gs09, log `/SSD/dl_imp_vla/work/E-0036/out/smoke.log`); full `bash experiments/E-0036/code/launch.sh` -> `code/run_all.sh` -> `gen_jobs.py` + `pool.sh` (8 workers: GPUs 0-3 x 2). Loaded configuration: ckpt `t2_ours_para_t.pt`; args `--policy sp --suite libero_spatial --d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4` (same as E-0035 eval; F3 `--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03`; F2 `--f2 8,8 --tstar 26`); renv `/SSD/dl_imp_vla/renv.sh`, EGL from `/SSD/dl_imp_vla/work/E-0034/gl_nv`.
