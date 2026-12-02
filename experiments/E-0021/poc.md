# E-0021 — Which policies lift and place the named object?

**prediction not checked** · not run yet

- Tests **C-0026** (question, now open): The named-first-lift and named-placement behavior of the pi0.5 teacher and of the 216M BC-adapted TurboVLA on our exact crossed Object cells is unmeasured; a matched behavioral baseline (named first lift and named placement on the crossed scenes, with standard placement as a separate control) is needed before the crossed-cell name-following failure can be attributed to the teacher, to model capacity, or to the recipe.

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

- **no data** — crossed_named_first_lift_difference_vs_bcall (pi05) = –, predicted < 0 · A positive paired difference means that the teacher first lifted the requested object more often than frozen BCall on the same crossed cells.
- **no data** — crossed_named_placement_difference_vs_bcall (pi05) = –, predicted < 0 · A positive paired difference means that the teacher placed the requested object more often than frozen BCall.
- **no data** — crossed_named_first_lift_difference_vs_bcall (turbovla) = –, predicted < 0 · A positive paired difference means that TurboVLA first lifted the requested object more often than frozen BCall on the same crossed cells.
- **no data** — crossed_named_placement_difference_vs_bcall (turbovla) = –, predicted < 0 · A positive paired difference means that TurboVLA placed the requested object more often than frozen BCall.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0004 (refuted): Within-scene name pairs (same start, both names) add a material (>= 10 point) increment in directed plan switches over one-name-per-scene decorrelated data at the plain dose.

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3.33M tok · 6 calls · ≈$10.17 | Codex 883.2k tok · 8 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
