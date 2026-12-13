# Dispositions — batch 261213-1150-D1b17 (D1: memory / stage / long-horizon, action representation)
Round 1 (11:56):
| K | source | Codex R1 | Claude R1 | rule | next |
|---|---|---|---|---|---|
| K1 completed-subgoal appearance derails the next skill (contact-free failures) | codex #1 | PARK strong (census of 105 E-0032 C trajectories: >= 6 contact-free failures, attainable simultaneous bounds, priced replay) | REJECT incremental (no decision changes: canonical render not deployable, no invariance method exists; max() oracle; few clusters; pi0.5 hide-displaced +1.7 pp vs restore +10.0 pp, arXiv:2611.32245) | value split | both threads re-gate on value |
| K2 own-action history makes DAgger labels learnable (stage aliasing) | claude #1 | REJECT moderate (WIN can adopt H when a history-free recipe is better; extra optimisation confound; history encodes execution continuity) | PARK moderate (step 0: linear stage probe on student features +/- history, < 1 GPU-h; AND rule; matched dims; cached-feature arm) | split, different clearing results -> repair | author repair (clsr), then re-gate both |
Round 2 (12:00):
- K1 value split resolved: Codex R2 PARK moderate, Claude R2 PARK moderate (same clearing census: f >= 6 contact-free C failures over >= 4 tasks, schedule within 12 GPU-h / 4 h) -> ADOPTED as PARK: C-0058, E-0044 feasibility.
- K2: author repair done (method contest vs max(C', A, K1) at matched steps; label-loss mechanism read; K1 and Fh arms); re-gates running (Codex cxr, Claude clr). Last repair: adoption needs accept_if from both.
Round 3 (12:02, last repair):
- K2: Codex R2 REJECT moderate (accept_if empty); Claude R2 REJECT moderate with accept_if (deterministic-chunk L2 mechanism metric; stage-swapped history donor; within-task held-out split; Pi timing first). Rule: after the last repair adoption needs accept_if from both -> NOT ADOPTED; stops.
Batch result: 1 adopted (K1 -> C-0058, E-0044), K2 not adopted.
