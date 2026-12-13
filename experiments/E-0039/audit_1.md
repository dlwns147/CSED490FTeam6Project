# Audit E-0039

## Recomputed verdict

**KILL — pass, with verification limitations.** The retained full-run outcomes support retiring the registered large scene-redistribution hypothesis for this encoder pair and panel.

The decisive observation is that **all three scenes with encoder disagreements in both pairs reversed direction**. None showed a repeated advantage for either encoder.

| Registered quantity | Recomputed value | Recorded 95% interval | Decision |
|---|---:|---:|---|
| V_hat, HEF minus float | −0.013946 | [−0.032585, 0.000023] | KILL |
| Task-cluster secondary | −0.013946 | [−0.028073, −0.000363] | Consistent |

The retained outcomes give

\[
\widehat V=\frac{-3}{210}
-\frac{5}{210}\frac{-3}{210}
=-0.01394558.
\]

The primary upper endpoint clears the 0.04 threshold by **0.039977**. The registered margin is outside the reported uncertainty. The negative estimate is sampling variation in a covariance estimator. The underlying variance cannot be negative.

The all-zero-product exception does not apply. Three products are negative.

I independently recomputed the point estimate and inspected both bootstrap intervals and their implementation. I did not execute the 20,000-draw bootstrap. `results/verdict_record.json` is absent, so I compared the reconstructed decision with `metrics.json` and `finalize.done`. Both agree.

### Independent uncertainty check

There is also a direct bound that supports the decision without relying on the negative bootstrap estimate.

For scene \(i\), let \(a_i=P(D=1)\) and \(b_i=P(D=-1)\). Under the registered independent, identically distributed pairs,

\[
V\leq E[(a_i-b_i)^2]\leq E[a_i^2+b_i^2].
\]

The last quantity is the probability of a repeated same-sign disagreement. With zero observed in 210 independent scenes, its one-sided 95% upper bound is

\[
1-0.05^{1/210}=0.01416.
\]

This calculation also applies to unequal scene probabilities by the arithmetic-geometric mean inequality. It independently clears 0.04, conditional on the registered independence assumptions. It is an audit cross-check, outside the registered decision rule.

## Per level and outputs

The following tables recompute the centered estimator separately within each level. H/F denotes HEF and float successes across both pairs. The two sum columns give the signed encoder differences in each pair. Flips count scenes whose outcome changed between pairs within each arm.

### Perturbation family

Each family contains 30 scenes and 60 executions per arm.

| Family | H/F successes | ΣD₁ | ΣD₂ | V_hat | H/F flips |
|---|---:|---:|---:|---:|---:|
| Background | 51/49 | 1 | 1 | −0.00111 | 3/1 |
| Camera | 45/45 | 3 | −3 | −0.02333 | 9/7 |
| Language | 51/49 | 3 | −1 | −0.03000 | 5/5 |
| Lighting | 59/59 | 0 | 0 | 0 | 1/1 |
| Object | 53/54 | 0 | −1 | 0 | 5/2 |
| Robot | 46/47 | −3 | 2 | 0.00667 | 6/5 |
| Sensor | 52/52 | 1 | −1 | −0.03222 | 2/6 |

### Base task

Each task contains 21 scenes and 42 executions per arm.

| Base task | H/F successes | ΣD₁ | ΣD₂ | V_hat | H/F flips |
|---|---:|---:|---:|---:|---:|
| Between plate and ramekin | 41/40 | 0 | 1 | 0 | 1/2 |
| From table center | 41/42 | 0 | −1 | 0 | 1/0 |
| Top drawer | 32/31 | 1 | 0 | 0 | 4/3 |
| Next to cookie box | 40/40 | 1 | −1 | 0.00227 | 0/2 |
| Next to plate | 32/34 | 0 | −2 | 0 | 2/4 |
| Next to ramekin | 38/36 | 3 | −1 | −0.04082 | 2/4 |
| On cookie box | 33/35 | −1 | −1 | −0.04989 | 7/3 |
| On ramekin | 29/26 | 1 | 2 | −0.00454 | 7/4 |
| On stove | 39/40 | −1 | 0 | 0 | 1/2 |
| On wooden cabinet | 32/31 | 1 | 0 | −0.04762 | 6/3 |

No level has a point estimate above 0.04. The three negative products occur in different families and tasks. The panel decision therefore has no single family carrying the entire effect.

**Individual-level exclusion remains unresolved.** The independent zero-repeat upper bounds are approximately 0.0950 per family and 0.1329 per task. The registered panel KILL does not establish a separate KILL in each subgroup. No subgroup bootstrap intervals were retained in the supplied results.

### Aggregate reconciliation

| Quantity | Recomputed |
|---|---:|
| HEF pair 1 | 181/210 |
| Float pair 1 | 176/210 |
| HEF pair 2 | 176/210 |
| Float pair 2 | 179/210 |
| HEF overall | 357/420 = 85.00% |
| Float overall | 355/420 = 84.52% |
| HEF minus float | +0.476 percentage points |
| Within-HEF flips | 31/210 = 14.76% |
| Within-float flips | 27/210 = 12.86% |
| Both differences nonzero | 3/210 = 1.43% |
| Both nonzero, same sign | 0/210 |
| Cap terminations, HEF/float | 63/65 |

These reconcile with `metrics.json`. The overall advantage changes sign between pairs, from +2.38 to −1.43 percentage points.

### Recorded behavior

All three repeated-disagreement scenes are identifiable in `per_unit.jsonl` and the retained execution outputs. A step count of 282 below denotes a capped failure.

| Scene | Pair 1 H/F steps | Pair 2 H/F steps | D₁, D₂ |
|---|---:|---:|---:|
| `Camer_t706_i9` | 282/153 | 114/282 | −1, +1 |
| `Langu_t1041_i20` | 99/282 | 282/147 | +1, −1 |
| `Senso_t1701_i38` | 182/282 | 282/185 | +1, −1 |

- **Camera.** First close occurs at tick 41 for both arms in pair 1 and 39 in pair 2. The lift times differ substantially, 45 versus 79 and 83 versus 50. The capped executions end with gripper commands −0.80 and −0.98.
- **Language.** Pair 1 closes at 52/53 and lifts at 66/57. Pair 2 closes at 53/53 and lifts at 58/103. Both successes finish with positive gripper commands near 1.0.
- **Sensor.** The successful executions finish with negative gripper commands, −0.99 and −1.04. The failures also finish near −0.99. Final gripper command alone cannot distinguish placement success here.

All six capped executions in these scenes recorded a lift. The observed disagreement therefore extends beyond initial grasp acquisition.

An independent example, `Robot_t270_i16`, has HEF successes at 77 and 75 steps, while float succeeds at 106 and caps at 282. This produces one disagreement and contributes zero to the uncentered cross-pair product.

The retained summaries do not expose the full per-decision action arrays or first divergent action for these cases. I could not independently reconstruct those events or certify the final placement geometry against the simulator predicate. This policy emits continuous actions, so language-token probabilities and classification logits are inapplicable.

## Validity

| Gate | Status | Evidence and limitation |
|---|---|---|
| Coverage | PASS | Full-run records contain 840 executions and 630 per-unit rows. Panel summary records 210 unique scenes, 190 variant tasks, 840 unique expected keys and balanced family/task counts. |
| Production scorer | PASS | `collect39.py` reads environment `ok`, constructs paired outcomes and invokes `score39.score(check_dispatch=True)`. The centered estimator and strict threshold comparisons match the preregistration. |
| Reference scorer | PASS | `scripts/score.py` excludes predictions without a `win` or `kill` role. The registered custom decision is necessary. `score_py.json` has no checks or problems. |
| Fit/evaluation leakage | PASS within available evidence | No fitting occurs in this experiment. The panel excludes prior evaluation inits 0 and 40. The original 1,536 calibration frames were unavailable for independent overlap checking. |
| Matched baseline | PASS | Same `t2_ours_para_t` head, fixed two-tick dispatch, E8, NFE4, shared client/reset seeds within pair. The job entries for all three repeated-disagreement scenes confirm matched seeds and distinct pairs. |
| Registered rival | PASS | Centering removes a common shift. The retained fixtures include homogeneous noise, constant shift, diffuse and concentrated effects. The constant-shift fixture produced no wins in 200 panels. |
| Dispatch | PASS in recorded scorer | Zero reported faults. `score39.py` checks nonempty DECL lists, request + 2 and common-prefix agreement before scoring. I could not independently certify every raw tick list. |
| Job exits and stamps | FAIL verification | All five job IDs have terminal records. The second probe's START/EXIT stamps match. The initial probe and smoke failures lack independent failure logs. The successful smoke and full launch logs are unavailable for stamp comparison. |
| Preregistration lock | PASS | Independently computed SHA-256 `86433fcd9bc77b9be755c78b8bae11dbbf34d8c530e7f7d6030515601a56cb68` matches the lock. |
| Frozen panel | PASS | Independently computed panel hash begins `6b5f1932763a6f57`, as registered. |
| Target runtime | FAIL verification | Board scripts select the Pi HEF server or Pi ONNX Runtime CPU, and the execution records identify the encoder. Full-run board manifests and server logs are absent, preventing independent hardware attribution for every row. |
| Smoke and sanity | PASS | Four matched smoke pairs have identical common-prefix schedules. Planted dispatch faults and missing keys suppress the verdict. Full job revision matches the smoke's declared `20b7af09e31e445d`. |
| Smoke reference equivalence | PASS for endpoint | Four of four success flags match. One HEF execution differs by one step. Exact trajectory repeatability remains unverified. |
| Budget | PASS on recorded timestamps | Full elapsed time is 6,917 s, approximately 1.92 board-hours and 3.84 GPU-hours with two GPUs. Both meet the registered full-run limits. |
| Figures | PASS | No result figures supplied for numerical comparison. |
| Citations | PARTIAL | Benchmark title verified. The internal E-0038 evidence and scout dispositions cannot be independently checked from this bundle. |

### Code review

The decisive arithmetic in `score39.py:6–26,46–70` correctly implements the registered statistic, stratification, recentering and decision thresholds. Missing or duplicate expected outcomes and dispatch faults prevent scoring.

Two implementation details affect interpretation.

- `collect39.py:38–40` subtracts the panel-wide centering constant from every per-unit product. Consequently, averaging those exported values within a subgroup gives an incorrect subgroup estimator. The tables above use locally recomputed centering, as implemented by `score39.py:71–76`.
- `board_chain39.sh` searches a combined local and remote manifest for the expected HEF hash. A matching local artifact can satisfy that check even if the remote artifact differs. The supplied records do not establish an actual mismatch.

The fixture results also limit claims about interval calibration. The diffuse \(V=0.08\) fixture records 91.5% stratified coverage, below nominal 95%. The independent same-sign bound above supports the present KILL despite that limitation.

## Against published work

The preregistration contains no published reproduction row or tolerance for this statistic. Its comparison is an internal paired deployment experiment.

The actual configured arms are the compiled `x4dn3.hef` encoder and its `x4dn3_raw.onnx` float predecessor, feeding the same Pi policy head under fixed dispatch.

| Reference | Published | E-0039 | Difference and uncertainty | Status |
|---|---|---|---|---|
| [NPU Offloading of a Frozen Visual Encoder for Robot Policy Training](https://arxiv.org/abs/2608.15002) | 91.44–92.89% NPU conditions vs 93.33% GPU | 85.00% HEF vs 84.52% float | No matched estimand | Not comparable |
| *Same Policy, Different Artifacts*, as listed in `related.md` | Reported 96.6% vs 21.4%, unverified | 85.00% vs 84.52% | No matched estimand | Not comparable |

The first paper varies training-time offloading of an AR-Actor encoder on Mobilint Aries2. E-0039 varies inference-time encoders on an already trained policy. The second record concerns calibration-state changes on FetchReach according to `related.md`. I could not independently locate its primary publication.

I verified the benchmark title [LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models](https://arxiv.org/abs/2510.13626). It does not supply a matched reproduction target for this paired variance statistic.

## Findings

### Nonblocking V — subgroup and corrective-data scope

The panel result supports a narrow retirement decision. It cannot establish that each perturbation family has negligible redistribution or that float-mined failures are interchangeable with HEF-mined failures.

The zero-repeat family upper bound is approximately 0.095, above the registered 0.04 threshold. Robot scenes also show a positive point estimate despite the negative panel estimate.

**Smallest correction:** retain the KILL at the registered panel scope. Leave family-specific exclusion, calibration persistence and corrective-data equivalence open.

## What I could not check

- Exact bootstrap quantiles by independent execution, which the audit instructions prohibit.
- Gate-by-gate comparison with the absent `verdict_record.json`.
- Independent verification of all raw dispatch schedules, actual board artifact hashes and successful smoke/full launch stamps.
- First divergent action, complete action chunks and independent simulator placement-predicate replay.
- Original calibration-frame overlap and the unlocated workshop publication.

The full-run outcome evidence is present. These limitations constrain independent provenance and behavioral verification but do not supply evidence that reverses the reconstructed statistical decision.

```audit
pass: true
verdict: kill
interval: "V_hat=-0.01394558; recorded stratified 95% CI [-0.03258503, 0.00002268], inspected; independently derived one-sided 95% upper bound 0.01416 under independent matched pairs"
full_run_verified: true
scope: "C-0055 is refuted at V>0.04 for the fixed 210-scene LIBERO-Plus Spatial panel, configured x4dn3 HEF versus raw ONNX, t2_ours_para_t, NFE4, E8, fixed two-tick dispatch and success by step 282. Hardware provenance is only partially independently verified. Calibration persistence, family-specific exclusion and corrective-data equivalence remain open."
published:
  - {ref: "Yun et al., NPU Offloading of a Frozen Visual Encoder for Robot Policy Training, arXiv:2608.15002", published: "91.44-92.89% NPU vs 93.33% GPU", ours: "85.00% HEF vs 84.52% float", diff: "undefined, no matched estimand", status: "not comparable", note: "Training-time Aries2 offloading, different policy and task."}
  - {ref: "Same Policy, Different Artifacts, NeurIPS2026-WS-170031 as listed in related.md", published: "96.6% vs 21.4%, unverified", ours: "85.00% vs 84.52%", diff: "undefined, no matched estimand", status: "not comparable", note: "Primary publication unverified. FetchReach calibration intervention differs from the registered encoder comparison."}
blocking: []
nonblocking:
  - {class: V, flip: "kill -> kill, panel scope only", bound: "Zero same-sign repeats gives a one-sided 95% upper bound of 0.01416 overall, 0.0950 per family and 0.1329 per task.", finding: "The panel excludes large persistent redistribution under the registered assumptions, while subgroup exclusion and corrective-data interchangeability remain unresolved.", fix: "Record the retirement only for the fixed panel and configuration. Leave subgroup, calibration and corrective-data claims open."}
```