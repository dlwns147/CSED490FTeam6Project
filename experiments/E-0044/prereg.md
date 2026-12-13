# Preregistration — E-0044: feasibility of the completed-placement appearance contrast (C-0058)

**In plain words**: on long LIBERO-10 tasks our head often finishes the first sub-step and then fails the second. One
idea is that the finished object, sitting in an unusual but valid pose, confuses the head even when it never bumps
into it. Before testing that, this check counts how many failures of the current L10 head happen after a finished,
settled first placement with no contact with that object afterwards, in how many tasks, and what a replay costs.
It gives no answer to the question itself.

- Type: feasibility check (PARK from both gates; PROCESS "Continuations and PARK")
- Target claims: C-0058 (D1)
- Source: scouts/261213-1150-D1b17 K1 (codex #1). Gates: Codex R1 PARK strong, R2 (value split) PARK moderate; Claude R1 REJECT incremental, R2 (value split) PARK moderate.
- Gates' open (quoted, Claude R2): "On native Plus LIBERO-10 with the first placement required to stay true, does predicate-preserving visual canonicalization exceed a collision-only oracle credited with every contact-exposed failure by >=5 pp for the 12M student, and beat a matched noncanonical edit".

## Missing fact and decisions, as the gates wrote them
Claude R2: "number f of contact-free, editable C failures after a stable completed placement, and how many tasks they span, plus measured cost per continuation. Cheapest measurement: census of the 105 existing E-0032 C trajectories (contact logging excludes necessary static support and includes indirect paths), then the capped 8-cell replay pilot only where traces are insufficient. If f<6, or the favourable cells span <=3 of 10 task clusters ..., or the charged schedule exceeds 12 GPU-h / 4 h: REJECT on this panel (superiority unattainable). If f>=6 across >=4 tasks ... and the schedule fits: run the full three-arm continuation screen."
Codex R1: "Construct the optimistic paired outcome vector from eligible contact-free failures, compute its simultaneous task-cluster bounds, and price the complete replay schedule. Advance if +5 pp and positive simultaneous lower bounds are attainable within the cap."

## Probe p1 (E-0032 C head, the 105 Plus L10 cells of E-0032; no new units)
Native C runs on the 105 cells as in E-0032 (re-run with logging if the stored traces lack object poses / contacts). Per failed episode: was the first sub-goal predicate true and stable (hand detached, object settled) at some tick; after that tick, any contact involving the completed object (robot, carried object, supports touched by them; ambiguous = exposed); does the predicate stay true. Report f (contact-free failures after a stable completed first placement), their tasks, the optimistic paired vector (V=1 on all f, H=max(B,C)) with its 10-task cluster bootstrap lower bound, restored-replay fidelity on up to 8 eligible states, GPU-s per continuation, projected cost of the three-arm screen.

## Decision rule
| p1 outcome | Next |
|---|---|
| f < 6, or eligible cells in <= 3 tasks, or optimistic lower bound <= 0 | stop: C-0058 parked (superiority unattainable on this panel) |
| replay not faithful | tooling fix |
| schedule > 12 GPU-h / 4 h | stop: infeasible at this budget |
| all hold | write the three-arm screen prereg -> review |

## Budget
<= 2 GPU-h on gs09; no board.
