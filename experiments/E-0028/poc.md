# E-0028 — Open-loop first-chunk command comparison on matched Robot-init states

**prediction not checked** · not run yet

- Tests **C-0037** (hypothesis, now hypothesized): On the LIBERO-Plus Spatial Robot-init cells the deployed BCall policy issues a faulty first open-loop action chunk from a perturbed start - under-correcting so the signed first-approach error tracks the start-offset direction, and/or emitting a clipped/saturated command - rather than failing because the scene is hard or time runs out.
- Tests **C-0043** (hypothesis, now hypothesized): The pi0.5 teacher that produced BCall's distillation targets itself fails under initial-pose perturbation on these cells, so the student's Robot-init failures reflect behaviour shared with the supervision source rather than a student-specific gap.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** — teacher_signed_heading_error_perturbed (teacher_perturbed_starts) = –, predicted < 0.1 · If C-0043 holds, the teacher under-corrects on perturbed starts (mean signed heading error > 0.1 rad), matching the C-0037 signature expected in the student
- **no data** — teacher_student_heading_sign_agreement_rate (paired_reset_states) = –, predicted < 0.6 · If C-0043 holds, teacher and student heading errors point the same direction on more than 60% of perturbed-start cells (3 seeds, majority vote per cell)
- **no data** — bcall_signed_heading_error_perturbed (bcall_perturbed_starts) = –, predicted < 0.1 · C-0037 (opening-command error) predicts BCall's first chunk under-corrects from perturbed starts; this is the direct measurement using open-loop forward passes
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1.35M tok · 4 calls · ≈$3.95 | Codex 357.8k tok · 5 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
