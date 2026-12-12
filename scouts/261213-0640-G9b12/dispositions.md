# Dispositions — batch 261213-0640-G9b12 (G-9, Goal P areas)
Final 07:00. Rule applied (PROCESS step 1): adopt when both gates rate strong/moderate with a verdict other than REJECT.
| K | source | Codex | Claude | repair | outcome |
|---|---|---|---|---|---|
| K1 Hailo calibration recipe (repaired to 3-arm compile-recipe contest A/B/D) | claude #1 | R1 REJECT moderate; R2 (last repair) REJECT incremental: choice among existing configurations; WIN can pick D while A is better (A=160,B=130,D=150 of 180) | R1 REJECT moderate; R2 REJECT incremental (knob; arXiv:2508.19600 mixed degraded calibration unreliable) | 1 (last) | not adopted; no accept_if; stops |
| K2 scene-level HEF-vs-float effect variance | codex #1 | R1 PARK strong; R2 (value split) PARK moderate | R1 REJECT incremental; R2 PARK moderate | value split resolved | ADOPTED as PARK -> C-0055 hypothesized, E-0038 feasibility (probe p1 started 07:00) |
K2 shown (Codex R2): "None of the cited comparisons establishes independently repeated scene-level HEF-minus-float placement probability variance on the current Pi manipulation policy. C-0028's discordance is compatible with both zero and substantial persistent heterogeneity." (Claude R2): "No source estimates Var_i of persistent HEF-minus-float scene success effects. C-0028's 13.3% discordance cannot separate V = 0.04 from 0, because V adds only about V/2 = 2 pp to expected discordance."
K2 open: "Is V > 0.04 on fresh incumbent Spatial cells, and does it persist after representative calibration?"
K2 missing fact and decisions: quoted in experiments/E-0038/prereg.md.
Published / already shown (kept): NeurIPS2026-WS-170031 (calibration states decide Hailo-8 control success; recommends paired artifact audits); arXiv:2611.32718 (Hailo-8L CNN chip replay Pearson 0.99995); arXiv:2611.05093 LoopQ (paired Plus quantization losses); arXiv:2611.30178 (on-policy calibration); arXiv:2508.19600.
