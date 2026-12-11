# Independent audit of E-0024

## Recomputed verdict

**HOLD.** The frozen BCall Spatial policy placed the bowl in **60 of 84 matched draws from each starting pose**. Eight draws succeeded only from nominal and eight only from perturbed. The paired difference was **0.00 percentage points**, with a recorded base-task-clustered 95% interval of **[−10.26, +8.70] pp**. Only cell 303 produced a nominal-only rescue in at least two of three draws. [Full-run rollouts](./experiments/E-0024/results/rollouts/) · [Recorded metrics](./experiments/E-0024/results/metrics.json)

| Registered claim | Recomputed result | Decision under the locked rule |
|---|---|---|
| C-0027, material pose penalty | 0.00 pp, 95% interval [−10.26, +8.70] | The point estimate misses +10 pp, the lower bound crosses zero, and repeatable rescues occur on only one base task. Preserve the original observation. |
| C-0037, opening-command contribution | Screen reports 0 tasks. The registered count is bounded by 0–1 on this panel. | The rule requires at least two tasks. Only one passes the rescue prerequisite, and its command reference was never qualified. No mechanism interval is estimable. |
| C-0038, posture-dependent contribution | Screen reports 0 tasks. The same 0–1 bound applies. | The rescue prerequisite alone rules out multi-task support. The successful nominal calibration trace also fails the tracking check. No mechanism interval is estimable. |
| C-0040, shared base-task difficulty | 0.00 pp, 95% interval [−10.26, +8.70]. Discordance in each direction was 8/84. | The interval extends 0.26 pp beyond the equivalence band. The required reduction in the original family gap under common task weights was also unverified. |
| Later-phase placement loss | Cell 303 had two repeatable nominal rescues. Both perturbed failures registered a lift-time signal and reached the cutoff. | The lift-time trigger is a 5 mm rise. It cannot establish comparable intended lifts or locate the loss at carry, release, or cutoff. |

I recomputed the placement point, directional counts, task and seed differences, and the mechanism-count upper bound from retained rollout outcomes. I inspected the recorded interval and its implementation, which resamples seven base tasks and keeps their constituent cells together. I did not independently regenerate its endpoints or verify every serialized per-unit row. The preregistration has no `role: win` or `role: kill` rows, the reference scorer recorded `checks: []`, and the supplied results contain no `verdict_record.json`. The verdict above applies the locked prose gates. [Preregistration](./experiments/E-0024/prereg.md) · [Reference scorer output](./experiments/E-0024/results/score.out)

## Per level and outputs

| Bowl starting location | Matched draws | Nominal placements | Perturbed placements | Nominal only | Perturbed only | Difference, pp |
|---|---:|---:|---:|---:|---:|---:|
| Between plate and ramekin | 3 | 3 | 3 | 0 | 0 | 0.0 |
| Next to ramekin | 15 | 10 | 8 | 3 | 1 | +13.3 |
| On cookie box | 6 | 6 | 6 | 0 | 0 | 0.0 |
| In top drawer | 21 | 6 | 8 | 2 | 4 | −9.5 |
| Next to cookie box | 15 | 15 | 15 | 0 | 0 | 0.0 |
| On stove | 6 | 4 | 6 | 0 | 2 | −33.3 |
| Next to plate | 18 | 16 | 14 | 3 | 1 | +11.1 |
| **All** | **84** | **60** | **60** | **8** | **8** | **0.0** |

The two positive task differences came from different rescue patterns. Next to the ramekin, cell 303 supplied two nominal-only placements. Next to the plate, three cells each supplied one. In the opposite direction, cells 412, 415 and 525 each supplied two perturbed-only placements. Across the three noise seeds, the net nominal advantage was respectively **+1, +1 and −2 placements per 28 pairs**. The seven base tasks are the clusters, so the registered interval cannot estimate uncertainty *within* a single base task.

At cell level, nominal minus perturbed was **+2/3** at 303, **+1/3** at 397, 411, 551 and 557, **−2/3** at 412, 415 and 525, and zero at the other 20 eligible cells. Two of those zeroes hide a reversal across seeds: 297 and 562 each had one rescue in each direction. Both mechanism screens reported zero for every base task. Six tasks had no repeatable nominal rescue, and the ramekin task had one candidate with an unqualified reference.

The traces show why a zero placement difference cannot identify a failure phase. All six episodes at cell 312 ended at step 282 with no lift-time trigger. At cell 303, perturbed draws 0 and 1 triggered at steps 96 and 99 and failed at 282, while their nominal partners placed at steps 193 and 183. On successful nominal cell 270 draw 0, the scorer labeled the opening `execution_limited` despite zero clipping, no opening robot contact, a minimum joint margin of 0.675 rad, and eventual placement at step 81. It compared 383 mm of summed command displacement with 82 mm of realized motion. That label alone cannot establish a posture constraint. [Rollout outputs](./experiments/E-0024/results/outputs.jsonl) · [Motion scorer](./experiments/E-0024/code/score.py)

## Validity

- **PASS — coverage.** All 30 cells had both arms and three draws, for 180 full-run episodes. The recorded eligibility screen excluded cells 431 and 432, leaving 84 episodes per arm across 28 cells. I verified the rollout outcomes and used the recorded eligibility decisions.
- **PASS — production placement scorer.** The evaluator reads environment success, and finalization pairs arms within cell and draw before averaging. The raw outcomes reproduce the reported 52 joint successes, 16 joint failures and eight discordances each way. [Evaluator](./experiments/E-0024/code/rt_eval_e24.py:1056) · [Finalizer](./experiments/E-0024/code/finalize.py:101)
- **PASS — fit/evaluation separation for the pose contrast.** Both arms use the same frozen checkpoint. There is no fitting step in the panel. Checkpoint training-set overlap with benchmark scenes was unverified, which limits claims about unseen tasks.
- **PASS — matched baseline.** The arms use `t2_ours_dagger3bcall.pt`, Spatial, four flow evaluations, eight-action execution, asynchronous two-step delay, reset seed 5000, initial-state index 0 and matched policy-noise seeds 0–2. The nominal intervention substitutes the canonical arm joints and calls simulator forward with zero settling steps. The measured contrast therefore starts immediately after reset. [Panel configuration](./experiments/E-0024/code/run_panel.py:26) · [Reset implementation](./experiments/E-0024/code/rt_eval_e24.py:482)
- **FAIL — registered rivals.** The command and posture readouts lack a qualified waypoint and tracking tolerance. The shared-difficulty account lacks a verified original board/simulation task-standardized gap. These omissions leave the rival explanations unresolved.
- **PASS — placement sanity and replay.** The planted unequal-cluster example returned the expected +50.00 pp. The smoke replay matched observation hashes through the observation after execution eight, with zero differences in commands, controller goals and realized poses. [Placement tests](./experiments/E-0024/results/smoke/test_finalize.out) · [Replay checks](./experiments/E-0024/results/smoke/smoke_check.out)
- **FAIL — mechanism sanity.** The planted motion tests passed, but normal tracking was unverified on the successful nominal trace. I also could not verify the registered manually labeled lift examples or duplicated-failing-task screen.
- **PASS — smoked execution path.** Smoke and full launch use the same panel runner and evaluator, and the revised finalizer was exercised on real smoke rollouts. I verified the shared entry points. The exact remote executable and checkpoint hashes at full-run time were not independently attested.
- **FAIL — every job reconciled.** The full panel log records `START 1797024472` and `EXIT 0 1797030134`, consistent with `panel.done.0`. The final smoke log also records exit zero. I could not match every historical launch to both stamps or a scheduler record. The two older failed smoke logs do corroborate their recorded file-write failures. [Panel log](./experiments/E-0024/results/logs/E-0024-panel-gs09.log) · [Historical job register](./experiments/E-0024/results/jobs.jsonl)
- **PASS — preregistration lock.** The independently computed SHA-256 was `3a3e43a8621d81f4a4f309aff425fc6b0a63565516a93a85ed6a55dbb44c853a`, exactly matching the lock.
- **PASS — aggregate and figures.** The independently tallied placement outcomes agree with `metrics.json` overall and by base task. The supplied results contain no figure to reconcile.
- **FAIL — original-panel provenance.** The preregistration cites the internal `context/selection_line_queue.md`, which was absent from the audit packet. The implemented baseline configuration is verifiable from code. Its match to the cited original panel remains unverified.

## Published comparisons

The locked preregistration contains no published reference-number row or reproduction tolerance. Two relevant comparisons in `related.md` clarify the scope.

| Published reference | Published value | E-0024 value | Difference, uncertainty and status |
|---|---|---|---|
| LIBERO-Plus, OpenVLA-OFT | 31.9% Robot, 69.6% overall | BCall perturbed, 60/84 = 71.4% | **Not comparable.** Different checkpoint, task coverage and weighting. A reproduction difference and interval are undefined. [Official benchmark](https://github.com/sylvestf/LIBERO-plus) |
| *Restoring the Right Stream*, G-PSMR confirmation | 26.3% to 32.2%, paired gain +5.8 pp [3.2, 8.5] | BCall physical-start contrast, 0.00 pp [−10.26, +8.70] | **Not comparable.** The publication changes the proprioceptive input of frozen OpenVLA-OFT on 600 gate-active instances. E-0024 changes the simulated arm pose. The effect of input debiasing on BCall remains open. [Published paper](https://www.mdpi.com/1099-4300/28/9/975) |

```audit
pass: true
verdict: hold
interval: "Nominal minus perturbed placement 0.00 pp; recorded paired base-task-clustered 95% interval [-10.26, +8.70] pp. Point independently recomputed; interval endpoints inspected."
full_run_verified: true
scope: "For frozen BCall Spatial at four flow evaluations and a fixed two-step delay, the 28 eligible immediate-post-reset simulation cells yielded 60/84 placements in each arm, with eight discordances each way. Equivalence, failure mechanism, task-composition attribution and deployment effects remain unresolved."
published:
  - {ref: "LIBERO-Plus, OpenVLA-OFT Robot", published: "31.9%", ours: "71.4% perturbed", diff: "undefined across policies and task distributions", status: "not comparable", note: "Contextual comparison; no registered reproduction target."}
  - {ref: "G-PSMR, 600 gate-active confirmation instances", published: "+5.8 pp [3.2, 8.5]", ours: "0.00 pp [-10.26, +8.70]", diff: "undefined across interventions", status: "not comparable", note: "Proprioceptive debiasing versus physical reset."}
blocking: []
nonblocking:
  - {class: V, flip: "hold -> hold", bound: "Only cell 303 passes the two-of-three rescue prerequisite, so at most one base task can qualify for either mechanism. Successful nominal 270/0 was labeled execution_limited.", finding: "The two reported zero counts cannot establish absence of a command or posture contribution.", fix: "Record both registered mechanism counts as unqualified and retain the one-task upper bound separately."}
```