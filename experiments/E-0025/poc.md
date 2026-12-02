# E-0025 — Repeat Robot-init and Language on the Pi

**prediction not checked** · not run yet

- Tests **C-0042** (hypothesis, now hypothesized): With one episode per cell, Robot-init at 20/30 versus 22-25/30 for neighbouring families is within binomial noise, so 'weakest family' may be a ranking artifact of a noisy single-run 30-cell estimate rather than a stable deficit.

## 1. What the idea changes

```mermaid
flowchart LR
  R[Existing panel records] --> V[Verify scene and start]
  V --> P["Simulation start pose (changed)"]
  P --> C[Opening controller targets]
  C --> M[Realized gripper motion]
  M --> L[Lift identity and placement]
  V --> B["Pi evaluation seed (changed)"]
  B --> F[Robot-init and Language]
  F --> S[Outcome reversals and rank]
```

## 2. Prediction vs result

- **no data** — minimum_language_minus_robot_init_placements (fresh_board_repeats) = –, predicted < 0 · A negative gap is a strict reversal of the original ordering.
- **no data** — maximum_language_minus_robot_init_placements (fresh_board_repeats) = –, predicted < 0 · A positive gap alongside a negative gap shows both strict orderings among fresh repeats.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1.02M tok · 3 calls · ≈$3.77 | Codex 234.8k tok · 3 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
