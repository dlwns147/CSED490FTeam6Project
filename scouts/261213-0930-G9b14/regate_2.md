**K1 — REJECT, incremental value.** The revision fixes the original retry-oracle objection. A closer published method changes the novelty assessment, and the revised contest omits the strongest directly eligible selector.

### What the revision fixes

My earlier objection was “Whole-episode retry headroom is neither necessary nor sufficient for decision-level selection.” The revision answers it directly with “The old slice-1 gate (whole-episode rescue H and breakage B) is removed.”

- **Resolved — both gates’ retry objections.** Executed medoid success against five rivals directly tests whether the selector improves behavior. The previous pass@4 counterexamples and ambiguous breakage denominator no longer apply. Independent continuation scoring can remain secondary.
- **Resolved — training expense.** All primary arms are training-free.
- **Partially resolved — matched-cost alternatives.** Zero noise, deeper integration and refinement are appropriate rivals. The continuity arm has a different scope from learned TeV verification.
- **Partially resolved — board confirmation.** The revision adds a direct board comparison against the best simulation rival. Its cost and the scope of the resulting conclusion still require correction.

### Deciding objections

**1. Present earlier, first raised now — the proposed mechanism already has a published implementation.**

The original candidate specified “K=4 with medoid selection.” The revision makes that operation central, describing how “Mode-seeking selection (medoid of K=4 under L2 in action-std units) avoids them.”

[KeyStone, §§3.2–3.4](https://arxiv.org/html/2605.08638v1) already derives a training-free geometric selector from the accumulation of stochastic action errors. It returns a global medoid for sufficiently concentrated samples and otherwise selects the medoid of the dominant cluster. The [released implementation](https://github.com/dywsjtu/keystone) supports flow-matching policies.

Its Table 1 reports the following results on A6000 GPUs.

| Model and workload | K | Single sample | KeyStone |
|---|---:|---:|---:|
| SmolVLA, LIBERO | 16 | 50.4% | 57.2% |
| π0.5, LIBERO | 16 | 96.8% | 97.8% |
| GR00T N1.6, SimplerEnv–WidowX | 4 | 50.0% | 63.3% |

This leaves the Pi-class matched-cost allocation question open. It does establish that the proposed selector principle and compounding-error explanation are existing work.

The omitted comparator can reverse the deployment decision. Suppose the global medoid reaches 74%, every registered rival reaches at most 62%, and KeyStone reaches 81% within the same measured latency budget. The proposed WIN ships the weaker selector. Conversely, the global medoid could fail while dominant-cluster selection succeeds, reversing the proposed retirement of K-sampling.

**This is the single independent blocker.** Even with perfect timing and precision, the registered contest cannot establish which eligible training-free geometric selector to deploy. The surviving research contribution is an allocation comparison among existing configurations on a new platform.

**2. Created by this revision — the replacement early KILL still excludes useful selection.**

The new clause is “R1 kill: median spread <0.018 std at the top-decile-spread decisions.”

E-0038 measures an encoder substitution discrepancy. It provides no lower bound on consequential action differences. Suppose 98 of every 100 decisions have spread 0.005 and two have spread 0.2. The top-decile median remains 0.005. If those two decisions govern grasp and release, selection could materially improve completion while the proposed rule terminates the contest. This reverses the decision to retire selection before testing its rivals.

**3. Still open — the comparator and latency claims exceed the implemented comparison.**

My earlier repair required “eligible TeV-style temporal verification, two-chunk refinement, zero noise and deeper integration at matched end-to-end Pi latency.”

The revised clause “selecting the candidate closest to the previous chunk's tail” implements temporal continuity. [TeV, Table 1 and Appendix B](https://arxiv.org/html/2609.39038v1) distinguishes its learned verifier from temporal baselines. On Plus, BID scored 72.2%, the base 73.2%, and TeV 79.8%. TeV's hardware latency measurements are available, although Pi eligibility remains unknown.

Restricting the contest to training-free methods is legitimate. A continuity win cannot be interpreted as a TeV win. Likewise, [Self-Refining VLA Sampling, §3](https://arxiv.org/html/2611.29383v1) uses a specific refinement schedule and two-chunk aggregation. Its actual measured execution time must determine the eligible refinement budget. The projected 80 ms increase remains unmeasured.

### Cost and precision

The revision substantially reduces cost. The earlier cap objection does not establish that the revised contest is infeasible.

| Simulation case | Episodes | Projected GPU-hours at 43–71 s/episode | Maximum average under 12 GPU-h |
|---|---:|---:|---:|
| Baseline reusable, including replay check | 545 | 6.51–10.75 | 79.3 s |
| Baseline rerun, including separate replay check | 650 | 7.76–12.82 | 66.5 s |

These are projections. If the replay episodes count toward the rerun, the second case falls to 630 episodes.

**Created by this revision — unequal comparison populations.** The clause “if measured >60 s per episode, drop arm c to the first 50 cells” can reverse the all-rivals WIN. A continuity selector that performs poorly on the first 50 cells and strongly on the remaining 55 would be discarded despite winning on the registered population. The projection does not justify that truncation at 60 seconds.

Three board arms require 315 episodes, approximately 7.61 board-hours at the historical 87-second median, plus Stage 0. With one hour reserved for Stage 0, the remaining cap permits 125.7 seconds per episode. The board comparison remains plausible.

The revised independent-cell planning calculation is reasonable. At discordance 0.30 and a 10-point difference, the approximate half-width is 10.3 pp. Actual clustered precision remains missing in the packet. The second noise stream repeats the same 105 cells and ten task clusters, so ±7.4 pp cannot be asserted without the within-cell covariance. I do not reject on precision.

Finally, a deeper-integration win would leave G-0001's revival condition unmet. That entry requires evidence that delivery benefits exceed solver costs for faster solving. A result favoring additional integration evaluates a different allocation.

The original question had moderate value because it asked whether distilled policies retain usable sample diversity. The revision explicitly demotes that mechanism to a secondary read. The primary question now chooses among existing inference recipes, including a simplified version of an established geometric selector. Under the charter's research rubric, that is incremental. The matched-cost transfer remains useful for the project track.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: incremental
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-12 continuation-ranking search and 2026-12-13 'test-time sampling verification small robot policy best-of-N LIBERO-Plus RoboMonkey 2026 lightweight verifier latency', 'memory-bandwidth bound action head batch candidates free best-of-N sampling edge CPU robot policy latency', earlier matched-NFE searches and internal HISTORY, experiment index, claims, graveyard and outcomes. New 2026-12-13 'medoid action chunks VLA diffusion policy training free consensus action selection LIBERO samples noise robot 2026', 'KeyStone geometry guided self consistency manipulation medoid action chunks arxiv LIBERO', 'robot policy flow sampling training free closest previous action chunk selection overlap BID temporal consistency LIBERO 2026', 'Refinement versus Refresh closed-loop policies NeurIPS'. Checked KeyStone method, Table 1 and official release, TeV Table 1 and Appendix B, and Self-Refining VLA Sampling refinement schedule."
  nearest: "arXiv:2605.08638 KeyStone §§3.2–3.4, §§4.1–4.3 Table 1, github.com/dywsjtu/keystone; arXiv:2609.39038 Table 1 Appendix B; arXiv:2611.29383 §§2–3; arXiv:2610.37196 Figure 2 Tables 3–8. E-0032/C-0054 HOLD audited, E-0031 done, E-0038 done, G-0001 graveyard."
  shown: "KeyStone already motivates parallel action sampling by compounding stochastic errors and selects the global medoid or dominant-cluster medoid without training. A6000 LIBERO SmolVLA K16 50.4 to 57.2, π0.5 K16 96.8 to 97.8, SimplerEnv–WidowX GR00T K4 50.0 to 63.3. TeV distinguishes learned verification 79.8 from BID 72.2 and base 73.2 on Plus. E-0032 establishes 61/105 baseline. E-0038's 0.018 encoder discrepancy establishes no minimum consequential spread. G-0001 NFE1 minus NFE4 −8.6 [−18.1,+1.0] requires timing-matched evidence that faster delivery exceeds solver cost to revive."
  open: "Which existing training-free sampler, refinement or solver allocation maximizes completion on the 12M Plus L10 student at measured Pi latency. KeyStone does not settle this Pi comparison."
  reason: "Resolved: direct executed-success comparisons replace retry headroom, undefined breakage and oracle selection; training expense removed. Present earlier, first raised now: 'K=4 with medoid selection' omits published KeyStone, which uses the same candidate batch and a dominant-cluster rule. At matched cost e=74%, registered rivals ≤62%, KeyStone=81% satisfies WIN and ships the weaker recipe. This independently blocks adoption. Created by this revision: 'median spread <0.018 std at the top-decile-spread decisions' can kill selection when only 2% of decisions have consequential high spread. 'Drop arm c to the first 50 cells' can reverse the full-panel ranking. Still open: continuity cannot stand for learned TeV verification. The 545–650 episode primary comparison projects to 6.51–12.82 GPU-h at 43–71 seconds, with cap thresholds 79.3–66.5 seconds. Three board arms project to 7.61 hours before Stage 0. Actual clustered variance is missing in packet. No precision rejection is inferred. With the mechanism secondary, the surviving question selects among existing configurations on new hardware."
  contribution: "A win would support transferring an existing geometric sampling recipe to this Pi checkpoint. A valid loss would retire the tested global-medoid recipe at the stated margin and latency. Neither result establishes a new selector mechanism or retires training-free candidate selection generally."
  repair: "For research value, identify a consequential failure of published geometric consensus and derive a method or discriminating prediction that addresses it against KeyStone at matched measured cost. Remove the unsupported spread kill and preserve full-panel comparisons. A deployment-only allocation contest belongs on the project track."
  accept_if: ""
```

```searches
searches:
- query: "medoid action chunks VLA diffusion policy training free consensus action selection LIBERO samples noise robot 2026"
  where: "Web, arXiv methods and official implementation"
  date: "2026-12-13"
  found: ["arXiv:2605.08638 Geometry Guided Self-Consistency for Physical AI", "arXiv:2610.19438 Paraphrase Consensus Is Not Self-Consistency"]
  conclusion: "Training-free geometric action-chunk consensus and a global-medoid fallback already exist. Matched Pi latency against deeper integration remains open."
- query: "KeyStone geometry guided self consistency manipulation medoid action chunks arxiv LIBERO"
  where: "arXiv §§3.2–3.4, §§4.1–4.3 and official GitHub release"
  date: "2026-12-13"
  found: ["arXiv:2605.08638", "github:dywsjtu/keystone"]
  conclusion: "KeyStone supplies a directly relevant competitor using the same candidate-generation operation without verifier training."
refs:
- id: "arXiv:2605.08638"
  title: "Geometry Guided Self-Consistency for Physical AI"
  url: "https://arxiv.org/html/2605.08638v1"
  verified: true
  checked_at: "2026-12-13"
- id: "github:dywsjtu/keystone"
  title: "KeyStone official implementation"
  url: "https://github.com/dywsjtu/keystone"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2605.08638"
  title: "Geometry Guided Self-Consistency for Physical AI"
  date: "2026-05"
  result: "A6000 LIBERO SmolVLA K16 50.4 to 57.2%, π0.5 K16 96.8 to 97.8%, SimplerEnv–WidowX GR00T N1.6 K4 50.0 to 63.3%."
  assumption: "Shared-context parallel sampling, Euclidean geometric consensus, global-medoid fallback for concentrated candidates and largest-cluster medoid otherwise."
  endpoint: "Closed-loop simulated manipulation success, per-round latency and peak GPU memory."
  open: "Matched Pi CPU head latency against solver depth, refinement and zero-noise sampling on a 12M distilled student under LIBERO-Plus L10 perturbations."
  passage: "Sections 3.2–3.4 and 4.1–4.3, Table 1."
  url: "https://arxiv.org/html/2605.08638v1"
```