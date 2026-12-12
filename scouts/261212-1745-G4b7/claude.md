I've read the stage-2 observations and checked two more papers. Both first-pass entries die as written. Their strongest parts combine into one gap that the observations sharpen.

**What died and why**
- **Stage-1 entry 1 (on-board static text encoder vs a ported sentence encoder): moved to leads.**
  - The cost case is weak. The instruction is encoded once per change and cached, so text-path latency and bytes barely matter at deployment.
  - The code-classifier arm is a canonicalizer. E-0018 shows the best one reached only 0.79 mapping accuracy, and the charter lists canonicalizers as weak.
  - Counterexample: suppose the rival is true (a pretrained encoder plus paraphrase training is enough). The "A ≥ R1 within −3 pp" rule still fires whenever the two are equal. That outcome changes nothing.
  - SimVLA 2.0 (arXiv:2611.39682, Dec 2026) already conditions on a learned token table with no language pretraining: 96.5 vs 98.8 on LIBERO-PRO semantic-instruction perturbations. That removes most of the novelty.
- **Stage-1 entry 2, as framed, dies.** Moving an embedding toward another task's embedding makes the head run that other task under every account, so its WIN fires trivially. I rebuilt it around a different split: the part of the paraphrase embedding inside the span of the trained instruction embeddings ("in-span") versus the part outside it ("off-span"). Two observations sharpen it:
  - E-0029: the paraphrase head moved failures from post-lift (33→15) to pre-lift (5→8).
  - E-0017: the same head scores 30/30 with the canonical instruction and 24/30 with the paraphrase.

```gaps
gaps:
- title: "Paraphrase damage in a pooled-embedding small policy: wrong-task selection, or execution degraded by the off-span part of the embedding?"
  root_question: "When a small policy conditioned on one pooled sentence embedding fails a paraphrase, is it selecting the wrong trained task (LIBERO-Para's planning-level account), or completing the right task badly because the part of the embedding outside the training-instruction span pushes the head off its training manifold (the choice-right / completion-wrong pattern of arXiv:2611.24076)?"
  contribution: "If the off-span account wins: paraphrase robustness in pooled-embedding policies is mostly an input-geometry problem. Projecting the embedding onto the training span (no training, same on-board cost) recovers most of the loss, so deployers of small language-conditioned heads can skip paraphrase data collection and a heavier text path. If the selection account wins: input-geometry fixes for pooled-embedding heads can be dropped, and paraphrase robustness needs data or an encoder that changes which task gets selected."
  source_type: "bridge (our observations x lit-lit disagreement)"
  source: "(1) arXiv:2603.28301 LIBERO-Para: 79.5-95.5% of paraphrase failures are planning-level divergence. Removing it loses the rival's quantitative prediction (wrong-object, pre-lift failures). (2) arXiv:2611.24076: unseen synonyms keep the correct bowl choice, but completion is 67.6% vs 100%; retraining only the connector repairs completion. Removing it loses the hypothesis's published precedent; the question would rest on our observations alone. (3) E-0029 (audited): with the paraphrase-trained head, post-lift failures fall 33→15 and pre-lift failures rise 5→8. Removing it loses the evidence that this head's damage is mainly completion, and with it the reason to expect the off-span arm to matter. Caveat: the counts pool all families, not Language cells only. (4) E-0017: same head, 30/30 canonical vs 24/30 raw paraphrase on board. Removing it loses the measured damage on these units; the gap would then need its baseline run first."
  first_pass: "From stage-1 entry 2 (distance vs direction). Stage 2 replaced the direction contrast, which fires under both accounts, with an in-span/off-span split, and added E-0029's failure-phase shift and E-0017's damage. Stage-1 entry 1 dropped to leads."
  thesis: "T-2: language robustness without an off-board language model"
  hypothesis: "Off-span extrapolation. The 12M head was fit to a few dozen instruction embeddings, so it responds to the paraphrase's off-span residual as out-of-distribution input. That residual degrades the action chunk after the correct object is chosen. Predictions: (a) adding random off-span noise to the canonical embedding, at the same norm as the paraphrase residuals, costs ≥10 pp, mostly as post-lift failures; (b) removing the residual from the paraphrase embedding recovers ≥50% of the canonical-paraphrase gap; (c) more than half of raw-paraphrase failures pick the correct object first."
  rival: "Task-selector account (LIBERO-Para; frontier B row 2, 'instruction = task-ID selector'). The head reads only which trained instruction the embedding is closest to. Predictions: (a) canonical + matched-norm off-span noise stays within ±5 pp of canonical; (b) projected paraphrase stays within ±5 pp of raw paraphrase (the in-span part, which carries the selection, is unchanged by the projection); (c) failures are mostly wrong-object, pre-lift."
  estimand: "Paired success difference, projected paraphrase − raw paraphrase (A2 − A1), as a fraction of canonical − raw (A0 − A1) on BCall, with the off-span noise effect A3 − A0 as the second contrast. Both use a task-cluster bootstrap."
  poc: "Sim. Frozen BCall head, fixed scenes and initial states, paired across arms. Units: LIBERO-Para paraphrases on LIBERO-Goal scenes, about 400-600 episodes per arm across 10 task clusters, plus LIBERO-Plus Language cells for the suites BCall was trained on. Arms: A0 canonical; A1 raw paraphrase; A2 paraphrase projected onto the span of BCall's training-instruction embeddings; A3 canonical + random off-span vector with the norm of the matched paraphrase's residual; A5 paraphrase-trained head (t2_ours_para_t) on raw paraphrases, the method contest at identical on-board cost. Scorer: success, plus failure phase from the trajectory (first lifted object = named object? failure before or after the lift). Precision: about ±9 pp task-clustered half-width at roughly 210-600 cells per arm (G4b5 screen figure). Effects are resolvable only if A0 − A1 ≥ 20 pp. Cost: about 8-12 GPU-h for 5 arms (estimate, unverified)."
  win_kill: "Off-span wins: A2 − A1 ≥ 0.5×(A0 − A1) with the interval excluding 0, AND A3 − A0 ≤ −10 pp, AND post-lift failures are more than half of A1's failures. Requiring all three blocks the counterexample where projection fixes wrong-object choices, which the selector account would also allow. Method contest: if A2 ≥ A5 − 3 pp, projection (no paraphrase data, same 12M head, same 9.5M encoder, same latency) replaces paraphrase training as the T-2 recipe; if A5 wins by more than the interval, keep E-0029 and stack projection on it as a follow-up. Selector wins: A3 and A2 each within ±5 pp of their references, with wrong-object pre-lift failures dominant. Then input-geometry fixes for pooled-embedding small heads on LIBERO are retired, and LIBERO-Para's planning-level account extends to ≤20M policies. Mixed or overlapping intervals: report as inconclusive. A0 − A1 < 15 pp in sim means there is too little damage on these units; that is a feasibility result, not a finding. The 15-20 pp thresholds come from the E-0017 board gap (20 pp) and the ±9 pp precision."
```

```leads
leads:
- Stage-1 entry 1 (on-board action-invariant static text encoder) dropped: little cost benefit because the instruction embedding is cached, SimVLA 2.0 (arXiv:2611.39682) already runs language conditioning without a pretrained encoder, and the WIN fired under the rival. Revive only if the Pi cannot run a transformer text encoder without installs (unverified).
- arXiv:2610.19438: LIBERO-Spatial is about 74% solvable without the instruction. Before reading E-0019/E-0029's Spatial Language gain as language robustness, run a wrong-instruction control.
```

```searches
searches:
- {query: "language-conditioned policy instruction embedding projection onto training span out-of-distribution paraphrase failure execution vs wrong object 2026", where: "web (extended)", hits: ["arXiv:2611.39682 SimVLA 2.0: Instruction-Conditioned Control without Language Pretraining", "arXiv:2610.00542 Does Continual Imitation Learning Remain Grounded? A Language-Perturbed Benchmark for Robotic Task Retention", "arXiv:2610.19438"], open: "no paper projects instruction embeddings onto the training span or separates in-span from off-span effects"}
refs:
- {id: "arXiv:2611.39682", title: "SimVLA 2.0: Instruction-Conditioned Control without Language Pretraining", url: "https://arxiv.org/html/2611.39682", checked: "2026-12-12"}
- {id: "arXiv:2610.00542", title: "Does Continual Imitation Learning Remain Grounded? A Language-Perturbed Benchmark for Robotic Task Retention", url: "https://arxiv.org/pdf/2610.00542", checked: "2026-12-12"}
papers:
- {id: "arXiv:2611.39682", title: "SimVLA 2.0: Instruction-Conditioned Control without Language Pretraining", date: "2026-12", result: "0.6B (0.3B SigLIP2 vision tower); instruction token IDs index a randomly initialized embedding table trained only on actions; LIBERO-PRO semantic-instruction perturbations 96.5 vs 98.8 for the language-pretrained SimVLA; claims to tolerate LIBERO-Para paraphrases but gives no number in the part read", assumption: "Action supervision alone gives enough instruction identity for a low-level controller", endpoint: "LIBERO-PRO / LIBERO success", open: "LIBERO-Para numbers, failure phase, unseen object synonyms (a random table has no prior for unseen words)", contradicts: "arXiv:2005.07648 (pretrained LM needed for synonyms)"}
```

**Not verified:**
- SimVLA 2.0's LIBERO-Para numbers: I read only the first 100k characters of the paper.
- Whether BCall was trained on LIBERO-Goal. If not, the LIBERO-Para units fall back to LIBERO-Plus Language cells.
- How many training instructions BCall saw, which sets how many dimensions the training span has.
- E-0029's failure-phase counts pool all families, not Language cells only.
- The GPU-hour estimate.
- The "Editing robot weights … 65 embedding rows" page appeared only as a secondary article; I did not open it.

Sources:
- [SimVLA 2.0 arXiv:2611.39682](https://arxiv.org/html/2611.39682)
- [arXiv:2610.19438](https://arxiv.org/pdf/2610.19438)
- [arXiv:2610.00542](https://arxiv.org/pdf/2610.00542)
- [arXiv:2005.07648](https://arxiv.org/pdf/2005.07648)
- [Baidu article on embedding-row editing](https://intl.cloud.baidu.com/en/article/10901992)
