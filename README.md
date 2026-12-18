# Running a robot policy fully on a Raspberry Pi 5 + Hailo-8L

CSED490F (Deep Learning Implementation) team 6 project.

We distil π0.5 (3.6B) into a small policy that runs **entirely on a Raspberry Pi 5 with a Hailo-8L NPU**. A 9.5M CNN encoder runs on the NPU and a flow-matching action head runs on the Pi CPU, at 32-47 ms per decision. We evaluate it on LIBERO, including harder variants (moving objects, sudden jumps, camera / layout / appearance perturbations, LIBERO-Plus, LIBERO-PRO), in simulation and on the real board (hardware-in-the-loop).

**Main report: [docs/PI_RESULTS.md](docs/PI_RESULTS.md)**, results measured on the real board first, simulation-only results listed separately.

## Key results (details and confidence intervals in the main report)

| Result | Where |
|---|---|
| The whole policy runs on the board: 32-47 ms per decision, 0.42-0.56 J, stable for 30 min | board |
| DAgger from π0.5 beats demo-only training on all four LIBERO suites (+9.5 to +20.8 points) | board |
| TurboVLA (216M) on the Pi CPU loses by 30 points on Object (53 vs. 83); on official LIBERO-Plus / LIBERO-PRO ours ≈ TurboVLA, π0.5 far ahead | board + sim |
| Distillation from perturbed teacher data fixes camera rotation (board: +15 on Spatial, +55 / +60 on LIBERO-10) and object-position shifts (+33 / +18 board). The proper baseline, π0.5 driving under the perturbation with the student copying it (behaviour cloning), matches or beats DAgger on every fix (viewpoint 68 vs. 61, board 66; appearance 91.7 vs. 81.7, −10 [−20, −2] for DAgger; layout 65 vs. 76, n.s.) | board + sim |
| The fixes are perturbation-specific: the camera fix transfers to LIBERO-Plus camera tasks, the position fix does not transfer to added-distractor layouts | sim |
| Appearance-perturbation training fixes LIBERO-Plus sensor noise / background on held-out tasks: 85 vs. 45 on the board for Spatial (sim 82), 86.7 vs. 71.7 for Object (sim 86.7) | board |
| Official LIBERO-Plus on the board with the fixed heads: 65.9 vs. 50.0 for the unfixed distilled heads on 82 held-out tasks (+15.9 [+6, +27]) | board |
| **One 12M head on the Pi, distilled from π0.5's perturbed rollouts across all LIBERO-Plus families, scores 84.8 on LIBERO-Plus Spatial on the board** (105 tasks × 2 init states; π0.5 89.5 in sim on the same 210 cells, −4.8 [−10.5, +1.0]; TurboVLA 57.1), 81.0 on Object and 62.9 on LIBERO-10 on the board (π0.5 88.6 / 81.0). In sim the recipe also holds on Object (79.0) and LIBERO-10 (57.1; the long-horizon gap to π0.5 remains) | board + sim |
| Weakest point vs. π0.5: object identity (before the appearance fix also sensor noise −68, background −53 on LIBERO-Plus) (LIBERO-PRO position swap: ours 0.8%, π0.5 22.5%) | sim |
| Board and simulation agree within 10 points in the board tests (layout, jumps, 20 cm/s belt, LIBERO-Plus), with one exception: the fixed-camera head at 30° scores 19 points *higher* on the board than in simulation (cause not found) | board |

## Repository layout

| Path | Contents |
|---|---|
| `rt_gate/` | **Evaluation harness** `rt_eval_exp.py` (LIBERO + moving belt + perturbations + board client), job launcher `launch.py`, board servers (`pi_policy_server*.py`), analysis scripts in `rt_gate/analysis/` |
| `baselines/` | DAgger training (`train_t2.py`), π0.5 / TurboVLA policy servers (`serve_pi05.py`, `serve_turbovla2.py`), teacher-student diagnostics |
| `vla_gate/` | Policy model (`train_sp.py`, `common.py`), NPU client |
| `enc_sweep/` | Encoder distillation / sweep (x4dn3 encoder) |
| `scripts/` | Environment and run wrappers (`renv.sh`, `rt_run_exp.sh`, `rt_run_plus.sh`, `rt_run_pro.sh`), lost-job rerun helper, an example board chain |
| `demo/` | Side-by-side demo videos: the current ones in `demo/videos/2026-12-18/`, superseded ones in `demo/videos/old/`; and the script that made the old ones |
| `cost_study/` | Separate study: cost of running LLMs / VLMs on the Pi 5 CPU and Hailo-8L |
| `figures/` | Figures used in the reports |
| `docs/` | All write-ups (see below) |

### Documents in `docs/`

| File | What it is |
|---|---|
| [PI_RESULTS.md](docs/PI_RESULTS.md) | Main report (board-first) |
| [CLAIMS.md](docs/CLAIMS.md) | Full claims table with every supported / unsupported claim and its evidence |
| [QUEUE.md](docs/QUEUE.md) | **Lab notebook.** Every experiment with its rule fixed *before* data (pre-registration), then the verdict. Search by run id (`g2xx`, `Q-Pixx`, `P-xxx`). |
| [REVIEW.md](docs/REVIEW.md) | 30-minute progress ticks and progress reviews with decision tables |
| [PART1_HARDWARE.md](docs/PART1_HARDWARE.md), [PART2_LEARNING.md](docs/PART2_LEARNING.md) | Course write-ups: board / NPU compilation, and the learning part |
| [PI_ACCESS.md](docs/PI_ACCESS.md) | How to reach and use the Pi (host, user, port and key are placeholders) |
| [LOOP.md](docs/LOOP.md) | The experiment-loop rules we follow (pre-registration, launch checklist, confound checks) |
| [RELATED.md](docs/RELATED.md), [CRITIQUE.md](docs/CRITIQUE.md), [CANDIDATES.md](docs/CANDIDATES.md) | Related work, self-critique, project-topic candidates |
| `progress/`, `proposal/`, `archive/` | Progress reports, the proposal, old drafts |

## How to follow up

### 1. Environment (server)
- Python env with LeRobot 0.4.4, LIBERO (hf-libero), robosuite, MuJoCo (EGL), torch. Source [scripts/renv.sh](scripts/renv.sh) for the rendering / LIBERO variables. Our server used `/SSD/dl_imp_vla/env`; adjust the paths in the wrappers.
- Checkpoints, datasets and DAgger rounds are **not in git** (too large). They lived in `/SSD/dl_imp_vla/{ckpt,turbo_ft,data}` on our server. The π0.5 teacher is `lerobot/pi05_libero_finetuned`; TurboVLA is the official LIBERO checkpoint.

### 2. Evaluate a policy in simulation
```bash
scripts/rt_run_exp.sh --policy sp --ckpt t2_ours_dagger2.pt --suite libero_spatial \
  --belt rand --v 10 --rel 0.03 --grel 0.06 --E 8 --d 2 --mode async --nfe 4 \
  --task 0 --eps 5 --seed 5000 --init0 0 --dev cuda:0 --trace 1 --out out.json
```
- `--d` / `--mode` model the decision latency in 50 ms control steps (async: the robot keeps executing the old plan; sync: it waits).
- Perturbations: `--campose 30,0` (camera orbit), `--initpos 8` (target moved 8 cm), `--swappos 1` (target swaps place with another object), `--jump 6,8` (sudden 6 cm jump mid-approach), `--pnoise/--pblur` (image noise).
- Remote baselines: `--policy remote --rport PORT` against `baselines/serve_pi05.py` or `serve_turbovla2.py`.
- Batches: write one job per line in `NAME.jobs`, then `python rt_gate/launch.py NAME --exp` (it smoke-tests one job first). Paired cluster-bootstrap comparisons: `rt_gate/analysis/compare.py`, `did4.py`.

### 3. Run on the real board (hardware-in-the-loop)
- See [docs/PI_ACCESS.md](docs/PI_ACCESS.md). Put the Pi connection settings in an **untracked** `pi.env` at the project root (`PI_HOST`, `PI_PORT`, `PI_USER`, `PI_KEY`); never commit keys or hosts.
- On the Pi: `npu_server.py x4dn3` (Hailo encoder) and `rt_gate/pi_policy_server.py <head>_pi_full.pt`, then an SSH tunnel on port 9912. The harness uses `--policy pi --dauto 1`, so the measured Pi compute time sets the delay of every decision.
- [scripts/example_board_chain_qpi19.sh](scripts/example_board_chain_qpi19.sh) starts the Pi servers and the tunnel, runs a batch and stops everything again.

### 4. Train a DAgger head
- Collect: run the harness with `--rec FILE.npz --label_rport <pi05 port>`; π0.5 labels every visited state. Add a perturbation flag to collect perturbation-DAgger data.
- Train: `python baselines/train_t2.py --feat ours --suite {spatial,object,goal,ten} --dagger "round1/*.npz,round2/*.npz" --out head.pt`. Always train an equal-data control round without the perturbation.

### 5. Official harder benchmarks
- **LIBERO-Plus** ([sylvestf/LIBERO-plus](https://github.com/sylvestf/LIBERO-plus)) and **LIBERO-PRO** ([Zxy-MLlab/LIBERO-PRO](https://github.com/Zxy-MLlab/LIBERO-PRO)) each replace the `libero` package, so give each its own copy of the env.
- Use [scripts/rt_run_plus.sh](scripts/rt_run_plus.sh) / [scripts/rt_run_pro.sh](scripts/rt_run_pro.sh) as the job wrappers.
- Fixes we needed:
  - LIBERO-Plus: ImageMagick for the Wand package (we used a private conda prefix plus a `sitecustomize` preload), `np.float_` → `np.float64` in its noise code, and LeRobot's init-state loader calling the benchmark's own `get_task_init_states`.
  - LIBERO-PRO: `gym`, and `--desc_from_bddl 1` for its language suites.
- See the 2026-11-28 entries of [docs/QUEUE.md](docs/QUEUE.md).

### 6. Open directions (from the last progress reviews)
- **Object identity:** on LIBERO-PRO position swap every LIBERO-trained policy fails (π0.5 22.5%). Six methods (swap data, text-attention, attention supervision, counterfactual teacher queries as labels and as rollouts) did not give the student swap success. π0.5's swap labels are location-anchored, so identity is bounded by the teacher (docs/QUEUE.md, 2026-11-29). A teacher with identity grounding is needed.
- **Collect teacher rollouts, not DAgger:** for perturbation robustness, recording π0.5's own rollouts under the perturbation (`--takeover 0,0`, train with `--tk_filter 0`) is cheaper and at least as good. Composition of several perturbations in one round is the open problem (mixed DAgger lost the layout fix on the board; P-BCMIX tests the BC version).
- **Instruction robustness:** LIBERO-Plus's tagged instructions cost our CLIP-conditioned head ~13 points. Instruction-suffix augmentation recovered about half (not significant at n = 90).
- Conventions: fix each rule in `docs/QUEUE.md` *before* collecting data, compare against an equal-data control, and report failure phases / decision delays, not only success rates.
