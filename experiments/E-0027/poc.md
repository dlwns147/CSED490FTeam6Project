# E-0027 — Teacher behavioral overlap and nominal-start paired rollouts on Robot-init cells

**prediction not checked** · not run yet

- Tests **C-0040** (hypothesis, now hypothesized): The 30 Robot-init cells over-sample intrinsically hard base tasks, so the low family score reflects task difficulty with the initial-pose perturbation incidental and no distinct init boundary.
- Tests **C-0043** (hypothesis, now hypothesized): The pi0.5 teacher that produced BCall's distillation targets itself fails under initial-pose perturbation on these cells, so the student's Robot-init failures reflect behaviour shared with the supervision source rather than a student-specific gap.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** — teacher_failure_rate_on_board_failures (teacher_perturbed) = –, predicted < 0.5 · If C-0043 holds, the teacher fails more than half of the 10 BCall board failures under perturbed starts
- **no data** — teacher_vs_student_pose_penalty_correlation (paired_scenes) = –, predicted < 0.4 · If C-0043 holds, scenes where the teacher loses more from pose perturbation correlate with scenes where BCall loses more (Pearson r > 0.4 across 30 cells)
- **no data** — teacher_nominal_failure_rate (teacher_nominal) = –, predicted < 0.3 · If C-0040 (shared difficulty) holds, the teacher fails many cells from the nominal start too; a rate above 0.3 on nominal starts suggests difficulty dominates pose
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 1.57M tok · 5 calls · ≈$4.33 | Codex 357.8k tok · 5 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
