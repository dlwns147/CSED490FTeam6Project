# E-0021 execution report — Which policies lift and place the named object on crossed Object scenes?

## Question
On matched crossed LIBERO-Object cells (the object name and the trained slot are decoupled), do the frozen
pi0.5 teacher (3.6B) or the BC-adapted TurboVLA (216M) first-lift and place the *instruction-named* object
more often than the frozen BCall head deployed on the board (the 12M distilled head, reused from E-0010),
while still succeeding on the standard, original-layout task? This is a diagnostic baseline for C-0026
(the named-first-lift / named-placement behaviour of the teacher and of the 216M model on our exact crossed
cells was previously unmeasured).

## Summary (facts only; interpretation is left to S8)
Measured, over 10 LIBERO-Object tasks x 5 pinned resets x 2 crossed layouts = 100 crossed episodes per policy,
paired against the same BCall rows:
- **pi0.5 teacher** first-lifts the named object on **0.22** of crossed episodes and places it on **0.15**,
  versus BCall **0.05 / 0.05**. Paired differences vs BCall: named first lift **+0.17** (95% CI [0.04, 0.33]),
  named placement **+0.10** (95% CI [0.02, 0.19]); both intervals exclude 0.
- **BC-TurboVLA** first-lifts the named object on **0.00** and places it on **0.00**; paired differences vs
  BCall **-0.05 / -0.05** (95% CI [-0.15, 0.0] for both); neither interval excludes 0 above.
- Standard competence on the s0A control (original layout, original instruction) is high for all: BCall **1.00**,
  pi0.5 **0.98**, TurboVLA **0.96** (50 episodes each).
All policies still send most crossed first-lifts to the trained-slot occupant (BCall 0.66, pi0.5 0.55, TurboVLA 0.90).

## What was run and how it differs from the baseline
Design (exactly as pre-registered): three LIBERO-Object `--xinst SWAP,INSTR` cells per policy —
`s0A` (swap 0, instruction names A = the original control), `s0B` (swap 0, instruction renamed to B) and
`s1A` (swap 1, instruction names A) — over tasks 0-9, 5 pinned resets each (rollout seed 9500, `--init0 60`),
one run per cell. `s0A` is the original-layout original-instruction standard control (named object = trained-slot
occupant). `s0B` and `s1A` are the two crossed layouts (named object != trained-slot occupant). The 4th cell `s1B`
is neither crossed nor the standard control and was not run (150 cells per policy = 3 layouts x 10 tasks x 5 resets).

The **only** change from E-0010's frozen-BCall rows is the driving policy. Everything else is held identical for
pairing: same suite (`libero_object`), same execution schedule (`--E 8 --d 2 --mode async`, 8-action execution
interval, 2-step asynchronous delay), same reset seed (9500) and `--init0 60`, same crossed-cell construction, and
the same base environment/wrapper (`rt_run_exp.sh`). The two baselines are served out of process and reached with
`--policy remote --rport PORT`:
- **pi0.5 teacher**: `baselines/serve_pi05.py` loading `lerobot/pi05_libero_finetuned` (3,616,757,520 params, action
  chunk 50).
- **BC-TurboVLA**: `baselines/serve_turbovla2.py` loading `/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth`
  (216,073,239 params, action chunk 12) — the BC-adapted checkpoint fine-tuned on pi0.5-driven BCall rollouts (g302).
- **frozen BCall** reference rows are reused from E-0010/g363 (checkpoint `t2_obj_dagger3bcall.pt`,
  md5 `d75d76730f22dd58b102755a4ab53358`, `--policy sp`), after verifying they match on every paired cell (below).

## Exact commands
From the repository root, every measured command went through the job wrapper
`/SSD/dl_imp_vla/env/bin/python -m rloop --root /NAS/SJ/POSTECH/dl_imp/project job --exp E-0021 [--gpus N] -- ...`.

Known-answer scorer test (no GPU):
```
/SSD/dl_imp_vla/env/bin/python experiments/E-0021/code/test_scorer.py
```
GPU smoke test (one task, s0A, 2 eps, per model):
```
<job --gpus 1> /SSD/dl_imp_vla/env/bin/python experiments/E-0021/code/run_cells.py \
    --model pi05  --gpus 0 --srv_per_gpu 1 --tasks 0 --cells s0A --eps 2 --tag smoke
<job --gpus 1> ...  --model turbo --gpus 3 ...
```
Full panels (30 cells each, s0A/s0B/s1A x tasks 0-9 x 5 eps):
```
<job --gpus 3> /SSD/dl_imp_vla/env/bin/python experiments/E-0021/code/run_cells.py \
    --model pi05  --gpus 0,2,3 --srv_per_gpu 2 --tasks 0,1,2,3,4,5,6,7,8,9 --cells s0A,s0B,s1A --eps 5 --tag full
<job --gpus 3> ...  --model turbo ...
```
`run_cells.py` starts one server per (gpu x replica) slot, waits for each to print `ready PORT`, then runs each
cell as (verbatim schedule, pi0.5 example on port 10300/GPU 0):
```
rt_run_exp.sh --policy remote --rport 10300 --suite libero_object --v 0 --E 8 --d 2 --mode async --nfe 4 \
    --task <0..9> --eps 5 --seed 9500 --init0 60 --xinst <0,A|0,B|1,A> --trace 1 --dev cuda:<0|2|3> \
    --out experiments/E-0021/results/rollouts/<pi05|turbo>_<s0A|s0B|s1A>_t<task>.json
```
Scoring and figures (no GPU):
```
/SSD/dl_imp_vla/env/bin/python experiments/E-0021/code/score.py experiments/E-0021/results/rollouts /SSD/dl_imp_vla/rt/g363 experiments/E-0021/results
/SSD/dl_imp_vla/env/bin/python experiments/E-0021/code/figs.py
```

## Environment
GS11, local executor (no SLURM). Rollouts on GPUs 0, 2, 3 (GPU 1 left for a concurrent E-0019 board run; the Pi
was never touched — this is a pure sim experiment, no board or training time). Simulator: `rt_gate/rt_eval_exp.py`
in the base env `/SSD/dl_imp_vla/env` via `rt_run_exp.sh` (EGL/MUJOCO_GL off-screen, `LIBERO_CONFIG_PATH=.../libero_cfg`).
pi0.5 server uses `PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site`; TurboVLA server uses the base env. Policy md5s are
in `results/checkpoint_md5.txt`.

## Metrics and scoring
Named object, named-first-lift and named-placement are scored exactly as in the project's `rt_gate/analysis/p_mix.py`
(replicated in `code/score.py`): the named object is A if the instruction names A else B; named first lift = the first
object lifted >=2 cm with a 3-step grasp equals the named object; named placement = that object's final xy is within
7 cm of the basket and above the basket base. Crossed metrics pool the two crossed layouts (equal 50/50 episodes).
Paired differences vs BCall use 20,000 whole-task bootstrap draws, seed 20261201 (same as p_mix.py).

## Results (predicted vs observed)
Prediction threshold for every row is "difference > 0" (direction: above). Units are fractions of crossed episodes
(100 per policy); BCall reference in parentheses. CI = 95% whole-task bootstrap.

| Claim | Metric | Group | Predicted | Observed difference (CI) | Rate (vs BCall) | Excludes 0 above? |
|---|---|---|---|---|---|---|
| C-0026 | crossed_named_first_lift_difference_vs_bcall | pi05 | > 0 | **+0.17** ([0.04, 0.33]) | 0.22 (0.05) | yes |
| C-0026 | crossed_named_placement_difference_vs_bcall | pi05 | > 0 | **+0.10** ([0.02, 0.19]) | 0.15 (0.05) | yes |
| C-0026 | crossed_named_first_lift_difference_vs_bcall | turbovla | > 0 | **-0.05** ([-0.15, 0.0]) | 0.00 (0.05) | no |
| C-0026 | crossed_named_placement_difference_vs_bcall | turbovla | > 0 | **-0.05** ([-0.15, 0.0]) | 0.00 (0.05) | no |

Per crossed layout (named first lift / named placement rate; paired diff vs BCall):
| Policy | s0B first-lift | s0B placement | s1A first-lift | s1A placement |
|---|---|---|---|---|
| BCall (ref) | 0.10 | 0.10 | 0.00 | 0.00 |
| pi0.5 | 0.22 (+0.12, [0.0, 0.26]) | 0.14 (+0.04, [0.0, 0.12]) | 0.22 (+0.22, [0.0, 0.50]) | 0.16 (+0.16, [0.0, 0.34]) |
| TurboVLA | 0.00 (-0.10, [-0.30, 0.0]) | 0.00 (-0.10, [-0.30, 0.0]) | 0.00 (0.00, [0.0, 0.0]) | 0.00 (0.00, [0.0, 0.0]) |

First lift identity on crossed cells (fraction of 100 episodes): named / slot-occupant / other / none —
BCall 0.05 / 0.66 / 0.14 / 0.15; pi0.5 0.22 / 0.55 / 0.15 / 0.08; TurboVLA 0.00 / 0.90 / 0.00 / 0.10.
First-lift x named-placement cross-tab (pi0.5): of 22 named first-lifts, 15 led to named placement and 7 did not;
77 of 100 crossed episodes failed named placement after some non-named lift, 8 after no lift. TurboVLA: 0 named
first-lifts; 90 slot-occupant lifts, 10 no-lift; all 100 crossed episodes fail named placement.

Standard competence control (s0A, 50 episodes, env success flag `ok`): BCall 1.00, pi0.5 0.98
(diff -0.02, CI [-0.06, 0.0]), TurboVLA 0.96 (diff -0.04, CI [-0.10, 0.0]).

The machine-readable numbers are in `results/metrics.json` (prediction metrics) and `results/score_detail.json`
(all rates, CIs, per-layer and cross-tab). Raw per-episode traces are in `results/rollouts/`.

## Checks
- **Known-answer scorer test** (`code/test_scorer.py`): PASSED. Synthetic trajectories that lift-and-place only A,
  only B, and neither were each rescored under both instruction names and under both layouts; credit (named first
  lift and named placement) tracked the physically placed identity, relabelling flipped it, and no-lift trajectories
  gave zero named lift and zero named placement (placing A never credited B and vice versa).
- **GPU smoke test** (s0A, 2 eps each): both servers started and answered; both policies realised the common
  schedule (per-episode acts ~140-145, inferences ~18-19, 2 delay holds), succeeded 2/2 on the standard control, and
  emitted valid `xinst` records with first-lift and final positions. TurboVLA's 216M checkpoint is therefore
  Object-suite applicable (prereg required this check); neither system needed the native-schedule fallback.
- **BCall-reuse validation**: for all 300 paired crossed/control rows the object identities (A/B), instruction text
  and crossed-cell construction match between the new rollouts and the reused E-0010 BCall rows; reset scenes are
  deterministic from the shared seed 9500 / `--init0 60` / suite. BCall checkpoint md5 matches E-0010.
- **Loader sanity**: the scorer reproduces BCall's crossed rates (0.05 / 0.05) and perfect standard control (1.00)
  directly from the reused g363 traces.

## Deviations from the prereg
None in design, cells, seeds, schedule or budget. Note (not a deviation): the prereg's prospective
standard-retention control (the lower bound of the s0A success difference vs BCall must exceed -5 percentage
points) is marginally not met — pi0.5 -0.06 and TurboVLA -0.10 lower bounds — because BCall's s0A success is a
ceiling of 1.00 (50/50) while pi0.5 missed 1 and TurboVLA missed 2 of 50; absolute standard success stays >=0.96
for both. This is reported for S8 to weigh; it does not change any run.

## Caveats
- One rollout seed (9500) and one checkpoint per system, as pre-registered; these are single-run rates, not
  seed-averaged. CIs are over task resampling only.
- The crossed first-lift/placement endpoints are descriptive scores computed from simulator object poses, not the
  LIBERO success flag (which is defined for the original instruction only); the known-answer test validates them.
- The BC-TurboVLA checkpoint was BC-adapted on pi0.5-driven LIBERO-Spatial rollouts and applied here to
  LIBERO-Object; it retains 0.96 standard Object success but never follows the crossed name.
- Total measured compute 2.27 GPU-h (smoke 0.07 + pi0.5 1.20 + TurboVLA 1.00), within the prereg's 6 GPU-h cap.
