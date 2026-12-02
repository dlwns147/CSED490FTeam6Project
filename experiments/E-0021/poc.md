# E-0021 — Which policies lift and place the named object?

**prediction not met** · not run yet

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

- **met** — crossed_named_first_lift_difference_vs_bcall (pi05) = 0.17, predicted > 0.0 · A positive paired difference means that the teacher first lifted the requested object more often than frozen BCall on the same crossed cells.

![crossed_named_first_lift_difference_vs_bcall](figures/prediction-1.svg)

- **met** — crossed_named_placement_difference_vs_bcall (pi05) = 0.1, predicted > 0.0 · A positive paired difference means that the teacher placed the requested object more often than frozen BCall.

![crossed_named_placement_difference_vs_bcall](figures/prediction-2.svg)

- **not met** — crossed_named_first_lift_difference_vs_bcall (turbovla) = -0.05, predicted > 0.0 · A positive paired difference means that TurboVLA first lifted the requested object more often than frozen BCall on the same crossed cells.

![crossed_named_first_lift_difference_vs_bcall](figures/prediction-3.svg)

- **not met** — crossed_named_placement_difference_vs_bcall (turbovla) = -0.05, predicted > 0.0 · A positive paired difference means that TurboVLA placed the requested object more often than frozen BCall.

![crossed_named_placement_difference_vs_bcall](figures/prediction-4.svg)

## 3. Figures from the run

### Named first lift and named placement on crossed Object cells, BCall vs pi0.5 vs BC-TurboVLA

![Named first lift and named placement on crossed Object cells, BCall vs pi0.5 vs BC-TurboVLA](results/figures/fig_grounding.png)

Fraction of crossed LIBERO-Object episodes (two crossed layouts s0B and s1A, 10 tasks x 5 pinned resets = 100 episodes per policy) in which the policy first lifted the instruction-named object (left) and ended with that object in the basket (right). Grey = frozen BCall (the deployed 12M head, rows reused from E-0010/g363), blue = frozen pi0.5 teacher (3.6B), red = BC-adapted TurboVLA (216M). Bars are means; whiskers are 95% whole-task bootstrap CIs (20,000 draws, seed 20261201).
 **How to read:** pi0.5's bars (0.22 first lift, 0.15 placement) sit above BCall's (0.05, 0.05) with a gap; TurboVLA's bars are at 0.00. The paired difference pi0.5-minus-BCall is +0.17 (CI [0.04, 0.33]) for first lift and +0.10 (CI [0.02, 0.19]) for placement, both above zero; TurboVLA-minus-BCall is -0.05 (CI [-0.15, 0.0]) for both, not above zero.


### Where the first lift goes on crossed Object cells

![Where the first lift goes on crossed Object cells](results/figures/fig_firstlift.png)

Stacked fraction of the 100 crossed episodes per policy by the identity of the first object lifted (>=2 cm with a 3-step grasp): named = the instruction target, slot = the trained-slot occupant, other = a third object, none = no certified lift.
 **How to read:** All three policies send most first lifts to the trained-slot occupant (orange: BCall 0.66, pi0.5 0.55, TurboVLA 0.90). pi0.5 redirects 0.22 of first lifts to the named object (green) vs BCall's 0.05; TurboVLA never lifts the named object (0.00) on crossed cells.


### Standard Object competence retained alongside the crossed-cell name-following gap

![Standard Object competence retained alongside the crossed-cell name-following gap](results/figures/fig_competence.png)

Per policy: standard task success on the s0A original-layout original-instruction control (50 episodes) next to named-first-lift on each of the two crossed layouts s0B and s1A (50 episodes each). Whiskers are 95% whole-task bootstrap CIs.
 **How to read:** On the standard control all three policies succeed at a high rate (BCall 1.00, pi0.5 0.98, TurboVLA 0.96), so the crossed-cell differences are not explained by broken competence. On the crossed layouts pi0.5's named-first-lift (0.22 on both s0B and s1A) exceeds BCall (0.10 on s0B, 0.00 on s1A), while TurboVLA is 0.00 on both.


## Ruled out on the way

- C-0004 (refuted): Within-scene name pairs (same start, both names) add a material (>= 10 point) increment in directed plan switches over one-name-per-scene decorrelated data at the plain dose.

## Model usage

- Running and auditing: Claude – | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3.52M tok · 7 calls · ≈$10.75 | Codex 947.1k tok · 9 calls

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
