# Research Charter — real-time robot policy on a Raspberry Pi 5 + Hailo-8L

> Adapted 2026-12-02 from the PI goal text of 2026-12-01; restructured 2026-12-12 into the kit's sections (kit
> 2322465). The user's words are in process/goal_sources.md (G-ids). Changes: one line each at the bottom and in
> `process/CHANGELOG.md`.

## 1. Goal
### 1.1 Main goal
Improve, with principled methods (novelty not required, G-14), and fairly measure a distilled robot policy (9.5M int8 NPU encoder +
12M flow head, distilled from π0.5) on a Raspberry Pi 5 + Hailo-8L, **with board-measured results as the primary
evidence** (G-5: a course project; the aim is a policy that runs well on the board), on progressively harder benchmarks, against proper baselines (G-0, G-1). Success: a board-confirmed
improvement on a harder benchmark whose mechanism is supported by an audited experiment, or a board-measured
head-to-head result against a proper baseline (π0.5, TurboVLA) at deployment timing.
**Deliverable components** (kit 616e7e0; status and evidence in RESEARCH.md Now):
- D1 (G-5, G-1): a head that runs well on the Pi + Hailo on a harder benchmark than clean LIBERO-Spatial — acceptance (G-15): board-measured overall success above the strongest baseline deployed on the same board, audited (a better head of our own is optional) — missing: any improvement on a harder benchmark (E-0032 LIBERO-10 recovery, E-0035 dynamic) — in progress.
- D2 (G-7, G-0): a board-measured head-to-head on dynamic tasks against TurboVLA and pi0.5 at their deployment timing — acceptance: board throughput and success at 60 s with task-cluster intervals, all arms on one chain — missing: a head that leads in sim (E-0034 INCONCLUSIVE) and the board run — in progress.
- D3 (one novel idea): dropped by the user 2026-12-19 (G-14). Novelty is no longer a deliverable; existing methods are used under their own names, and no method is called ours without a check.
### 1.2 Areas
- The aim of D1 and D2 (G-18, 2026-12-19): show that our method suits environments that require a fast reaction. The environment itself must punish a slow policy; a time limit chosen by us on a scene at rest does not show it. Checks that cannot change this answer are left out.
- Tasks our policy can do well (G-11, 2026-12-19): D1 and D2 centre on suites and motions where the records show our policy strong. The choice is fixed before new results, its reason is written down, results are reported as holding for that scope, and the recorded weaker settings (LIBERO-10, swapped positions, moving plate against pi0.5) stay in the report.
- Both goals are a comparison with the other baselines, measured where our policy can do better (G-15, 2026-12-19): D1 = our policy on the board above the strongest baseline that runs on the same board, on a benchmark harder than clean LIBERO; D2 = the same on moving targets, with pi0.5 beside it at its own deployment timing. The setting is chosen for a stated reason and from development or older data, fixed before the confirming run, confirmed on units not used for the choice, and reported with its scope, how it was chosen, and the settings where we tie or lose.
- Overall success decides D1 (G-12, 2026-12-19): the criterion is the overall success of the chosen suite, equal weight per family; a gain in one family alone is a breakdown line, not an improvement.
- D2 task (G-13, 2026-12-19, for now): the bowl rests until grasped, the plate moves at 10 cm/s through contact and release, success = the bowl stays on it 3 s including a reversal. It does not measure catching a moving object; reports say so.
- Dynamic benchmark validity (G-10, 2026-12-18): motion must continue until the success check; the E-0033 families (release belt, receptacle that stops on release, 2 s resting endpoint, one-shot contact-gated teleport) become static after first contact and are superseded for D2 claims by the continuous-motion families of E-0038.
- Priority (G-7): hard tasks where the on-board policy's advantage matters — fast on-device decisions under real,
  variable timing (moving / perturbed / changing targets) — compared with π0.5 and TurboVLA at their deployment timing.
- Instruction grounding on the board: object names, crossed / swapped positions (G-1; thesis T-1).
- Language robustness without an off-board language model: paraphrases (G-1; T-2).
- Board-vs-sim deployment gap, repeatability and timing (G-1; T-3).
- Harder benchmarks: LIBERO-Plus, LIBERO-PRO, moving / perturbed tasks (G-1).
### 1.3 How work is chosen
G-8/G-9 (2026-12-13): research gaps and hypotheses come from the newest, best published work for Pi-class deployment (edge CPU / NPU, small policies, on-device robot control) and its stated limits (process/frontier.md, refreshed through the current date), not from our own component list; see process/goal_sources.md.
Board results lead; simulation is a screen only (G-1). The board takes one job at a time; GPU screens (training,
simulation) run in parallel on the GPU lanes.
### 1.4 Rules the user set for the research
- This is a university course project (G-5): the target is a policy that works well on the board. Two separate
  tracks (G-6), each with its own queue, preregs marked `- Track: project | research`, and its own Recent lines:
  - Project track: transfer known strong methods (e.g. on-policy distillation with teacher recovery, chunk
    inpainting) to the 12M Pi policy; judged by board success on harder suites vs the method in use; no novelty
    gate (a design review and a proper comparator still apply); it may change the method in use.
  - Research track (not required since G-14; no new scout batch unless the user asks): novel ideas through the scout / value-gate loop, checked against recent work with proper
    baselines, constructively critical, no heuristic / easy / incremental proposals (G-2).
  - GPUs go to the project track first while the research track has no adopted candidate; the board takes one job
    at a time from either track.

## 2. Scope
- In scope: on-board policy behaviour and timing (LIBERO, LIBERO-Plus, LIBERO-PRO; moving / perturbed tasks),
  distillation data and objectives, instruction grounding, deadline / delay control, proper baselines (π0.5 teacher,
  TurboVLA, SmolVLA, BC on teacher rollouts), theory behind each PoC.
- Contributions: both explanations and methods; a method derived from a measured finding, tested on the board
  against the strongest baseline at matched on-board cost (latency, energy), counts (pending user confirmation, Q-004).
- Out of scope (never propose): heuristic, incremental or superficial ideas (PROCESS.md proposal rule);
  Pi ↔ server hybrid execution (closed by the PI); quantisation studies for their own sake; anything that needs
  installs on the Pi.

## 2b. Weak for this project
<!-- pending the user (Q-004); from our own records so far: -->
- An off-board canonicalizer / rewriter in front of the policy (E-0018: none reached 0.95; also breaks "fully on the Pi").
- An auxiliary loss added without a mechanism it targets (E-0014: aux target loss inert).

## 3. Baselines
- Deployed BCall heads on the board: board − sim within ±6 points (Q-Pi19 / Q-Pi20 / Q-Pi39); LIBERO-Plus Spatial
  board 84.8 on 210 cells vs π0.5 89.5 (sim, same cells), TurboVLA 57.1. Details: docs/PI_RESULTS.md.

## 3b. Evaluation suite (versioned: Suite v1, 2026-12-13)
Every prereg cites `- Suite: v1` and lists only its deviations. A change bumps the version (## Changes).
- Decisions and their tasks:
  - D1 static robustness on the board: LIBERO-Plus Spatial 210 fresh cells (30 per family, Q-Pi39 panel), LIBERO-Plus LIBERO-10 105 cells (Q-Pi35), Object where named; why: the charter's harder benchmarks.
  - D2 deployment advantage on dynamic tasks: E-0033 tasks F2 d8t (8 cm teleport at env tick 26) and F3 v10 (moving receptacle 10 cm/s, 2 s resting endpoint), F1 belt as the negative control; harness experiments/E-0033/code/rt_eval_e33b.py; why: the on-board speed advantage (G-7).
- Harness: rt_gate/rt_eval_exp.py (slow chain) or rt_eval_exp31.py + board_chain31.sh (fast chain, E-0031; all arms of one comparison on the same chain); --reset-seed for fixed scenes; seeds keyed end to end (E31_SEED).
- Unit: one episode per cell (task x init x seed), paired across arms by cell; task / family-cluster bootstrap, 20k draws, seed 20261201, two-sided 95%, inclusive bounds.
- Our model: 9.5M int8 x4dn3 encoder (HEF on Hailo-8L) + 12M flow head on the Pi CPU, NFE 4, async E8, 50 ms control step; heads: t2_ours_para_t (Spatial, method in use), t2_l10_dagger3bcall (LIBERO-10), BCall heads per suite.
- Baselines: pi0.5 (lerobot, baselines/serve_pi05.py; sim only; measured 120.7 ms per decision on one RTX 3090, async); TurboVLA official checkpoint with official normalization (baselines/serve_turbovla2.py, bf16 in sim; on the Pi 5 CPU ~1.2 s per decision, stop-and-think, 12-action chunk); parity check against its paper's clean Spatial number before a decision uses it.
- Scorers: env success (static); dynamic tasks: throughput = successes per minute on one environment clock (holds included, 60 s episode cap) plus success at 60 s.
- Resource unit and runtime: per-decision latency (median / p95) measured on the Pi; energy not measured (claims say "at measured latency"). Board = Pi 5 + Hailo-8L; sim = actquant image on gs09 / Slurm.
- Proxy rows: any sim-only number for a board decision is marked sim.
## Changes
- v1 (2026-12-13): first version, from settings in use (kit 024e09b).

## 4. Resources
- Compute: gs09 (8× RTX 3090, ssh, actquant container; dedicated) and Slurm partitions RTX3090 + RTXA5000 (shared, at
  most 4 GPUs of ours at once), per process/sites.md (D-011, D-013, D-014); one Raspberry Pi 5 + Hailo-8L, one board job at a time.
- Cycle: 4 h (each run returns a readable result within 4 h wall clock; longer studies are staged; kit e2889b2).
- Per-experiment cap: ≤ 12 GPU-h sim and ≤ 12 board-hours unless the user approves more (approved G-16: about 23 board-hours for D1's final comparison of 210 pairs, blocks ≤ 4 h). No total budget (G-3).
- Security: public repository — never commit Pi host / user / port / key material; Codex sees only packets.

## 5. What counts as a result
Board success rate with paired, task/family-cluster bootstrap intervals (20k draws, seed 20261201) against the
measured baselines; for methods, matched on-board cost (latency per decision, energy). Breakdown: benchmark suite,
perturbation family, task, init state, instruction form; read trajectories, timing and first-chunk actions, not only
success (D-003).

## Changes
- 2026-12-02 · adapted from the PI goal text.
- 2026-12-12 · restructured to the kit sections (1.1-1.4, 2b, 3-5); compute moved from GS11 to gs09 + Slurm RTX3090
  (D-011); total budget removed (G-3); direction-kill and checkpoint rules now follow PROCESS.md.
