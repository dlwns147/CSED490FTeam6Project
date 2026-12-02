**What changed.** We identified that E-0026 (image-assisted reader panel) should focus on C-0031 and C-0035 — the two mechanistic hypotheses about scene-dependent reference and persistent omission — rather than the broader embedding-scoring angle, to yield sharper falsification conditions before reader results arrive.

**Question.** Which of the competing mechanisms (scene-dependent reference resolution vs. persistent omission despite clear scenes) better explains the residual errors in paraphrase-to-command mapping, and what controlled experiments would distinguish them?

**Result.** A preregistered image-assisted reader panel (E-0026) on ambiguous items with rendered 3D scenes, comparing text-only vs. text+image readers across fresh model instances, designed to measure whether scene information resolves reference ambiguity (supports C-0031) or whether ambiguity persists despite visual clarity (supports C-0035).

**Why we think so.** The embedded predictions (C-0032, C-0034, C-0033) motivated case selection but were insufficient to isolate mechanism. E-0026 adds a direct manipulation — scene visibility — with strong controls: invariance checks on text-unique items, planted resolution and preservation items, and requirement that readers name the same scene fact to count as resolution. This reduces confounding from reader disagreement or image quality issues.

**What would prove it wrong.** (1) If fresh text-only readers drop below 0.70 on previously-confirmed text-unique items, the reader panel itself regresses. (2) If planted controls fail (resolution control < 0.80 image-arm unique-key rate, or preservation control < 0.80 multi-compat in both arms), the protocol cannot resolve ambiguity by design. (3) If both C-0031 and C-0035 show weak evidence (Δ ≤ 0.0 or residual multi-compat < 0.20), neither mechanism is supported and we return to S1.

**Disagreements.** None — the vote is unanimous on E-0026 design and the C-0031/C-0035 focus.

**Next.** Execute E-0026 (estimated ≤ 3 GPU-h, ≤ 6 wall-clock h after E-0024 completes) to test whether scene information resolves reference ambiguity. Sharpen mechanistic predictions of C-0031 and C-0035 in parallel (0 GPU-h, S3 work) so falsification thresholds are precise before results arrive.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._
