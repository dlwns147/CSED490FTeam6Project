# Research Charter — real-time robot policy on a Raspberry Pi 5 + Hailo-8L

> Adapted 2026-12-02 from the PI goal text of 2026-12-01; restructured 2026-12-12 into the kit's sections (kit
> 2322465). The user's words are in process/goal_sources.md (G-ids). Changes: one line each at the bottom and in
> `process/CHANGELOG.md`.

## 1. Goal
### 1.1 Main goal
Suggest and test novel, principled research ideas for deploying a distilled robot policy (9.5M int8 NPU encoder +
12M flow head, distilled from π0.5) on a Raspberry Pi 5 + Hailo-8L, **with board-measured results as the primary
evidence** (G-5: a course project; the aim is a policy that runs well on the board), on progressively harder benchmarks, against proper baselines (G-0, G-1). Success: a board-confirmed
improvement on a harder benchmark whose mechanism is supported by an audited experiment, or a board-measured
head-to-head result against a proper baseline (π0.5, TurboVLA) at deployment timing.
### 1.2 Areas
- Priority (G-7): hard tasks where the on-board policy's advantage matters — fast on-device decisions under real,
  variable timing (moving / perturbed / changing targets) — compared with π0.5 and TurboVLA at their deployment timing.
- Instruction grounding on the board: object names, crossed / swapped positions (G-1; thesis T-1).
- Language robustness without an off-board language model: paraphrases (G-1; T-2).
- Board-vs-sim deployment gap, repeatability and timing (G-1; T-3).
- Harder benchmarks: LIBERO-Plus, LIBERO-PRO, moving / perturbed tasks (G-1).
### 1.3 How work is chosen
Board results lead; simulation is a screen only (G-1). The board takes one job at a time; GPU screens (training,
simulation) run in parallel on the GPU lanes.
### 1.4 Rules the user set for the research
- This is a university course project (G-5): the target is a policy that works well on the board. Two separate
  tracks (G-6), each with its own queue, preregs marked `- Track: project | research`, and its own Recent lines:
  - Project track: transfer known strong methods (e.g. on-policy distillation with teacher recovery, chunk
    inpainting) to the 12M Pi policy; judged by board success on harder suites vs the method in use; no novelty
    gate (a design review and a proper comparator still apply); it may change the method in use.
  - Research track: novel ideas through the scout / value-gate loop, checked against recent work with proper
    baselines, constructively critical, no heuristic / easy / incremental proposals (G-2).
  - GPUs go to the project track first while the research track has no adopted candidate; the board takes one job
    at a time from either track.

## 2. Scope
- In scope: on-board policy behaviour and timing (LIBERO, LIBERO-Plus, LIBERO-PRO; moving / perturbed tasks),
  distillation data and objectives, instruction grounding, deadline / delay control, proper baselines (π0.5 teacher,
  TurboVLA, SmolVLA, BC on teacher rollouts), theory behind each PoC.
- Contributions: both explanations and methods; a method derived from a measured finding, tested on the board
  against the strongest baseline at matched on-board cost (latency, energy), counts (pending user confirmation, Q-004).
- Out of scope (never propose): easy, heuristic, incremental or superficial ideas (PROCESS.md proposal rule);
  Pi ↔ server hybrid execution (closed by the PI); quantisation studies for their own sake; anything that needs
  installs on the Pi.

## 2b. Weak for this project
<!-- pending the user (Q-004); from our own records so far: -->
- An off-board canonicalizer / rewriter in front of the policy (E-0018: none reached 0.95; also breaks "fully on the Pi").
- An auxiliary loss added without a mechanism it targets (E-0014: aux target loss inert).

## 3. Baselines
- Deployed BCall heads on the board: board − sim within ±6 points (Q-Pi19 / Q-Pi20 / Q-Pi39); LIBERO-Plus Spatial
  board 84.8 on 210 cells vs π0.5 89.5 (sim, same cells), TurboVLA 57.1. Details: docs/PI_RESULTS.md.

## 4. Resources
- Compute: gs09 (8× RTX 3090, ssh, actquant container; dedicated) and Slurm partitions RTX3090 + RTXA5000 (shared, at
  most 4 GPUs of ours at once), per process/sites.md (D-011, D-013, D-014); one Raspberry Pi 5 + Hailo-8L, one board job at a time.
- Per-experiment cap: ≤ 12 GPU-h sim and ≤ 12 board-hours unless the user approves more. No total budget (G-3).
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
