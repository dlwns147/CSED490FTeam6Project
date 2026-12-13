The design has one real flaw: the registered precision cannot separate the likely true effect from the 15 pp threshold, so the run will probably land on a noise-decided row. I'm returning `ok_to_lock: false`. I read only the prereg and the p3 record, and grepped the charter and index. I did not open `related.md`, `frontier.md` or the code.

**Setup check**
- **Eligible units:** the 58 occupied task-by-family strata have 2 eligible development cells each, and the 105 evaluation cells exist. Coverage holds.
- **Equal-cost trade:** both arms use the same two-draw path, so cost is matched.
- **Arms differ:** 113 of 116 pairs show an executed gripper difference. The three pairs with no difference are ties by construction.
- **Discordances:** joint-only 10 versus product-only 5. All discordant failures are timeouts at the 522-step cap.
- **Cost and cycle:** the 105 cells need about 2.3–3.2 GPU-h, which fits the 4 h cycle. I raise no staging issue.
- **Charter 3b:** I found no discrepancy from the Suite v1 header I grepped.
- **Published numbers:** Yang et al.'s Table III row is a different setting (π0, standard LIBERO-Long, 10 steps). The prereg says no reproduction is claimed, so I accept that.

**Counterexamples (input → registered outcome → what it should be)**
1. **Pilot-like truth.** Suppose the true Δ is about 4–5 pp, as in the 116-pair development pilot (+4.3 pp, [−1.9, +10.8]).
   - Registered SE is about 4.9 pp (projected interval half-width about 9.6 pp). The interval is then about [−5, +14], and U sits at about 14–15 pp.
   - Registered outcome: "retire the 15 pp objection" if U < 0.15, otherwise "Inconclusive". Which one we get is a coin flip.
   - What it should be: a design where the true effect the pilot already estimates maps to one action. The decisive WIN and KILL rows are unreachable here, because WIN needs an observed Δ of about 25 pp and KILL needs U < 0.
2. **Thin precision margin.** The 14.13 pp maximum is 0.87 pp under the gate and rests on 15 discordant pairs.
   - An exact Poisson 95% interval on 15 events is about [8.4, 24.7]. The discordance SD scales as √rate, so the factor is about [0.75, 1.28]. 14.13 × 1.28 ≈ 18 pp.
   - Registered outcome: pass, proceed to review. It should be "precision unestablished".
   - The plug-in also sets variance to zero in 44 of 58 strata, which have two tied pairs. That is the opposite of conservative.
3. **Family heterogeneity.**
   - Development results by family: Light +18.75 pp (3 joint-only, 0 product-only, of 16 cells), Sensor Noise +10 pp, Camera −6 pp.
   - The pooled U < 0.15 action row retires the objection for the whole contract. A Light-only loss of 15 pp or more would be hidden.
   - The Breakdown is diagnostic only, with no action attached to it.
4. **Verdict path.** The Test is a task-cluster bootstrap with L and U, but the Scorer is only `score.py::score`. No locked analyzer or `results/verdict_record.json` is named as the verdict of record, so score.py rows cannot express the action table.

```review
ok_to_lock: false
issues:
  - {class: V, flip: "Eval outcome becomes a coin flip between 'retire 15pp objection' (U<0.15) and 'Inconclusive' (U>=0.15); WIN (needs observed ~25pp) and KILL (U<0) are unreachable at the pilot's effect", bound: "Pilot of 116 disjoint cells from the same panel: +4.3pp [-1.9,+10.8] already excludes 15pp; projected eval SE ~4.9pp (half-width ~9.6pp) so U ~ 0.045+0.096 = 0.14 at the pilot estimate, straddling 0.15; P3 replicate mean 5.35pp gives U~0.15", issue: "The 105-cell registered test re-measures a question the 116-pair development sample (+ P2's 30) has mostly answered, with wider SE than the pilot's own interval, and its likely outcome is decided by noise at the 15pp boundary. Neither registered outcome moves C-0059 relative to what the pilot shows.", closure: "Register a verdict that uses all disjoint pairs (dev P2+P3 plus eval) with task-cluster bootstrap, stratum-weighted to the evaluation n_tf mix; show projected U at the pilot estimate lies clearly below 0.15 (or state the action if not).", fix: "Pool dev and eval pairs in the one registered Test (existing data, same contract, disjoint cells) instead of eval alone; drop the separate 'Inconclusive' branch-dependence on a single 105-cell U.", severity: blocking}
  - {class: D, flip: "Precision gate 'pass' (14.13<15) becomes fail", bound: "15 discordant pairs; Poisson 95% factor on SD up to 1.28 gives ~18pp; 44/58 strata resampled with zero variance; margin 0.87pp", issue: "The single authorization gate is a plug-in on two pairs per stratum; zero-discordance strata are treated as zero-variance, so the projection is biased low and its own uncertainty exceeds the margin.", closure: "Recompute the projection with variance not plug-in on tied strata (e.g. pool discordance across strata within family or task, or beta-binomial shrinkage) and report the max with an interval over the discordance rate; gate on the upper plausible value.", fix: "", severity: blocking, probe: "Rerun analyze_p3 projection with discordance pooled over all 116 pairs (per-cell diff drawn from the pooled empirical distribution by task cluster) and with the Poisson-upper rate 24.7/116; report max."}
  - {class: D, flip: "Verdict of record: score.py rows cannot compute L/U cluster bootstrap and action row", bound: "Test and Actions use bootstrap L,U; Scorer names only score.py::score", issue: "No locked analyzer / verdict_record.json is named as the verdict of record.", closure: "Name the locked analyzer script and results/verdict_record.json in Scorer/Test.", fix: "", severity: blocking}
  - {class: V, flip: "Pooled 'retire the objection' becomes wrong for a family-specific loss", bound: "Dev Light Conditions +18.75pp (3 joint-only/0 product-only of 16); Sensor Noise +10pp; Camera -6pp; directions mixed in 4/7 families", issue: "Action rows read the pooled U only; a >=15pp loss concentrated in one family (e.g. Light) is retired for the whole contract, though compression candidates are deployed across perturbations.", closure: "Narrow the retire action to 'pooled over the registered family mix' or add one pre-named stratum (Light) with its own L bound.", fix: "Narrow claim wording of the retire/KILL rows to the pooled mix.", severity: minor}
```
