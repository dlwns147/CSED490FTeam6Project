# Audit E-0029

## Recomputed verdict

**Promote for the registered board comparison.** The paraphrase-trained head succeeded on 187/210 cells (89.05%) and the retained g339 BCall head on 172/210 (81.90%). Across the paired cells, 20 changed from failure to success and five from success to failure. The equal-family gain was **7.14 percentage points**.

| Registered gate | Recomputed result | Decision |
|---|---:|---|
| Deployable if the lower bound exceeds −5 points | Lower bound +2.86 points, clearing the margin by 7.86 | Pass |
| No non-Language family loses four or more cells net | Worst was Background at −1 cell, three cells clear of the veto | Pass |
| Improved if the lower bound exceeds zero | Lower bound +2.86 points | Pass |

I recomputed the paired bootstrap distribution from each family's counts of wins, ties and losses, then combined the seven distributions with equal weight. Its central 95% interval is **[+2.86, +11.43] points**. The retained 20,000-draw calculation reports **[+2.86, +11.90]**. The upper endpoints differ by one cell out of 210. The decision uses the lower endpoint, which agrees. I inspected the seed and draw logic without replaying the random draws. `metrics.json` agrees on the counts, point estimate and both decisions. No `verdict_record.json` or figure was supplied.

## Per level and outputs

Each family has 30 paired cells. Intervals below are independently recomputed central 95% paired bootstrap intervals in **net cells**. The failure columns give counts before and after lift, respectively.

| Family | New / BCall successes | New-only / BCall-only | Net cells [95% interval] | New failures before / after | BCall failures before / after |
|---|---:|---:|---:|---:|---:|
| Background | 24 / 25 | 0 / 1 | −1 [−3, 0] | 3 / 3 | 1 / 4 |
| Camera | 27 / 25 | 3 / 1 | +2 [−2, +6] | 0 / 3 | 0 / 5 |
| Language | 29 / 22 | 7 / 0 | +7 [+3, +12] | 0 / 1 | 2 / 6 |
| Lighting | 30 / 29 | 1 / 0 | +1 [0, +3] | 0 / 0 | 0 / 1 |
| Object | 28 / 26 | 3 / 1 | +2 [−2, +6] | 1 / 1 | 0 / 4 |
| Robot | 21 / 20 | 3 / 2 | +1 [−3, +5] | 3 / 6 | 2 / 8 |
| Sensor | 28 / 25 | 3 / 0 | +3 [0, +7] | 1 / 1 | 0 / 5 |

Language accounts for seven of the 15 net gains and is the only family whose interval excludes zero. The six other families together gained eight cells out of 180. Robot remained the hardest family for both heads. Across all families, failures after lift fell from 33 to 15 while failures before lift rose from five to eight.

Three task records illustrate what the success flag measures:

- On Language t1033, the instruction asked the policy to arrange the bowl next to the ramekin on the plate. The new head lifted at step 65 and succeeded at 110. The g378 BCall run exhausted 280 actions without a lift.
- On Language t1349, both heads lifted, at steps 41 and 38 for new and g339 BCall respectively. Both exhausted 280 actions and failed. This was the same single treatment failure in g378 and g379.
- On Background t167, the new head lifted at step 57 and failed after 280 actions. BCall lifted at 56 and succeeded at 90. That reversal accounts for the entire Background loss.

The contemporary g378 Language comparison was **29/30 versus 23/30**, six new-only successes and zero BCall-only successes. The treatment reproduced E-0019's 29/30 on the same task IDs, including the same failure. This supports repeatability on those instructions. It cannot establish transfer to previously unseen instruction forms.

The scorer pools the fourth `pi_ms` value across policy calls. The reported median/p95 was **76.39/88.01 ms** for the new head over 3,418 calls and **78.77/123.38 ms** for BCall over 3,752. I inspected these summaries and raw timing examples. I did not independently recompute the timing percentiles or family-specific latency. The records provide actions, episode lengths, lift times and completion flags. I found no logits or probabilities supporting an interpretation about confidence or language grounding.

## Validity

- **PASS — Full-run coverage.** The per-unit file has 210 distinct paired IDs, 30 in each of the seven families. Episode records support both arms. The contemporary Language check has 30 cells per arm.
- **PASS — Scoring path for the registered decision.** The experiment scorer takes the single rollout's `ok`, pairs by family, task and seed, resamples within family, and applies the non-Language veto to observed net counts. The generic reference scorer cannot express this compound prose rule. The retained failures after lift confirm that lift alone did not earn success. The simulator's underlying completion-predicate implementation was unavailable.
- **UNVERIFIED — Fit/evaluation separation.** No training-unit or training-instruction inventory was supplied for the E-0019 head. The 30 Language evaluation IDs demonstrably recur across g378 and g379. Overlap with fitting data could not be tested.
- **PASS — Registered baseline and rival.** The scorer selects g379 `pt` against g339 `pibcallSp`, and g378 `pt` against `bc` for the Language check. Sampled records name `t2_ours_para_t_pi_full.pt` and `t2_ours_dagger3bcall_q39_pi_full.pt`. The retained g378 `pc` head, which achieved 21/30, does not enter either verdict gate.
- **PASS on sampled configuration — Board comparison.** The manifests identify matching local and Pi checkpoint hashes. Sampled episode arguments agree on LIBERO Spatial, seed 5000, init 0, E8, asynchronous execution, NFE4 and automatic delay. Paired instruction strings agree in the checked Robot example. The packet lacks the deployed `g339_names.json` contents or digest needed to verify text-table identity end to end.
- **FAIL verification — Job exits.** The December 12 launch has a corresponding `rc: 0` completion record, but its named driver log and done file were not supplied for a stamp check. The December 2 ledger separately reports `rc: 0` for a wrapper whose retained log shows failed output creation. That earlier return code cannot authenticate the completed run. The full episode records independently establish coverage.
- **PASS — Preregistration lock.** The SHA-256 of the supplied preregistration is `3bf888e5ea8f6d2bd2fe3a497e3d42436bc318170fa43735ec6dcaaed51e739a`, matching `prereg.lock`.
- **UNVERIFIED — Sanity and smoke.** The packet contains neither the named smoke directory nor a sanity-test record. Equivalence between smoked and full-run code could not be checked.
- **PASS — Aggregate decision.** The retained family counts, discordances and failure splits agree with the paired rows. I found no scoring discrepancy that moves a registered gate. The missing verdict record prevents a separate comparison against that artifact.
- **PASS — Citation and publication scope.** The preregistration names internal runs and has no *Published reference numbers* section or external reproduction tolerance. I verified the benchmark paper and its official repository. Its OpenVLA-OFT result of 69.6% is a different model and benchmark-wide evaluation. E-0029's 89.05% on 210 Spatial cells supplies no matched reproduction difference or uncertainty. The other literature-map entries are not registered comparison arms. [LIBERO-Plus paper](https://arxiv.org/abs/2510.13626) · [Official benchmark repository](https://github.com/sylvestf/LIBERO-plus)

## Finding

**V — The comparator's identity matters when recording the gain.** The charter quotes Q-Pi39 BCall at **84.8% on 210 cells**, consistent with 178 successes. The retained g339 baseline has **172**. Substituting the charter count would reduce the point gain from 7.14 to 4.29 points, and the paired interval for that substitution cannot be recovered from a total. The preregistration explicitly selects g339, so its verdict stands. Record the comparator as **retained g339 BCall, 172/210**. A claim against the charter's 84.8% result requires the corresponding cell-level outcomes.

```audit
pass: true
verdict: promote
interval: "Equal-family paired gain +7.14 pp. Exact empirical stratified-bootstrap 95% interval [+2.86, +11.43] pp. Retained seeded 20,000-draw interval [+2.86, +11.90] pp."
full_run_verified: true
scope: "On the 210 registered LIBERO-Plus Spatial cells, init 0 and seed 5000, the E-0019 paraphrase-trained board head improved success over retained g339 BCall (187 vs 172) and met the observed per-family loss limit. Language was the only individually resolved gain."
published: []
blocking: []
nonblocking:
  - class: V
    flip: "promote -> promote for the retained g339 comparison"
    bound: "The charter's rounded 84.8% implies 178/210, six above retained g339. Substitution changes +7.14 pp to +4.29 pp with unknown paired uncertainty."
    finding: "The verified gain cannot be attributed to the charter's 84.8% baseline from the supplied pairs."
    fix: "Identify g339 BCall as 172/210 wherever the gain is recorded. Reconcile paired outcomes before extending the claim to the charter baseline."
```