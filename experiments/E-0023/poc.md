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

### E-0018 board-panel SAVED-STRING re-scoring (not independent choice verification)

![E-0018 board-panel SAVED-STRING re-scoring (not independent choice verification)](results/figures/panel_recon.png)

Per selector, the 30 board-panel decisions re-scored from the archived choice STRING, under the historical rule (choice == stored key) and the corrected rule (choice == independently reconstructed source command). The number of items whose verdict actually flips is counted from the paired per-item records (panel_per_item.json), not inferred from equal totals. **How to read:** 0 of 120 panel items flip verdict, so verified false errors and false credits are both zero on the panel. This is re-scoring of saved strings only: E-0018 archived no raw ranking, chooser response, or item verdict, so whether each saved string faithfully reproduces the original decoded choice is UNVERIFIED (original-choice provenance unresolved for all 120).

### Scoring-key integrity (390 variants) vs decision-level reconstruction coverage (1560 decisions)

![Scoring-key integrity (390 variants) vs decision-level reconstruction coverage (1560 decisions)](results/figures/coverage.png)

(a) Variant-level: all 390 scoring keys and paraphrases verified against the benchmark task definition located by stable identifier (variant id -> task_classification.json id+1 -> *_language_<n>.bddl); 0 mismatches. (b) Decision-level (390 variants x 4 selectors = 1560 decisions): 120 board-panel decisions have a saved choice string, 0 decisions have an independently decoded choice, and 1440 held-out decisions have no archived output at all. **How to read:** The two panels use different units (variants vs decisions) and must not be summed. Every key is correct, but the reconstruction is INCOMPLETE at the decision level: only 120 of 1560 decisions even have a saved string, none are independently decoded, and 1440 are unresolved. verified false errors found = 0 under this incomplete coverage.

## Model usage

- Running and auditing: Claude 6.75M tok · 2 calls · ≈$8.38 | Codex 217.5k tok · 2 calls
- The iteration that designed it (shared with any other experiment it designed): Claude 1.55M tok · 3 calls · ≈$4.09 | Codex 412.3k tok · 4 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
