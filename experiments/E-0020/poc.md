# E-0020 — Does the object name steer the first moving command?

**prediction not checked** · not run yet

- Tests **C-0025** (question, now open): On a crossed-cell state the policy actually reaches after it has begun moving (the first eligible replan after the 8-action reset chunk), does changing only the named object redirect the next executable command toward the newly named object, holding both camera views, observation history, queued actions and sampled policy noise fixed and first reproducing the recorded factual command?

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

- **no data** — first_action_switch_fraction (decorrelated_layout0) = –, predicted < 0.5 · A rate above one half would mean that both names direct the first moving action correctly on a majority of eligible layout-zero states.
- **no data** — first_action_switch_fraction (decorrelated_layout1) = –, predicted < 0.5 · A rate above one half would mean that both names direct the first moving action correctly on a majority of eligible layout-one states.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3.33M tok · 6 calls · ≈$10.17 | Codex 883.2k tok · 8 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
