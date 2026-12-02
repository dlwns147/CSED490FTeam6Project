# E-0024 — Paired nominal and perturbed starts

**prediction not checked** · not run yet

- Tests **C-0027** (problem, now observed): On 210 fresh LIBERO-Plus Spatial cells (30 per perturbation family, one run per cell), the perturbed-initial-robot-pose (Robot-init) family is the weakest observed for the deployed 12M BCall head (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it on the board; with single runs and different per-system deployment timing, whether this reflects sensitivity to initial-pose shift versus shared task difficulty, capacity, distillation or quantization is unresolved.
- Tests **C-0037** (hypothesis, now hypothesized): On the LIBERO-Plus Spatial Robot-init cells the deployed BCall policy issues a faulty first open-loop action chunk from a perturbed start - under-correcting so the signed first-approach error tracks the start-offset direction, and/or emitting a clipped/saturated command - rather than failing because the scene is hard or time runs out.
- Tests **C-0038** (hypothesis, now hypothesized): On some Robot-init cells the perturbed joint configuration reduces clearance or brings a joint near its limit, so a target-directed command produces too little realized gripper motion, independent of command correctness.
- Tests **C-0040** (hypothesis, now hypothesized): The 30 Robot-init cells over-sample intrinsically hard base tasks, so the low family score reflects task difficulty with the initial-pose perturbation incidental and no distinct init boundary.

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

- **no data** — nominal_minus_perturbed_placement (benchmark_pairs) = –, predicted < 0 · A positive paired difference means the nominal start restores more placements than the perturbed start.
- **no data** — replicated_command_signature_tasks (qualified_benchmark_pairs) = –, predicted < 1 · A deficient command tracked by the gripper on repeatable nominal-start rescues across multiple base tasks supports an opening-command contribution.
- **no data** — replicated_posture_signature_tasks (qualified_benchmark_pairs) = –, predicted < 1 · A contact-linked or joint-limit-linked tracking shortfall on repeatable nominal-start rescues across multiple base tasks supports a posture contribution.
- **no data** — nominal_minus_perturbed_placement (benchmark_pairs) = –, predicted < 0.1 · A small paired penalty is consistent with shared task difficulty when the same scenes repeatedly fail at the same stage and task composition accounts for the original family gap.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1.02M tok · 3 calls · ≈$3.77 | Codex 234.8k tok · 3 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
