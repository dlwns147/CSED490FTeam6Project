No gap survives stage 2, so I'm returning `gaps: []`. Both first-pass entries died: a recent paper already answers the first, and the second is mostly covered by existing methods and earlier searches.

**First pass 1 (LIBERO-10 gap: training on the student's own states vs capacity) — dead.**
- **It is already answered.** TILDE (arXiv:2610.25376 v2, Table 6) distils π0.5 into a 0.45B SmolVLA student. It queries the teacher on states the student reaches and adds teacher-run recovery trajectories. On LIBERO-10 it scores 79.6, against 63.8 for offline distillation and 64.6 for plain BC; the teacher scores 92.4. That is the contest I proposed, and the on-policy method won by about 16 points.
- **Why I can't rescue it.** Re-running it on our ≤20M head with the int8 encoder is a model-size variant of an answered question, which the gate rejects. The capacity-vs-drift reading also fails the counterexample test. If capacity is the real cause, on-policy data could still win because it spends the small student's capacity on the states it actually visits. So a win would not tell the two causes apart. The restart-from-teacher-states diagnostic is confounded too, because drift resumes after the restart.
- **A spin-off I also dropped.** TILDE says irreversible failures, such as dynamic tasks, are out of scope. I considered rewinding the simulator to just before the irreversible event and labelling there. But DAgger already labels every state the student visits before that point, so rewinding predicts no extra gain.

**First pass 2 (moving belt: stale observation vs chunk switches vs jitter) — dead.**
- **Existing methods cover it.** DelayOPSD (arXiv:2611.30534, 2026-11) trains a delayed policy to match its own synchronous version on its own rollouts: 70.4→78.7 at a 10-step delay, with nothing added at deployment. DASH (arXiv:2611.11854) is listed in the map as already handling variable latency; I could not read it.
- **Earlier scouts already searched this.** The map's search log has repeated searches separating robot-pose from target-pose staleness, post-pickup delay and the order of delays. That suggests earlier dispositions I cannot read in this folder.
- **The design is confounded.** A delay before pickup can leave a worse grasp that only fails later, so applying the factors across the whole episode cannot attribute post-pickup loss. The lead below restricts delay to after an identical pickup.
- **No measured damage yet.** Nothing shows our student trails π0.5 by ≥15 points on moving tasks.

**Frontier corrections** (for the PI to update):
- Row A2: TILDE should rank first for long horizons. VLA-MOPD shows "on-policy" now also means labels at the robot states the student visits, not only along the denoising path.
- Row C: add DelayOPSD and DASH.

```gaps
gaps: []
leads:
- Recipe, not a question: make TILDE-style distillation (π0.5 labels on the student's own states plus teacher recovery trajectories) the strongest eligible baseline for any long-horizon method on our head. Our 18-point gap (board 62.9 vs π0.5 sim 81.0; the board-vs-sim pairing is not like for like) is the damage it should close. A later method must beat it at matched teacher queries.
- Moving tasks need a baseline first: the deployed head vs π0.5 on LIBERO-Dynamic in sim under the measured board delay. Only a deficit of ≥15 points, located after pickup, would justify a delay method, judged against DelayOPSD at matched latency and with delay applied only after an identical pickup.
- TeV (arXiv:2609.39038; π0.5 73.2→79.8 on the LIBERO-10 part of LIBERO-Plus by ranking 4 candidate chunks) could feed a single-sample student. The expected margin is below what the charter wants (≥15 pp).
```

```searches
searches:
- {query: "on-policy distillation small student π0.5 teacher LIBERO-Long noise injection DART vs DAgger action chunk policy December 2026", where: "web", hits: ["arXiv:2610.25376 TILDE", "arXiv:2611.30534 DelayOPSD", "arXiv:2609.37326 Solving Without Stopping: On-Policy Distillation at Small Scale", "arXiv:2609.33409 Dense Is Not Enough"], open: "no DART-vs-DAgger comparison for chunked policies; no ≤20M student; budgets not matched"}
- {query: "DASH variable latency asynchronous action chunking VLA arXiv", where: "web", hits: ["arXiv:2611.11854 DASH", "arXiv:2509.23224 A2C2", "arXiv:2603.19199 FASTER"], open: "DASH method not read"}
refs:
- {id: "arXiv:2610.25376", title: "TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models", url: "https://arxiv.org/html/2610.25376v2", checked: "2026-12-12"}
- {id: "arXiv:2611.30534", title: "DelayOPSD: On-Policy Self-Distillation from a Synchronous Teacher for Real-time Asynchronous Policies", url: "https://arxiv.org/abs/2611.30534", checked: "2026-12-12"}
- {id: "arXiv:2611.11854", title: "Decoupled Asynchronous System for Humanoids (DASH): Latency-Agnostic Scaling of Vision-Language-Action Models for Humanoid Manipulation", url: "https://arxiv.org/pdf/2611.11854", checked: "2026-12-12"}
papers:
- {id: "arXiv:2610.25376", date: "2026-10 (v2 2026-11)", result: "π0.5→SmolVLA 0.45B, LIBERO 4-suite avg: BC 81.2, offline distill 83.5, TILDE 89.6; LIBERO-10: 64.6 / 63.8 / 79.6 (teacher 92.4); real tasks: recovery data > OPD alone, both best", assumption: "teacher can recover from student states; single AutoDAgger round, 50 episodes/suite", endpoint: "LIBERO per-suite sim success; 3 real tasks", open: "irreversible / dynamic tasks out of scope; no matched query budgets; no LIBERO ablation of on-policy labels vs recovery trajectories; no small student or hardware", contradicts: "frontier A2 #1 (FastOPD Long 59.6 as the on-policy result)"}
- {id: "arXiv:2611.30534", date: "2026-11", result: "async student matches its synchronous self on its own rollouts; SmolVLA at 10-step delay 70.4 (naive async) → 78.7; real robot 46→62", assumption: "one delay value; self-teacher sees execution-time observation", endpoint: "LIBERO, Kinetix, real-robot success", open: "jittered delay; moving targets; no RTC / A2C2 / VLASH numbers on the abstract page", contradicts: ""}
```

**Not verified:**
- TILDE's numbers come from a summarised read of its full text; the last ~5% of the page was not read.
- VLA-MOPD, DelayOPSD and DEFLECT: abstract pages only.
- DASH: only the title and ID.
- The 18-point LIBERO-10 gap compares board student results with π0.5 in sim. A sim student number on the same cells is needed.
- I could not see `scouts/261212-*/dispositions.md`, so I cannot rule out overlap with earlier batches.

Sources:
- [TILDE (arXiv:2610.25376)](https://arxiv.org/html/2610.25376v2)
- [DelayOPSD (arXiv:2611.30534)](https://arxiv.org/abs/2611.30534)
- [DASH (arXiv:2611.11854)](https://arxiv.org/pdf/2611.11854)
- [Solving Without Stopping (arXiv:2609.37326)](https://arxiv.org/pdf/2609.37326)
- [Dense Is Not Enough (arXiv:2609.33409)](https://arxiv.org/pdf/2609.33409)
- [VLA-OPD (arXiv:2603.26666)](https://arxiv.org/pdf/2603.26666v1)
- [A2C2 (arXiv:2509.23224)](https://www.arxiv.org/pdf/2509.23224)
- [FASTER (arXiv:2603.19199)](https://arxiv.org/html/2603.19199)
- [VLASH (arXiv:2512.01031)](https://arxiv.org/html/2512.01031v1)
- [Understanding Asynchronous Inference Methods (arXiv:2605.08168)](https://arxiv.org/pdf/2605.08168)
