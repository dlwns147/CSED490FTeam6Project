# E-0022 — Does student steering weaken away from expert examples?

**prediction not checked** · audit ✗ failed · 0 GPU-h (self_reported)

- Tests **C-0014** (hypothesis, now hypothesized): Prompt-directed steering weakens when student execution enters approach states poorly covered by expert trajectories.

## 1. What the idea changes

```mermaid
flowchart LR
  S["Restored moving state"] --> P["Object name (changed)"]
  P --> H["Frozen student"]
  H --> Q["Skip shared queued prefix"]
  Q --> A["First executable action"]
  Q --> C["Net executable chunk"]
  A --> R["Compare both target bearings"]
  C --> R
  S --> E["Expert horizon check"]
  E --> R
  T["Same crossed resets"] --> M["Policy (changed)"]
  M --> L["First lift and placement"]
```

## 2. Prediction vs result

- **no data** — matched_expert_minus_learner_switch_fraction (decorrelated_student) = –, predicted < 0 · Stronger student switching on matched held-out expert approaches would be consistent with a training-coverage deficit.
- **no data** — near_minus_far_switch_fraction (decorrelated_student) = –, predicted < 0 · A positive matched difference would indicate weaker student steering farther from expert training examples.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 19.87M tok · 9 calls · ≈$18.51 | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3.52M tok · 7 calls · ≈$10.75 | Codex 947.1k tok · 9 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
