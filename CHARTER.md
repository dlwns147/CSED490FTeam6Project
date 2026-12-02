# Research Charter — real-time robot policy on a Raspberry Pi 5 + Hailo-8L

> Adapted 2026-12-02 from the PI's ai-research-loop-template. The PI's goal text (2026-12-01, re-set 16:50 UTC) is the source; this file restates it in the template's sections. Changes: one line each in `process/CHANGELOG.md`.

## 1. Goal
Suggest and test novel, principled research ideas for deploying a distilled robot policy (9.5M int8 NPU encoder + 12M flow head, distilled from π0.5) on a Raspberry Pi 5 + Hailo-8L, **with board-measured results as the primary evidence**, on progressively harder benchmarks, against proper baselines.

## 2. Mode
discover (find and test new research directions), with solve sub-charters for concrete board failures (e.g. instruction grounding / position-swap failures).

## 3. Scope / Non-goals
- In scope: on-board policy behaviour and timing (LIBERO, LIBERO-Plus, LIBERO-PRO; moving / perturbed tasks), distillation data and objectives, instruction grounding, deadline / delay control, proper baselines (π0.5 teacher, TurboVLA, SmolVLA, BC on teacher rollouts), theory behind each PoC.
- Out of scope: heuristic / easy / incremental tweaks; Pi ↔ server hybrid execution (closed by the PI); quantisation studies for their own sake; anything that needs installs on the Pi without asking.

## 4. Baseline (S0 calibration target)
- Calibrated already (see `STATE.yaml` flags): the deployed BCall heads on the board reproduce their float simulation (Q-Pi19 / Q-Pi20 / Q-Pi39: board − sim within ±6 points), headline 84.8 vs. π0.5 89.5 on the same 210 LIBERO-Plus Spatial cells.

## 5. Resources & Constraints
- Compute: GS11, 4 GPUs (local executor, no SLURM); one Raspberry Pi 5 + Hailo-8L (one board job at a time).
- Budget: no fixed GPU-hour cap set by the PI; per-experiment default ≤ 12 GPU-h sim, ≤ 12 board-hours unless the PI approves more.
- Security: public repository — never commit Pi host / user / port / key material; Codex never runs unsandboxed and only sees secret-scanned evidence packs.

## 6. What I already know (tacit knowledge)
See `knowledge/claims.jsonl`, `knowledge/graveyard.jsonl`, `docs/PI_RESULTS.md`, `docs/QUEUE.md`.

## 7. Success criteria
A board-confirmed improvement on a harder benchmark whose mechanism is supported by an audited experiment, or a board-measured head-to-head result against a proper baseline.

## 8. Direction-level kill criteria
A direction is abandoned when its mechanism claim is refuted by an audited experiment and no `revive_if` condition is in reach; the PI confirms direction kills.

## 9. Human checkpoints
Blocking: direction kill / pivot, process-gate or budget changes, confirming a key positive result, installs on the Pi. Non-blocking: everything else (notify in the reply text only; no mobile push).
