# project — research status

iteration 20 · GPU 0/500 h · API $130.72 · updated 2026-12-02 21:28

| Model usage | Claude | Codex |
|---|---|---|
| last 5 h | 53.53M tok · 58 calls · ≈$105.21 | 5.55M tok · 56 calls |
| last 7 days | 61.81M tok · 70 calls · ≈$132.02 | 7.58M tok · 77 calls |
| total | 61.81M tok · 70 calls · ≈$132.02 | 7.58M tok · 77 calls |

> ⚠ **Your decision is needed**
>
> - **non-blocking** — [thread T02: Is the paraphrase command identifiable from text alone] iter 8: synthesis rejected twice by codex; applied anyway
> - **non-blocking** — [thread T04: Teacher-inherited behaviour under init shift] iter 14: synthesis rejected twice by codex; applied anyway
> - **non-blocking** — [thread T02: Is the paraphrase command identifiable from text alone] codex requests attention: Please flag E-0026 (the locked image-assisted model-reader panel) for queue review before execution because its required text-ambiguity labels point to an unrelated starting-pose experiment.
> - **non-blocking** — [thread T04: Teacher-inherited behaviour under init shift] codex requests attention: The two locked diagnostics are already queued. Please review their readiness for execution because the current rules can report selective teacher failure or shared opening-command error without the comparisons those conclusions require.
> - **blocking** — [thread queue: experiment queue (E-0023)] E-0023: audit still failing after 2 fix rounds
>
> Answer with: `python -m rloop resolve "..." [--next Sx] [--thread T01]`

## In progress

### ▶ Robot-init is the weakest observed board family

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | On 210 fresh LIBERO-Plus Spatial cells (30 per perturbation family, one run per cell), the perturbed-initial-robot-pose (Robot-init) family is the weakest observed for the deployed 12M BCall head (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it on the board; with single runs and different per-system deployment timing, whether this reflects sensitivity to initial-pose shift versus shared task difficulty, capacity, distillation or quantization is unresolved.<br><sub>C-0027 · From C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive. · source `context/latest_results.md`, `context/selection_line_queue.md` · iter 4</sub> |
| **Key hypothesis** | **C-0037 Opening-command error from unfamiliar start** — not tested yet<br>On the LIBERO-Plus Spatial Robot-init cells the deployed BCall policy issues a faulty first open-loop action chunk from a perturbed start - under-correcting so the signed first-approach error tracks the start-offset direction, and/or emitting a clipped/saturated command - rather than failing because the scene is hard or time runs out.<br><sub>other hypotheses: not tested yet 7 · why this one: Among the eight explanations, an opening-command error from an unfamiliar start is the leading mechanistic pose account and is exactly what the recommended within-scene paired test plus command-vs-realized readout would confirm or refute; no solution is appropriate until a mechanism is supported.</sub> |
| **Test** | **E-0028** Open-loop first-chunk command comparison on matched Robot-init states — not run yet · [PoC page](experiments/E-0028/poc.md) |
| **Running** | **T01** Robot-init is the weakest observed board family — S3 hypotheses · E-0025<br>**T04** Teacher-inherited behaviour under init shift — S1 diagnose · E-0028 |
| **Model usage** | Claude 10.82M tok · 21 calls · ≈$39.24 | Codex 1.92M tok · 21 calls |
| **Latest change** | Thread T04 moves from an open question ("does the teacher also fail under init shift?") to two preregistered diagnostic experiments and a free prerequisite records check, with explicit guard rails on what behavioral co-failure can and cannot establish.<br><sub>iter 14 · S1 diagnose</sub> |

### ▶ Is the paraphrase command identifiable from text alone

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | The LIBERO-Plus Spatial language gap has two separable causes currently conflated: whether an independent human reader can recover the benchmark's intended command from a held-out paraphrase using only the information available to the text model (identifiability), and whether similarity/choice-based off-board canonicalizers can select it; on the tested selectors none reached the 0.95 board-eligibility bar (bge-base 0.79, a 7B chooser 0.72, all-MiniLM 0.63) because the paraphrases vary the referring expression while the ten candidate commands differ only in spatial relation.<br><sub>C-0029 · From C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive. · source `context/latest_results.md` · iter 4</sub> |
| **Key hypothesis** | **C-0031 Scene facts resolve ambiguous references** — not tested yet<br>Some LIBERO-Plus Spatial paraphrases permit multiple canonical commands from text alone because choosing the intended command requires locating the described object in the matching scene.<br><sub>other hypotheses: not tested yet 5 · why this one: Independent readers can establish where scene information resolves a command before the project selects a remedy.</sub> |
| **Running** | **T02** Is the paraphrase command identifiable from text alone — S1 diagnose · E-0026<br>**T03** Record mismatches inflate command-selection errors — S2 find problems · E-0023 |
| **Model usage** | Claude 23.08M tok · 26 calls · ≈$50.01 | Codex 3.02M tok · 26 calls |
| **Latest change** | We now know the answer key E-0018 scored against was correct, but we **cannot** say whether bad records inflated its selector errors, because E-0018 never saved the evidence needed to check. For all 390 LIBERO-Plus Spatial paraphrases, the command each selector's pick was compared against exactly matches the benchmark's own canonical command, checked by tracing each item's stable id to its exact task definition (0 mismatches). Re-grading the 30 saved board-panel picks per selector reproduces E-0018's scores exactly. But confirming a "false error" (a correct pick scored wrong) needs a second, independent record of what each selector actually chose, and E-0018 saved none — so the hypothesis C-0036 ("bad records inflated the errors") stays open: neither shown nor ruled out.<br><sub>iter 15 · S7 run experiment</sub> |

### ▶ The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.

`Gap ✓ ─ Key hypothesis ✓ ─ Test ◐ ─ PoC ◐ ─ Result ○`

| | |
|---|---|
| **Gap** | The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.<br><sub>C-0002 · source `docs/QUEUE.md#P-XINST` · iter 0</sub> |
| **Key hypothesis** | **C-0003 At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.** — ✓ supported<br>At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.<br><sub>other hypotheses: not tested yet 8, ✗ refuted 1 · why this one: The audited reset-frame effect gives the proposed slot-position penalty a matched behavioral baseline.</sub> |
| **Test** | **E-0009** does the DAgger history-boundary bug change the P-DOSE conclusions? — audit ✗ · [PoC page](experiments/E-0009/poc.md) |
| **PoC** | **C-0021 A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement.** — not tested yet<br>A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement. |
| **Model usage** | Claude 3.52M tok · 7 calls · ≈$10.75 | Codex 947.1k tok · 9 calls |
| **Latest change** | We now have a test for when the object name stops steering the robot and a separate comparison for which policies share the failure.<br><sub>iter 5 · S1 diagnose</sub> |

## Experiment queue

First in, first out. Ideas keep developing while these run.

| # | Experiment | State | Thread | Tests |
|---|---|---|---|---|
| E-0020 | Does the object name steer the first moving command? | ▶ running | main | C-0025, C-0011, C-0012 |
| E-0021 | Which policies lift and place the named object? | ▶ running | main | C-0026, C-0002 |
| E-0022 | Does student steering weaken away from expert examples? | ▶ running | main | C-0014, C-0023 |
| E-0023 | Reconstruct historical selector scores | done — awaiting analysis (audit ✗) | T03 | C-0036 |
| E-0024 | Paired nominal and perturbed starts | ready | T01 | C-0027, C-0037, C-0038, C-0040 |
| E-0025 | Repeat Robot-init and Language on the Pi | ready | T01 | C-0042, C-0027 |
| E-0026 | Image-assisted reader panel on ambiguous subset (E-0026) | ready | T02 | – |
| E-0027 | Teacher behavioral overlap and nominal-start paired rollouts on Robot-init cells | ready | T04 | C-0043, C-0040 |
| E-0028 | Open-loop first-chunk command comparison on matched Robot-init states | ready | T04 | C-0043, C-0037 |

## Next steps

- **main** → S3 hypotheses · C-0013 (Recent motion substitutes for the instructed name during pre-close replanning.), C-0015 (Approach geometry strengthens steering toward the trained slot as the gripper nears it.), C-0016 (Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands.), C-0017 (Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts.), C-0028 (Do board and sim disagree reproducibly per cell)<br><sub>claude: E-0020/E-0021/E-0022 are running and cover their targets; the inbox is empty so S8 is not yet warranted. Four mechanism hypotheses — motion substitution for the name (C-0013), slot-proximity geometry strengthening slot steering (C-0015), name represented but weakly commanding actions (C-0016), and seed variance inflating the P-MIX reset result (C-0017) — have no queued experiments. Designing factual-history swaps and regressions for C-0013/C-0015/C-0016 and independent P-MIX refits for C-0017 uses existing trajectories at near-zero GPU cost and keeps the queue from running dry. Voter 2's S3 for C-0028 (board/sim disagreement stability) is premature: C-0028 already has clear falsification predictions and needs a diagnostic experiment design, not a hypothesis-formulation stage. / codex: For C-0028 (whether Raspberry Pi and floating-point simulation disagree reproducibly on the same benchmark trials), formulate distinct predictions for run-to-run variation, execution timing, and persistent deployment differences while the instruction-grounding experiments run.</sub>
- **T01 Robot-init is the weakest observed board family** → S3 hypotheses · C-0027 (Robot-init is the weakest observed board family), C-0041 (Episode-horizon exhaustion (eval artifact))<br><sub>codex: While the paired-start and board repeat experiments enter the queue, use the saved Robot-init trajectories to sharpen the episode-horizon hypothesis by separating episodes that still hold the intended object at cutoff from those that have already failed during carry or release. / claude: While the paired-start simulation and the Robot-init-vs-Language board repeat run in the queue, use the saved Robot-init trajectories (perturbed-start cells, C-0027) to sharpen the episode-horizon hypothesis C-0041 at zero GPU cost by separating episodes still holding the intended object at the cutoff from those already lost during carry or release.</sub>
- **T02 Is the paraphrase command identifiable from text alone** → S1 diagnose · C-0029 (Is the paraphrase command identifiable from text alone), C-0031 (Scene facts resolve ambiguous references), C-0035 (Paraphrases omit a distinguishing scene detail)<br><sub>claude: Design and preregister the missing blinded text-reader panel (testing whether readers can uniquely identify the intended robot command from paraphrase text alone) that is a prerequisite for E-0026: E-0026 currently has no claim targets in the queue schema and depends on E-0024 (a T01 starting-pose experiment) that will never produce the Item-MK eligibility labels E-0026 requires. The text panel must be registered as a T02 experiment with correct targets (C-0029, C-0031, C-0035) before E-0026 can be admitted as runnable. / codex: Preregister a blinded human text-only panel for C-0029 (whether wording uniquely identifies the intended command), then use its compatibility judgments to design a matched-image follow-up for C-0031 (scene-dependent reference) and C-0035 (ambiguity that persists with a clear scene).</sub>
- **T03 Record mismatches inflate command-selection errors** → S2 find problems · C-0036 (Record mismatches inflate command-selection errors)
- **T04 Teacher-inherited behaviour under init shift** → S1 diagnose · C-0043 (Teacher-inherited behaviour under init shift)<br><sub>claude: While experiments E-0027 (teacher behavioral overlap and nominal-start rollouts) and E-0028 (open-loop first-chunk command comparison) run in the queue, sharpen the mechanistic split inside C-0043 — (a) teacher policy is itself brittle to init shift and the student copies this behavior at test time, versus (b) the teacher never generated training labels at perturbed starts so the student is OOD there (C-0039) — into two distinct sub-claims each with their own predictions and falsification conditions, so T04 has a prepared interpretation for either experimental outcome. / codex: For C-0043, the hypothesis that BCall inherited starting-pose sensitivity from its teacher, repair and validate the rollout and opening-command decision rules on known-answer cases before spending compute on new rollouts.</sub>

## How we got here

- [Chapter 3: Current chapter (no digest yet)](history/chapters.md#chapter-3) · iterations 16–19
- [Chapter 2: Diagnosing pose and language failures](history/chapters.md#chapter-2) · iterations 6–15
- [Chapter 1: Iterations 1–5](history/chapters.md#chapter-1) · iterations 1–5

## Where to look

| To see | Open |
|---|---|
| the whole flow: thread cards, idea graphs, both models' documents side by side | `python -m rloop report --open` → `process/report.html` (local file, not on GitHub) |
| the research so far, in plain language | [RESEARCH.md](RESEARCH.md) |
| how ideas connect, hypothesis board | [history/ideas.md](history/ideas.md) |
| iteration by iteration, with briefs | [history/chapters.md](history/chapters.md) |
| experiments, every claim, graveyard, escalations | [history/records.md](history/records.md) |
| the same in the terminal | `python -m rloop status` · `flow` · `history` · `show N` |
