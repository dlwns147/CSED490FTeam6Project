# project — where we are

_One screen, rewritten every iteration. Deeper: [Chapters](history/chapters.md) · [Ideas](history/ideas.md) · [Records](history/records.md) · full report: `python -m rloop report --open`_

**Now:** iteration 3 · stage S5 (adversarial) · GPU-h 0/500 · API $26.81

## ⚠ Needs you

- **blocking**: API cost cap reached ($26.8139/25.0)

Answer with `python -m rloop resolve "..." [--next Sx]`.

## Research threads

_One thread per gap found in the context: gap → key hypothesis → test → PoC → result, with the most important item at each step (✓ done · ◐ in progress · ○ not started · ✗ all candidates dropped)._

### ▶ in progress — The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.

`Gap ✓ → Hypothesis ✓ → Test ◐ → PoC ◐ → Result ○`

- **Gap** C-0002: The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant. — source: `docs/QUEUE.md#P-XINST` · iter 0
- **Key hypothesis** C-0003 At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13. · ✓ supported: At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13. · other hypotheses: 8 hypothesized, 1 refuted
- **Test** E-0009 does the DAgger history-boundary bug change the P-DOSE conclusions? · audit ✗
- **PoC** C-0023 Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014). · hypothesized: Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014).

## Where we are

_Nothing yet._

## Next

Stage **S5** (adversarial)

## Chapters

- [Chapter 1: Current chapter — no digest yet](history/chapters.md#chapter-1) · iterations 1–3
