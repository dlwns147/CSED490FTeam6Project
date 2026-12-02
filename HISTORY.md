# project — research status

iteration 3 · GPU 0/500 h · API $26.81 · updated 2026-12-02 18:38

| Model usage | Claude | Codex |
|---|---|---|
| last 5 h | – | – |
| last 7 days | 8.28M tok · 12 calls · ≈$26.81 | 2.04M tok · 21 calls |
| total | 8.28M tok · 12 calls · ≈$26.81 | 2.04M tok · 21 calls |

## In progress

### ▶ The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.

`Gap ✓ ─ Key hypothesis ✓ ─ Test ◐ ─ PoC ◐ ─ Result ○`

| | |
|---|---|
| **Gap** | The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.<br><sub>C-0002 · source `docs/QUEUE.md#P-XINST` · iter 0</sub> |
| **Key hypothesis** | **C-0003 At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.** — ✓ supported<br>At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.<br><sub>other hypotheses: not tested yet 8, ✗ refuted 1</sub> |
| **Test** | **E-0009** does the DAgger history-boundary bug change the P-DOSE conclusions? — audit ✗ · [PoC page](experiments/E-0009/poc.md) |
| **PoC** | **C-0023 Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014).** — not tested yet<br>Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014). |

## Experiment queue

First in, first out. Ideas keep developing while these run.

Empty — the idea engine has not queued an experiment yet.

## Next steps

- **main** → S2 find problems · C-0019 (Factorize each pre-close reach: supervise its planar heading (target choice) from the decorrelated (rho=0) expert across the whole pre-close phase and its motor profile (planar speed/magnitude, z, yaw, gripper) from frozen BCall on the SAME state; predicted to recover nominal placement without losing the reset-plan name switch and to raise closed-loop named first lifts above a speed-matched control.), C-0020 (On common held-out pre-close states, does the decorrelated donor supply prompt-directed heading changes, and does applying its net-heading rotation to BCall increments improve unconditional named first lifts in paired simulation?), C-0021 (A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement.), C-0023 (Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014).)

## How we got here

- [Chapter 1: Current chapter (no digest yet)](history/chapters.md#chapter-1) · iterations 1–3

## Where to look

| To see | Open |
|---|---|
| the whole flow: thread cards, idea graphs, both models' documents side by side | `python -m rloop report --open` → `process/report.html` (local file, not on GitHub) |
| how ideas connect, hypothesis board | [history/ideas.md](history/ideas.md) |
| iteration by iteration, with briefs | [history/chapters.md](history/chapters.md) |
| experiments, every claim, graveyard, escalations | [history/records.md](history/records.md) |
| the same in the terminal | `python -m rloop status` · `flow` · `history` · `show N` |
