# E-0023 — Reconstruct historical selector scores

**prediction not met** · not run yet

- Tests **C-0036** (hypothesis, now hypothesized): Some apparent LIBERO-Plus Spatial selector errors arise from a mismatch between the source command, scored candidate identifier, or saved prediction.

## 1. What the idea changes

```mermaid
flowchart LR
  S[Benchmark source] --> K["Source command (changed)"]
  R[Archived output and candidate order] --> D["Independent choice decoding (changed)"]
  K --> V[Reconstructed verdict]
  D --> V
  H[Historical verdict] --> C[Compare by variant and selector]
  V --> C
  C --> F[False errors, false credits, unresolved]
```

## 2. Prediction vs result

- **not met** — verified_false_error_count (reconstruction) = 0, predicted > 0.0 · A positive count means an original choice matched the source command but a documented record mismatch caused the evaluation to mark it wrong.

![verified_false_error_count](figures/prediction-1.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1.55M tok · 3 calls · ≈$4.09 | Codex 412.3k tok · 4 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
