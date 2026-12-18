# Preregistration — E-0040: feasibility of the post-miss teacher-takeover contrast (C-0056)

**In plain words**: on the moving-receptacle task our head (E-0035 N) usually fails after its first off-target
release, then retries without placing. This check measures whether a test of "hand control to pi0.5 at that moment"
can be decisive within budget: how many episodes reach that moment, whether we can branch a saved episode exactly,
and how much it costs. It gives no answer to the question itself.

- Type: feasibility check (PARK from both gates; PROCESS "Continuations and PARK")
- Target claims: C-0056 (D2)
- Source: scouts/261213-0830-G7b13 K1 (codex #1). Gates: Codex R1 PARK moderate, R2 (value split) PARK moderate; Claude R1 REJECT incremental, R2 (value split) PARK moderate.
- Gates' shown (Claude R2, quoted): "Policies differ on common failure states (RoboRecover). Mixed student-state teacher-label DAgger gives +7 [-2,+16] on F3 with release offset unchanged (E-0035). Neither splits post-miss from moving-phase headroom on N's states at the 60 s deadline."
- Gates' open (quoted): "Does pi0.5 at 120.7 ms, taking over after N's first unresolved lifted release, give >= +10 pp net 60 s success over continued N across all 200 F3 v10 cells, counting N-only losses?"

## Missing fact and decisions, as the gates wrote them
Claude R2: "the proposed 40-cell paired branch pilot (4 cells/task), recording eligible N failures, N-only losses,
per-task paired differences, N-to-N replay agreement and elapsed cost of all arms. If the upper bound on eligible N
failures is >= ~17% of cells, the projected task-cluster half-width can separate +10 pp from 0, replay is faithful and
all arms fit 12 GPU-h / 4 h: run the 200-cell crossover. If not: stop; the post-miss vs moving-phase allocation stays
with E-0035-style mixed DAgger." Codex R2: "Proceed if the projected comparison can resolve the ten-point decision
within 12 GPU-h and four hours wall. Stop if eligible headroom or attainable precision precludes that decision."

## Probe p1 (development cells only: 4 cells per task x 10 tasks, fresh keyed inits not in E-0034/E-0035 F3 panels)
- Arms per cell, sharing N's prefix: (a) N continued; (b) at the first lifted release that leaves the receptacle stopped and the object settled without success, branch at the next policy request boundary and hand control to pi0.5 at its measured 120.7 ms async delay (hold rule as deployed); (c) N-to-N branch replay from the same saved state (fidelity check: must reproduce (a) exactly or within the known render nondeterminism).
- Record: eligible cells (a branch point exists), N success / failure, teacher-only and N-only completions, per-task differences, replay agreement, teacher query count, wall and GPU time per arm.
- Project: 200-cell task-cluster half-width for (b) - (a) and total GPU-h / wall for the 200-cell crossover.

## Decision rule
| p1 outcome | Next |
|---|---|
| branch replay not faithful | tooling fix (not a park) |
| eligible-failure upper bound < ~17% of cells, or projected half-width cannot separate +10 from 0, or cost > 12 GPU-h / 4 h | stop; C-0056 parked as infeasible at this budget |
| all hold | write the 200-cell crossover prereg -> review |

## Budget
- p1 <= 3 GPU-h on gs09 GPUs 4-7 (sim + pi0.5 service); no board.
