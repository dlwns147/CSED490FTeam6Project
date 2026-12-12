# Dispositions — batch 261213-0640-G9b12 (G-9, Goal P areas)
Status 06:55: Codex gate done; Claude gate running (both gates required to adopt). Repairs follow both answers.
| K | source | Codex gate | Claude gate | repair | rule |
|---|---|---|---|---|---|
| K1 int8 Hailo calibration recompile on photometric families | claude #1 | REJECT moderate (strawman-rival: representative on-policy calibration, arXiv:2611.30178, also satisfies WIN; float-gap ceiling invalid) | pending | due (author clsr) | pending |
| K2 scene-level HEF-vs-float effect variance (independent-repeat covariance) | codex #1 | PARK strong; missing: 30-cell dev slice feasibility (controlled float reference throughput on the Pi, clustered precision for 210 cells; >=1,380 executions need <=31.3 s each) | pending | - | pending |
Codex shown (K2): LoopQ arXiv:2611.05093 paired Plus quantization losses do not estimate persistent scene-level backend effects; Hailo-8L CNN chip replay median Pearson 0.99995 (arXiv:2611.32718). open: does Var(HEF-minus-float scene success) exceed 0.04 on fresh incumbent Spatial cells, and persist after representative calibration?
