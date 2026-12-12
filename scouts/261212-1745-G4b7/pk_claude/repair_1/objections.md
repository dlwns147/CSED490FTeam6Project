# Gate objections, round 1 (Codex value gate, quoted)
```gate
gate:
- id: K1
  verdict: REJECT
  class: strong
  pattern: strawman-rival
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused ‘language-conditioned policy instruction embedding projection onto training span out-of-distribution paraphrase failure execution vs wrong object 2026’ and ‘VLA object synonym paraphrase failure text encoder embedding small policy December 2026’. Live search through 2026-12-12 covered ‘robot policy paraphrase projecting language embedding onto span task prototypes orthogonal residual subspace denoising robot instructions’. Checked internal records for paraphrase, synonym, off-span, training span, selector, E-0017 and E-0029."
  nearest: "arXiv:2603.28301 §6.3 and Tables 4/9 define the planning account and eligible tasks. arXiv:2611.24076 §3 separates bowl approach from completion. arXiv:2608.02497 Appendix B.1 uses frozen T5-large token states and a trainable projection. Internally, E-0017 observed canonical 30/30 versus raw 24/30 on board. E-0029/C-0053 passed audit and was promoted."
  shown: "E-0029 compared paraphrase training against BCall on 210 Spatial board cells: 187 versus 172 successes, paired gain 7.14 pp [2.86, 11.90], p95 latency 88 versus 123 ms. Its post-lift failure counts, 15 versus 33, pool seven families. They cannot locate the Language gain. E-0029 never tested frozen-head projection, and ParaVLA learns its projection and action policy on canonical tasks. Neither comparison settles K1."
  open: "Can orthogonal projection of a fresh instruction let frozen BCall match the promoted head on held-out paraphrases at matched Pi latency and energy? If projection rescues a trial, does it restore the intended destination or improve execution while the intended task stays fixed?"
  reason: "A learned destination selector satisfies the entire causal WIN rule on the shared-bottle tasks. The practical selection rule also allows replacement on a point estimate within 3 pp. At the stated ±9 pp half-width, an observed tie could admit a 9 pp loss. The same precision cannot establish the selector's ±5 pp equivalence near zero. E-0017's 20 pp board gap on Spatial does not establish a gap of that size on Goal."
  contribution: "A board-confirmed win would let deployers omit paraphrase collection and retraining for these BCall tasks at matched operating cost. A resolved loss would retain E-0029 and retire training-span projection as a substitute on the tested paraphrases."
  repair: "Make projected frozen BCall versus the promoted paraphrase-trained head the primary paired comparison on commands both heads were trained to execute, using held-out wording. Count fresh-instruction encoding and projection in Pi latency and energy. Adopt projection only if the lower confidence bound on its success difference clears −3 pp at matched cost. Keep causal attribution secondary unless a scorer distinguishes the full pursued task, including destination, from execution failure on the paired rescues."
```