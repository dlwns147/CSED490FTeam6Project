# project — research status

iteration 23 · GPU 0/500 h · API $139.97 · updated 2026-12-02 22:13

| Model usage | Claude | Codex |
|---|---|---|
| last 5 h | 56.58M tok · 68 calls · ≈$113.15 | 6.83M tok · 66 calls |
| last 7 days | 64.86M tok · 80 calls · ≈$139.96 | 8.87M tok · 87 calls |
| total | 64.86M tok · 80 calls · ≈$139.96 | 8.87M tok · 87 calls |

## In progress

### ▶ Robot-init is the weakest observed board family

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | On 210 fresh LIBERO-Plus Spatial cells (30 per perturbation family, one run per cell), the perturbed-initial-robot-pose (Robot-init) family is the weakest observed for the deployed 12M BCall head (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it on the board; with single runs and different per-system deployment timing, whether this reflects sensitivity to initial-pose shift versus shared task difficulty, capacity, distillation or quantization is unresolved.<br><sub>C-0027 · From C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive. · source `context/latest_results.md`, `context/selection_line_queue.md` · iter 4</sub> |
| **Key hypothesis** | **C-0037 Opening-command error from unfamiliar start** — not tested yet<br>On the LIBERO-Plus Spatial Robot-init cells the deployed BCall policy issues a faulty first open-loop action chunk from a perturbed start - under-correcting so the signed first-approach error tracks the start-offset direction, and/or emitting a clipped/saturated command - rather than failing because the scene is hard or time runs out.<br><sub>other hypotheses: not tested yet 12 · why this one: Comparing issued commands with realized opening motion from paired starts can distinguish an early command error from a posture constraint.</sub> |
| **Test** | **E-0028** Open-loop first-chunk command comparison on matched Robot-init states — not run yet · [PoC page](experiments/E-0028/poc.md) |
| **Running** | **T01** Robot-init is the weakest observed board family — D design experiment · E-0025<br>**T04** Teacher-inherited behaviour under init shift — S1 diagnose · E-0028 |
| **Model usage** | Claude 12.01M tok · 24 calls · ≈$43.21 | Codex 2.22M tok · 25 calls |
| **Latest change** | The low score on perturbed-start cells is now organised into a clear set of competing explanations split into "what goes wrong before the robot first lifts an object" and "what goes wrong after it lifts one", and we found that most failures happen after a lift.<br><sub>iter 18 · S3 hypotheses</sub> |

### ▶ Is the paraphrase command identifiable from text alone

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | The LIBERO-Plus Spatial language gap has two separable causes currently conflated: whether an independent human reader can recover the benchmark's intended command from a held-out paraphrase using only the information available to the text model (identifiability), and whether similarity/choice-based off-board canonicalizers can select it; on the tested selectors none reached the 0.95 board-eligibility bar (bge-base 0.79, a 7B chooser 0.72, all-MiniLM 0.63) because the paraphrases vary the referring expression while the ten candidate commands differ only in spatial relation.<br><sub>C-0029 · From C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive. · source `context/latest_results.md` · iter 4</sub> |
| **Key hypothesis** | **C-0031 Scene facts resolve ambiguous references** — not tested yet<br>Some LIBERO-Plus Spatial paraphrases permit multiple canonical commands from text alone because choosing the intended command requires locating the described object in the matching scene.<br><sub>other hypotheses: not tested yet 5 · why this one: Independent readers with and without the matching scene can determine whether visual information resolves an ambiguous command.</sub> |
| **Running** | **T02** Is the paraphrase command identifiable from text alone — S1 diagnose · E-0026<br>**T03** Record mismatches inflate command-selection errors — S2 find problems · E-0023 |
| **Model usage** | Claude 23.52M tok · 28 calls · ≈$50.86 | Codex 3.79M tok · 31 calls |
| **Latest change** | E-0023 (the forensic reconstruction of historical command-selection scores, testing C-0036) returned an incomplete result — the scoring keys were verified correct for all 390 variants, but the original selector choices cannot be recovered from E-0018's archives — so C-0036 (record mismatches inflate command-selection errors) remains hypothesized.<br><sub>iter 16 · S2 find problems</sub> |

### ▶ The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.

`Gap ✓ ─ Key hypothesis ✓ ─ Test ◐ ─ PoC ◐ ─ Result ○`

| | |
|---|---|
| **Gap** | The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.<br><sub>C-0002 · source `docs/QUEUE.md#P-XINST` · iter 0</sub> |
| **Key hypothesis** | **C-0003 At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.** — ✓ supported<br>At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.<br><sub>other hypotheses: not tested yet 8, ✗ refuted 1 · why this one: The supported reset-frame dependence on training examples and decision-frame weighting supplies a matched behavioral baseline for the proposed slot-position penalty.</sub> |
| **Test** | **E-0009** does the DAgger history-boundary bug change the P-DOSE conclusions? — audit ✗ · [PoC page](experiments/E-0009/poc.md) |
| **PoC** | **C-0021 A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement.** — not tested yet<br>A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement. |
| **Running** | **T05** Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands. — D design experiment<br>**T06** Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts. — D design experiment |
| **Model usage** | Claude 3.52M tok · 7 calls · ≈$10.75 | Codex 947.1k tok · 9 calls |
| **Latest change** | We now have a test for when the object name stops steering the robot and a separate comparison for which policies share the failure.<br><sub>iter 5 · S1 diagnose</sub> |

## Experiment queue

First in, first out. Ideas keep developing while these run.

| # | Experiment | State | Thread | Tests |
|---|---|---|---|---|
| E-0020 | Does the object name steer the first moving command? | ▶ running | main | C-0025, C-0011, C-0012 |
| E-0021 | Which policies lift and place the named object? | ▶ running | main | C-0026, C-0002 |
| E-0022 | Does student steering weaken away from expert examples? | done — awaiting analysis (audit ✗) | main | C-0014, C-0023 |
| E-0023 | Reconstruct historical selector scores | done — awaiting analysis (audit ✗) | T03 | C-0036 |
| E-0024 | Paired nominal and perturbed starts | ▶ running | T01 | C-0027, C-0037, C-0038, C-0040 |
| E-0025 | Repeat Robot-init and Language on the Pi | ▶ running | T01 | C-0042, C-0027 |
| E-0026 | Image-assisted reader panel on ambiguous subset (E-0026) | ready | T02 | – |
| E-0027 | Teacher behavioral overlap and nominal-start paired rollouts on Robot-init cells | ready | T04 | C-0043, C-0040 |
| E-0028 | Open-loop first-chunk command comparison on matched Robot-init states | ready | T04 | C-0043, C-0037 |

## Next steps

- **main** → S2 find problems · C-0013 (Recent motion substitutes for the instructed name during pre-close replanning.), C-0015 (Approach geometry strengthens steering toward the trained slot as the gripper nears it.), C-0028 (Do board and sim disagree reproducibly per cell), C-0050 (Run variation explains Spatial disagreements), C-0051 (Execution timing changes Spatial outcomes), C-0052 (Deployed inference changes consequential commands)<br><sub>claude: Design the smallest discriminating tests: (1) an opposing-motion-history name-swap on the saved E-0010 rollouts (offline, no board needed) to separate 'recent motion replaces the instructed name' (C-0013) from 'the gripper is pulled to the trained slot as it nears it' (C-0015); and (2) stratified fresh board-plus-simulation repeats on the 28 Spatial cells where board and sim disagree (C-0028) to decide among run-to-run variation (C-0050), execution timing (C-0051), and on-device inference altering commands (C-0052). Board runs queue behind the paraphrase job now using the Pi. / codex: Design fresh within-system and cross-system repeats to test whether the same scenes consistently favor one system, and check whether changing the object name after opposite approaches to the same pose can distinguish motion-following from attraction to the usual slot.</sub>
- **T01 Robot-init is the weakest observed board family** → D design experiment · C-0027 (Robot-init is the weakest observed board family), C-0041 (Episode-horizon exhaustion (eval artifact))<br><sub>claude: Design one zero-GPU discriminating experiment for the weakest board family, perturbed robot start (C-0027, 20/30 placements vs 22/30 on paraphrased-command cells): score saved board traces by the first event that loses progress toward the intended object, plus an exact-cutoff frozen-policy continuation, to tell episode-horizon exhaustion (C-0041, ran out of control steps) apart from a transport stall (C-0045, stuck short of the goal) and from grasp-slip / early-release / wrong-object / scorer artifacts (C-0046-C-0049). The round-1 S1 votes meant exactly this; S1 is not a legal stage in this solo_with_gates mode, where the design stage is D. / codex: To test whether the episode deadline explains perturbed-start placement failures (C-0041), first identify where the deployed policy lost progress in the saved board traces (C-0027), then specify a fixed extension for timeouts whose exact environment state, policy history, queued actions, timing, and random state can be restored.</sub>
- **T02 Is the paraphrase command identifiable from text alone** → S1 diagnose · C-0029 (Is the paraphrase command identifiable from text alone), C-0031 (Scene facts resolve ambiguous references), C-0035 (Paraphrases omit a distinguishing scene detail)<br><sub>claude: Design and preregister the missing blinded text-reader panel (testing whether readers can uniquely identify the intended robot command from paraphrase text alone) that is a prerequisite for E-0026: E-0026 currently has no claim targets in the queue schema and depends on E-0024 (a T01 starting-pose experiment) that will never produce the Item-MK eligibility labels E-0026 requires. The text panel must be registered as a T02 experiment with correct targets (C-0029, C-0031, C-0035) before E-0026 can be admitted as runnable. / codex: Preregister a blinded human text-only panel for C-0029 (whether wording uniquely identifies the intended command), then use its compatibility judgments to design a matched-image follow-up for C-0031 (scene-dependent reference) and C-0035 (ambiguity that persists with a clear scene).</sub>
- **T03 Record mismatches inflate command-selection errors** → S2 find problems · C-0036 (Record mismatches inflate command-selection errors)
- **T04 Teacher-inherited behaviour under init shift** → S1 diagnose · C-0043 (Teacher-inherited behaviour under init shift)<br><sub>claude: While experiments E-0027 (teacher behavioral overlap and nominal-start rollouts) and E-0028 (open-loop first-chunk command comparison) run in the queue, sharpen the mechanistic split inside C-0043 — (a) teacher policy is itself brittle to init shift and the student copies this behavior at test time, versus (b) the teacher never generated training labels at perturbed starts so the student is OOD there (C-0039) — into two distinct sub-claims each with their own predictions and falsification conditions, so T04 has a prepared interpretation for either experimental outcome. / codex: For C-0043, the hypothesis that BCall inherited starting-pose sensitivity from its teacher, repair and validate the rollout and opening-command decision rules on known-answer cases before spending compute on new rollouts.</sub>
- **T05 Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands.** → D design experiment · C-0016 (Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands.)
- **T06 Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts.** → D design experiment · C-0017 (Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts.)

## How we got here

- [Chapter 3: Current chapter (no digest yet)](history/chapters.md#chapter-3) · iterations 16–20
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
