**What changed.** Thread T04 moves from an open question ("does the teacher also fail under init shift?") to two preregistered diagnostic experiments and a free prerequisite records check, with explicit guard rails on what behavioral co-failure can and cannot establish.

**Question.** Does the π0.5 teacher — the model whose rollouts supplied BCall's distillation targets — also fail on the same LIBERO-Plus Spatial Robot-init cells where BCall scores 20 out of 30, and do both models share the same first-chunk under-correcting heading error from perturbed starts?

**Result.** Two experiments are preregistered: (1) a behavioral overlap and within-scene nominal-start comparison for the teacher on the 30 Robot-init cells, costing 0–8 GPU-h depending on whether a planned teacher simulation has already completed; (2) a cheap open-loop first-chunk command comparison — querying teacher and student commands from identical reset states without running full episodes — costing 0.3–0.5 GPU-h. A free CPU records check (whether the teacher's distillation labels covered perturbed starts) is a prerequisite that determines how to interpret both experiments.

**Why we think so.** The proposals are grounded in the structure of the problem and in prior board runs establishing BCall's per-cell outcomes; no teacher results on these cells exist yet, so both experiments are designs, not findings.

**What would prove it wrong.** If the teacher succeeds all ten BCall board failures from perturbed starts (experiment 1), inherited behaviour is refuted on this panel and the gap is student-specific. If both models emit target-directed first chunks from perturbed starts (experiment 2), the under-correction signature is absent and later failure modes become the priority.

**Disagreements.** Both models agreed on the core design and on the key limitation that shared failure does not prove supervision causality. The main resolved difference was experiment ordering, settled by conditioning on g360 completion status.

**Next.** Records check (free, CPU only), then run both preregistered experiments; total estimated cost 1–9 GPU-h. While they run, advance T04 to S3 to sharpen the mechanistic distinction between inherited policy brittleness and training-coverage gap, so the thread has a prepared interpretation for each outcome.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._
