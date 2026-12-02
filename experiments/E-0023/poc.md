# E-0023 — Reconstruct historical selector scores

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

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

### E-0018 board-panel - same 120 saved choice strings graded under two keys (key-level check only)

![E-0018 board-panel - same 120 saved choice strings graded under two keys (key-level check only)](results/figures/panel_recon.png)

For each selector, the 30 board-panel decisions graded from the ARCHIVED choice STRING under two keys: the E-0018 scoring key (the "historical grade", which reproduces E-0018's panel counts 24/22/22/14) and the independently reconstructed true source command. Bar heights and the per-selector saved-string-flip counts are derived from the paired per-item rows (panel_per_item.json), not inferred from equal totals. **How to read:** Each pair of bars re-grades the SAME saved string under the two keys; a "saved-string flip" is an item whose correctness changes between them. There are 0 flips because all 390 scoring keys are verified correct, so the two gradings coincide. This does NOT mean zero verified false errors: a corrupt candidate index or a misfiled prediction (a decode/saving defect) would flip an item's true verdict WITHOUT changing the saved string, exactly the case fixture 2 in sanity.py demonstrates. E-0018 archived no raw ranking, chooser response, candidate index, or item verdict, so all 1,560 original choices - including the 120 with saved strings - are independently UNVERIFIED, and decode/saving-defect false errors can be neither found nor excluded. The verified-false-error count is therefore 0 by construction, not by demonstration.

### Scoring-key integrity (390 variants) vs decision-level reconstruction coverage (1560 decisions)

![Scoring-key integrity (390 variants) vs decision-level reconstruction coverage (1560 decisions)](results/figures/coverage.png)

(a) Variant-level: all 390 scoring keys and paraphrases verified against the benchmark task definition located by stable identifier (variant id -> task_classification.json id+1 -> *_language_<n>.bddl); 0 mismatches. (b) Decision-level (390 variants x 4 selectors = 1560 decisions): 120 board-panel decisions have a saved choice string, 0 decisions have an independently decoded original choice, and 1440 held-out decisions have no archived output. **How to read:** The two panels use different units (variants vs decisions) and must not be summed. Every scoring key is correct, but the reconstruction is INCOMPLETE at the decision level: 0 of 1560 original choices are independently verified (so no verified false error can be confirmed), only 120 even have a saved string, and 1440 are unresolved. Verified false errors found = 0 under this incomplete coverage.

## Model usage

- Running and auditing: Claude 10.96M tok · 4 calls · ≈$14.34 | Codex 707.3k tok · 5 calls
- The iteration that designed it (shared with any other experiment it designed): Claude 1.55M tok · 3 calls · ≈$4.09 | Codex 412.3k tok · 4 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
