# Independent audit of E-0027

## Recomputed verdict

**HOLD on both claims.** The evaluated π0.5 checkpoint failed by majority vote on **3 of 8 verified BCall board failures**. That result meets neither the promotion nor the refutation rule. Nominal-start failures exceeded the 30% prediction but fell short of the 40% decision threshold. The student nominal-start panel needed to test correlated pose sensitivity was unavailable.

| Registered decision row | Recomputed value | 95% task-cluster interval | Gate |
|---|---:|---:|---|
| Perturbed teacher failure on g339 board failures | 3/8 = 37.50% | 25.00–50.00% | Promotion requires >50% with lower bound >30%. Refutation requires <30% with upper bound <50%. Both fail, including the strict upper-bound test. |
| Teacher–student pose-penalty correlation | Unscorable | Unavailable | The T01 BCall nominal outcomes are missing. The required \(r>0.4\) cannot be tested. |
| Nominal teacher failure | 11/28 = 39.29% | 14.29–57.89% | Above the 30% difficulty prediction, below the >40% decision threshold, and above the <30% required for inheritance. Both thresholds lie inside the interval. |
| Float BCall timing cross-check, g338 | 3/9 = 33.33% | 25.00–50.00% | Same three overlapping failures as g339. This secondary row does not decide the verdict. |

I recomputed the point estimates from the retained units and independently enumerated whole-task bootstrap resamples. The two overlap intervals agree with `metrics.json`. Its 10,000-resample nominal interval is **15.00–58.06%**, slightly different from the exact bootstrap percentiles above. The 0.71 percentage-point margin under the difficulty threshold is well inside either interval. The locked predictions have no `win` or `kill` roles, so the reference scorer has no deciding rows. The hold follows from the registered prose rule. No `results/verdict_record.json` was supplied for a gate-by-gate comparison.

## Per level and outputs

Each entry counts majority-failure cells over eligible cells. The overlap interval draws its information from just three base tasks.

| Bowl location in the instruction | Nominal failure | Perturbed overlap, g339 | Perturbed overlap, g338 |
|---|---:|---:|---:|
| Between plate and ramekin | 0/1 | — | — |
| Next to ramekin | 3/5 | 1/2 | 1/3 |
| On cookie box | 0/2 | — | — |
| In top drawer | 5/7 | 1/4 | 1/4 |
| Next to cookie box | 2/5 | — | — |
| On stove | 0/2 | — | — |
| Next to plate | 1/6 | 1/2 | 1/2 |

- **By cell and board outcome.** The three overlapping failures were 297, 412 and 562. The teacher succeeded on board failures 312, 407, 411, 417 and 556. It also failed on two board successes, 415 and 551. Nominal majority failures were 297, 303, 312, 407, 412, 415, 417, 423, 479, 481 and 551. That gives 5/8 on board failures and 6/20 on board successes. At the individual-draw level, perturbed teacher success was 18/24 and 53/60 in those respective groups.
- **By start and noise draw.** Perturbed success was 71/84, with 24, 24 and 23 successes across the three draws. Nominal success was 54/84, with 18, 19 and 17. At cell 407 all three perturbed runs succeeded in 120–122 actions. All three nominal runs lifted the bowl but reached 280 actions without success. At 562 the majority flipped the other way, from one perturbed success to two nominal successes. Restoring the nominal pose did not consistently rescue the teacher.
- **By failure stage.** The teacher had 6 pre-lift and 7 post-lift failures under perturbation, versus 11 and 19 from nominal starts. BCall had 1 pre-lift and 7 post-lift failures on g339, versus 1 and 8 on g338. Cell 479 illustrates a different nominal failure from 407: all three nominal runs failed before lift. The retained signals include action counts, lift times, success times and minimum distances. There is no retained probability or logit for task success.

## Validity

| Gate | Result |
|---|---|
| Full-run coverage | **Pass for the registered exclusion rule.** All 180 rollouts exist, covering 30 cells × two starts × three draws. Of these, 168 rollouts form 28 verified pairs, above the minimum of 20. |
| Matched resets | **Pass on the 28 included cells.** Cells 431 and 432 failed the target-start and nonrobot-state checks. Their raw body-state digests differ across starts even though lighting digests match. Both were excluded as registered. |
| Production scorer and aggregates | **Pass for the two scorable rows.** The production finalizer takes a three-draw majority per cell, joins the archived board outcomes and clusters by base instruction. The retained outcomes, per-unit counts and aggregate point estimates agree. No result figure was supplied. |
| Fit/evaluation leakage | **Pass for this evaluation.** It fits no model or threshold on these outcomes. The training records needed to check whether distillation labels covered these states were unavailable. |
| Baseline and rival | **Pass for overlap and nominal teacher difficulty. Fail for the paired student comparison.** The teacher ran fresh simulated rollouts with five actions per decision and zero delay. Both archived BCall conditions used eight actions and two-step delay. T01’s absence activates the registered correlation deferral. |
| Smoke, sanity and code identity | **Pass on recorded production-path checks.** The full launch revision `e3719f4a432d` matches the smoke manifest prefix. The planted five-cell join, permutation and signed-correlation tests passed. The server order test reported zero action-chunk difference. One of six cell-412 smoke outcomes changed on rerun, preserving its majority. Full-run nominal success cleared the 50% harness warning by both draw and cell majority. |
| Distillation-source identity | **Fail to verify.** The smoke record identifies the evaluated weights by SHA-256 and download revision. No distillation configuration or training log supplies a source hash to match against them. |
| Job exits and budget | **Fail for complete ledger reconciliation.** Both full logs carry START and EXIT 0, covering 4.84 GPU-hours combined and 2.52 hours elapsed, within budget. Their ledger entries stop at submission. The smoke7 logs also have exits without corresponding ledger end events, and several superseded smoke runs lack independently checkable stamps. |
| Preregistration lock | **Pass.** The computed SHA-256 matches `prereg.lock`: `2405203d2effa45d99d352354ec4d26dafab4807bddd983304bebfcac8920851`. |
| Citations and published comparison | **Pass for the benchmark and model titles.** The prereg has no published-reference row or reproduction tolerance. Its 89.5% figure is an internal 210-cell charter aggregate. Here nominal success was 64.29% per draw or 60.71% by cell majority. Neither supplies a matched reproduction difference. [LIBERO-Plus paper](https://arxiv.org/abs/2510.13626) · [π0.5 paper](https://arxiv.org/abs/2504.16054) |

The closest published row in `related.md` is Libra-VLA’s reproduced π0.5* Robot result, **41.7%** in its supervised-fine-tuning block. This experiment loaded `lerobot/pi05_libero_finetuned` and obtained **84.52%** perturbed success per draw on the 28 verified Spatial cells. The arithmetic difference is **+42.82 percentage points**. A reproduction interval is unavailable because checkpoint training and evaluation populations differ. The study therefore leaves performance under the published protocol open. [Libra-VLA authors’ benchmark table](https://libra-vla.github.io/)

```audit
pass: true
verdict: hold
interval: "Exact task-cluster bootstrap 95% intervals: g339 overlap 37.50% [25.00%, 50.00%], nominal failure 39.29% [14.29%, 57.89%], g338 overlap 33.33% [25.00%, 50.00%]. Correlation unavailable."
full_run_verified: true
scope: "Behavior of the evaluated LIBERO-finetuned π0.5 checkpoint on 28 verified Spatial Robot-init cells, including 8 g339 board failures, at five actions per decision and zero delay. Neither inherited pose sensitivity nor shared scene difficulty meets its registered decision rule."
published:
  - {ref: "Libra-VLA, LIBERO-Plus supervised fine-tuning, π0.5* Robot", published: "41.7%", ours: "84.52% perturbed rollout success", diff: "+42.82 pp arithmetic difference; matched uncertainty unavailable", status: "not comparable", note: "Different checkpoint training and Robot-axis population. No published reproduction target or tolerance was registered."}
blocking: []
nonblocking:
  - {class: V, flip: "hold -> hold", bound: "Both excluded cells were board failures and failed all six teacher draws each. Including their observed outcomes would give 5/10 overlap and 13/30 nominal failures (43.33%), crossing the 40% difficulty threshold.", finding: "The difficulty decision is sensitive to extending the denominator to all 30 cells. The two extra nominal starts change nonrobot scene state.", fix: "Keep the registered exclusions and attach the 28-cell and 8-board-failure denominators to the claim."}
  - {class: V, flip: "hold -> hold", bound: "One evaluated checkpoint has a recorded hash; zero distillation-source hashes were available for comparison.", finding: "The behavioral overlap is attributable to the evaluated checkpoint. Its identity with the model that generated BCall's labels remains unverified.", fix: "Name the evaluated checkpoint when recording the overlap and leave label provenance open."}
```