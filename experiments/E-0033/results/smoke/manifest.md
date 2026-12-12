# E-0033 smoke manifest
Quantities are registered in prereg.md as a *selection rule* (no `predictions` block, so scripts/score.py cannot compute a verdict; see report.md "Problems").

| registered quantity / rule | computed by | scorer | units / split | smoke rows that carry it |
|---|---|---|---|---|
| success per episode (F1-F3: env `is_success`; F4: switched-to object lifted >= 3 cm after the switch and inside the basket's contain region) | `code/rt_eval_e33.py` (env success: line of `ok|=` in the episode loop; F4: `E33['ok_new']`, lines ~810-816) -> `code/analyze.py:13` | analyze.py | 1 unit = 1 episode (task x init state 0-4; 10 tasks x 5 = 50 per family x setting x arm); no split | results/smoke/per_unit.jsonl (16 jobs x 2 episodes: task 0, init 0-1) |
| success(L0) - success(L2), 95% CI | `code/analyze.py:32-47` (`boot_diff`: cluster bootstrap over tasks, paired by (task, episode), 20k draws, seed 20261201) | analyze.py | per family x setting | results/smoke/selection.md, selection.json; synthetic decision cases: results/smoke/decision_cases.md |
| SPEED-SENSITIVE (>= 20 pp, lower bound > 0, L0 >= 40%) | `code/analyze.py:46` | analyze.py | per family x setting | decision cases A-D |
| E-0034 task (largest L0-L2 gap among sensitive cells whose pi0.5 reference is not > L0 + 10 pp) | `code/analyze.py:53-55` | analyze.py | all cells | decision cases E1-E3, F |
| failure phase (approach / grasp / transport / place; F4 no_switch) | `code/analyze.py:15-21` from rows' `t_lift`, `dmin`, `e33.drmin` | analyze.py | failures | results/smoke/mechanism.md |
| target displacement between observation and action onset (F1-F3); at the first close command | `code/rt_eval_e33.py` (`E33['arr']`, `_disp`, lines ~1095-1104): object / receptacle xy at the observation step vs at the step the plan arrived | analyze.py | per decision, averaged per episode | mechanism.md, outputs.jsonl (`disp_tgt`, `disp_rec`, `disp_close`) |
| pi0.5 per-decision latency, RTX 3090, incl. pre/post-processing | `code/pi05_latency.py` | - | 40 calls after 5 warm-up | results/latency/pi05_latency.json |

Flags added behind `rt_eval_e33.py` (built from rt_gate/rt_eval_exp31.py by `code/make_runner.py`, nothing else changed; unchanged-behaviour check in smoke.md):
- F1 fast belt: existing `--belt rand --v 15|25 --amp 10 --rel 0.03` (release belt, random reversals, mean run 1 s).
- F2 `--f2 LO,HI` (cm): after the first plan arrives + U{5..40} steps, if the target is not lifted and the gripper not closed, teleport the target LO..HI cm in a seeded direction (rotated until >= 8 cm from every other object), once.
- F3 `--recbelt 1 --belt rand --v V`: the receptacle (`obj_of_interest[1]`: plate / basket) rides the belt (target stays still) until the target has been lifted and the gripper opens (release), then it stops.
- F4 `--f4 1` (LIBERO-Object): at first plan arrival + U{5..40} steps (target not yet lifted) the head's text embedding is replaced by "pick up the <other object> and place it in the basket" (other object seeded among the free objects).
- Latency arms (jobs from `code/gen_jobs.py`): L0 `--d 2 --dauto 1 --dd_mix 0.07 --mode async` (delay 1 step with p=0.93, 2 with p=0.07, E-0031 fast-chain distribution; no board in the loop); L1 `--d 7 --mode async` (0.35 s); L2 `--d 24 --mode async --from_start 1` (1.2 s); SAT `--d 24 --mode sync` (arm holds while the plan is computed).
- Policy: `--policy sp --ckpt t2_ours_dagger3bcall.pt` (Spatial, F1-F3) / `t2_obj_dagger3bcall.pt` (Object, F4), E 8, nfe 4, `--trace 1`.

Launch commands: `bash experiments/E-0033/code/launch.sh first` (runs `code/run_screen.sh` -> `gen_jobs.py` + `pool.sh` on gs09 GPUs 4-7, 2 clients per GPU); finalize: `bash experiments/E-0033/code/finalize.sh first`.
Loaded configuration: `code/run_e33.sh` (renv.sh; /SSD/dl_imp_vla/env/bin/python; EGL via work/E-0033/gl_nv copied from E-0031); checkpoints /SSD/dl_imp_vla/ckpt/t2_ours_dagger3bcall.pt, t2_obj_dagger3bcall.pt; no other config file.
