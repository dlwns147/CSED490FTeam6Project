# project — research status

iteration 4 · GPU 0/500 h · API $41.56 · updated 2026-12-02 19:34

| Model usage | Claude | Codex |
|---|---|---|
| last 5 h | 3.82M tok · 5 calls · ≈$14.74 | 813.3k tok · 6 calls |
| last 7 days | 12.10M tok · 17 calls · ≈$41.56 | 2.85M tok · 27 calls |
| total | 12.10M tok · 17 calls · ≈$41.56 | 2.85M tok · 27 calls |

> ⚠ **Your decision is needed**
>
> - **non-blocking** — iter 4: synthesis rejected twice by codex; applied anyway
>
> Answer with: `python -m rloop resolve "..." [--next Sx] [--thread T01]`

## In progress

### ▶ Robot-init is the weakest observed board family

`Gap ✓ ─ Key hypothesis ○ ─ Test ○ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | On 210 fresh LIBERO-Plus Spatial cells (30 per perturbation family, one run per cell), the perturbed-initial-robot-pose (Robot-init) family is the weakest observed for the deployed 12M BCall head (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it on the board; with single runs and different per-system deployment timing, whether this reflects sensitivity to initial-pose shift versus shared task difficulty, capacity, distillation or quantization is unresolved.<br><sub>C-0027 · From C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive. · source `context/latest_results.md`, `context/selection_line_queue.md` · iter 4</sub> |
| **Key hypothesis** | none yet |
| **Running** | **T01** Robot-init is the weakest observed board family — S3 hypotheses |
| **Model usage** | Claude 3.82M tok · 5 calls · ≈$14.74 | Codex 796.3k tok · 5 calls |
| **Latest change** | Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably.<br><sub>iter 4 · S2 find problems</sub> |

### ▶ Is the paraphrase command identifiable from text alone

`Gap ✓ ─ Key hypothesis ○ ─ Test ○ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | The LIBERO-Plus Spatial language gap has two separable causes currently conflated: whether an independent human reader can recover the benchmark's intended command from a held-out paraphrase using only the information available to the text model (identifiability), and whether similarity/choice-based off-board canonicalizers can select it; on the tested selectors none reached the 0.95 board-eligibility bar (bge-base 0.79, a 7B chooser 0.72, all-MiniLM 0.63) because the paraphrases vary the referring expression while the ten candidate commands differ only in spatial relation.<br><sub>C-0029 · From C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive. · source `context/latest_results.md` · iter 4</sub> |
| **Key hypothesis** | none yet |
| **Running** | **T02** Is the paraphrase command identifiable from text alone — S3 hypotheses |
| **Model usage** | Claude 3.82M tok · 5 calls · ≈$14.74 | Codex 796.3k tok · 5 calls |
| **Latest change** | Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably.<br><sub>iter 4 · S2 find problems</sub> |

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

- **main** → S1 diagnose · C-0025 (Does the name still steer after motion starts), C-0026 (Teacher and 216M baseline on crossed cells unmeasured)<br><sub>claude: The experiment queue is empty, so design and queue the cheapest discriminating diagnostics while the thread keeps thinking: C-0025 (on a crossed trial, replay the first decision the robot reaches after it has started moving, reproduce its real command, then change only the object name to test whether the name still steers the next command; ~1 GPU-h) is the pivotal check that informs all four grounding-fix ideas before any training; alongside C-0026 (a no-training ~2-4 GPU-h baseline of the pi0.5 teacher and the 216M TurboVLA model on the exact 'crossed' trials, where the named object sits in the other object's usual place, to see if the name-following failure is shared across bigger models) and C-0027 (a zero-cost look at why the perturbed-robot-start family is the weakest observed board family). The language line (C-0029: can a person even identify the intended command from a paraphrase using only text?) splits into its own parallel thread, since it needs different experiments and its data collection has already begun. / codex: Replaying the first moving decision under both names tests whether the instruction still steers the reach. Measuring named first lifts and placements for π0.5 and TurboVLA on the same crossed trials shows whether those systems share the failure.</sub>
- **T01 Robot-init is the weakest observed board family** → S3 hypotheses · C-0027 (Robot-init is the weakest observed board family)
- **T02 Is the paraphrase command identifiable from text alone** → S3 hypotheses · C-0029 (Is the paraphrase command identifiable from text alone)

## How we got here

- [Chapter 1: Current chapter (no digest yet)](history/chapters.md#chapter-1) · iterations 1–4

## Where to look

| To see | Open |
|---|---|
| the whole flow: thread cards, idea graphs, both models' documents side by side | `python -m rloop report --open` → `process/report.html` (local file, not on GitHub) |
| the research so far, in plain language | [RESEARCH.md](RESEARCH.md) |
| how ideas connect, hypothesis board | [history/ideas.md](history/ideas.md) |
| iteration by iteration, with briefs | [history/chapters.md](history/chapters.md) |
| experiments, every claim, graveyard, escalations | [history/records.md](history/records.md) |
| the same in the terminal | `python -m rloop status` · `flow` · `history` · `show N` |
