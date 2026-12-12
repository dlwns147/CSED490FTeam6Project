# Audit E-0035 · Re-audit

## Recomputed verdict

**HOLD. Keep the incumbent and do not advance N to the board stage.** The revised preregistration was committed before the registered runs, which resolves audit 1’s blocking provenance finding. The compute-budget and evaluator findings still limit what can be recorded.

| Quantity | N | Base | N − base | 95% task-cluster interval |
|---|---:|---:|---:|---:|
| F3 v10 success by 60 s | 123/200 | 109/200 | +7 pp | −2 to +16 pp |
| Static success by step 220 | 99/100 | 98/100 | +1 pp | 0 to +3 pp |
| F2 d8t success by 60 s, descriptive | 51/100 | 53/100 | −2 pp | −18 to +15 pp |

I recomputed the point estimates from `per_unit.jsonl` and checked the static interval analytically. The sole positive static task difference appears zero to three times across the central 95% of ten task-cluster draws. I inspected the recorded F3 and F2 intervals and the bootstrap implementation without rerunning the 20,000 draws.

| Revised decision gate | Recomputed check | Outcome |
|---|---|---|
| WIN requires F3 point ≥ +10 pp | +7 pp | Fails |
| WIN requires F3 lower bound > 0 | −2 pp | Fails |
| WIN requires static lower bound > −10 pp | 0 pp | Passes |
| KILL if F3 upper bound < +10 pp | +16 pp | Does not trigger |
| KILL if static lower bound ≤ −10 pp and point < 0 | Lower bound 0 pp, point +1 pp | Does not trigger |

The 3 pp shortfall from the F3 adoption threshold is inside the interval, which also includes zero. Static clears its lower-bound threshold by 10 pp. The gate checks agree with the rule, inputs and `INCONCLUSIVE` decision in the tracked experiment-root `results/verdict_record.json`. Its primary and static fields agree with `metrics.json`, and the numerical tables agree with the retained counts.

## Per level and outputs

The experiment varied checkpoint, task, initial state and setting. Both current arms use a Spatial student. N adds the fine-tuning recipe, while base uses the incumbent checkpoint. Each cell below gives N/base success percentages.

| Task | F3 v10 | F2 d8t | Static, 220 steps |
|---|---:|---:|---:|
| 0 | 65/55 | 60/70 | 100/100 |
| 1 | 55/60 | 60/70 | 100/100 |
| 2 | 65/35 | 60/90 | 100/100 |
| 3 | 65/65 | 80/20 | 100/100 |
| 4 | 70/45 | 0/0 | 100/100 |
| 5 | 40/55 | 10/0 | 90/90 |
| 6 | 85/60 | 90/80 | 100/100 |
| 7 | 60/55 | 20/70 | 100/100 |
| 8 | 35/30 | 80/80 | 100/90 |
| 9 | 75/85 | 50/50 | 100/100 |

F3 tasks 2, 4 and 6 account for 16 additional successes. The other seven tasks together lose two. Across the original F3 overlap at inits 5–14 the difference is +8 pp, versus +6 pp across the remaining inits. F2 task 3 improves by 60 pp while task 7 loses 50 pp. Static’s entire gain comes from task 8.

| Setting | Initial states | N − base in pp, in initial-state order |
|---|---|---|
| F3 | 0–9 | −30, 0, +10, +30, −20, 0, +20, 0, +40, +10 |
| F3 | 10–19 | +20, −10, 0, −20, +20, +10, +10, 0, +20, +30 |
| F2 | 5–14 | −10, −10, +10, +30, −10, 0, −30, −10, 0, +10 |
| Static | 0–9 | 0, +10, 0, 0, 0, 0, 0, 0, 0, 0 |

These are descriptive point estimates. Each individual task is one cluster under the registered procedure. I did not run separate bootstraps by initial state.

| Setting and arm | Approach failures | Grasp failures | Transport failures | Place failures | Median successful time | Successes per sim minute |
|---|---:|---:|---:|---:|---:|---:|
| F3 N | 0 | 0 | 22 | 55 | 6.1 s | 1.301 |
| F3 base | 1 | 0 | 27 | 63 | 5.8 s | 1.022 |
| F2 N | 23 | 4 | 15 | 7 | 7.1 s | 0.869 |
| F2 base | 22 | 4 | 15 | 6 | 9.3 s | 0.910 |

F3 gains span multiple failure phases, and placement remains the most common failure. N’s F3 throughput rises even though its median successful episode is slightly longer. F2’s median successful episode is shorter for N, while both overall success and throughput decline.

- At **F3 task 3, init 19**, N succeeds at step 86 after 11 decisions, while base reaches the 1,200-step cap after 150 decisions with a place failure. Both lift and have the same delay sequence through N’s first 11 decisions. Minimum receptacle distance is 0.0115 for N and 0.0185 for base.
- At **F2 task 7, init 13**, displacement fires in both arms. Base lifts and succeeds at step 1,014. N never lifts and ends at the cap after 150 decisions.
- At **static task 8, init 1**, both arms lift at step 61. N succeeds at 196 and base at 224. The latter raw success correctly scores zero under the 220-step rule. A static late success can therefore carry a null phase and still count as a failure.

Recorded F3 simulated decision delays average 1.072 ticks for N and 1.072–1.074 across base hosts. Host wall timings differ substantially. The available continuous signals are trajectory distances, lift and terminal steps, decision counts and delay traces. The packet contains no policy logits, margins or probabilities.

## Validity

- **PASS — Coverage.** The retained production rows contain 200 F3, 100 F2 and 100 static cells per arm, with zero missing-cell substitutions.
- **PASS — Production scorer.** `finalize2.sh` invokes `analyze2.py`. Pairing, task-cluster resampling, strict bounds and the static cutoff implement the revised rule. The evaluator caps dynamic episodes at 1,200 environment steps. The generic `score.py` cannot express the revised decision, and I found no scoring bug that moves a decision quantity in the retained rows.
- **PASS — Dynamic fit/evaluation separation.** Collection uses inits 20–39 and evaluation uses 0–19, 5–14 or 0–9. The inherited training mix was unavailable for seed inspection.
- **PASS — Collection recipe.** The production log records 31,225 labelled states across 400 student-rollout episodes. The collection and training records agree on label count and data/checkpoint identifiers. The preregistered query count was an estimate.
- **FAIL — Matched baseline.** Seeds and nominal E8, four-step inference and delay settings match. Production base uses `rt_eval_e35.py` across Slurm and gs09. N uses `rt_eval_e35c.py` on gs09. A repeated incumbent smoke cell changes outcome across those execution paths.
- **PASS — Registered rival.** The incumbent comparison tests whether the whole recipe produces a worthwhile gain. It cannot resolve whether capacity, perception or the fine-tuning recipe explains the result.
- **FAIL — Run reconciliation.** The main chain and eight later gs09 lanes have successful START/EXIT pairs. The ledger still records unknown terminal status for Slurm shards s4–s11, and the four early gs09 lane logs lack EXIT stamps.
- **FAIL — Literal `prereg.lock` check.** The supplied `prereg.r1.lock` matches the original two-family design. The revised `prereg.md` has no same-name lock file.
- **PASS — Revised preregistration provenance.** The supplied `prereg.md` and Git blob in `8d52711` share SHA-256 `399e931428b9697a307924bbf4c66d753d68286022c6ba429ceb82909f3c42fb`. The commit is an ancestor of the first submission-record commit, and the file has no later commit. The recorded first base start was 02:39:51 KST, about 32 minutes after the 02:08:20 commit. The N chain started at 03:02:22. The Git history resolves the filename ambiguity, while the revised prereg itself records that it had no pre-run review.
- **PASS — Runtime target.** The retained configurations and logs show simulator runs with `npu=0`. The registered board decision remains separate.
- **PASS — Scorer sanity.** The recorded known-answer WIN, null KILL, regression KILL and missing-cell cases reach their expected branches.
- **FAIL — Smoke-to-production evaluator equivalence.** The smoke packet covers the N evaluator and production analysis path. The production base evaluator differs from the matched smoke path, and the incumbent counterexample below prevents an equivalence finding.
- **FAIL — Compute budget.** Completed allocation records exceed 12 GPU-hours. The available record contains no authorization for the overage.
- **PASS — Aggregates and figures.** The metrics, tracked verdict record and numerical tables agree. No plotted figure was supplied.
- **PASS — External citations.** Verified the titles of TurboVLA, π₀.₅, LIBERO and the original DAgger paper. The underlying internal E-0032 and E-0034 records were outside the re-audit evidence. [TurboVLA](https://arxiv.org/html/2607.27205v3), [π₀.₅](https://proceedings.mlr.press/v305/black25a.html), [LIBERO](https://arxiv.org/abs/2306.03310), [DAgger](https://proceedings.mlr.press/v15/ross11a.html).

## Against published work

The arm actually run was a Spatial student initialized at `t2_ours_para_t.pt` and fine-tuned on its old mix plus decision-point labels from `lerobot/pi05_libero_finetuned` on incumbent rollouts. TurboVLA and π₀.₅ evaluation numbers are inherited E-0034 descriptives. On F3 those are 62% and 68% respectively, and on F2 they are 49% and 50%.

The revised preregistration supplies no published reproduction target or tolerance. The TurboVLA v3 table cited by the literature map reports 97.6% four-suite average success, 97.0% clean Spatial success and 31.2 ms inference latency on an RTX 4090. The inherited TurboVLA results use moving-receptacle and displaced-target tasks. E-0035 supplies neither clean Spatial TurboVLA trials nor matched RTX 4090 timing. A reproduction difference and its interval are undefined. Clean-suite success and paper-hardware latency parity remain open. The cited π₀.₅ paper evaluates open-world manipulation and supplies no matched F3 v10 or F2 d8t reference. [TurboVLA v3](https://arxiv.org/html/2607.27205v3), [π₀.₅](https://proceedings.mlr.press/v305/black25a.html).

## Findings

1. **Nonblocking V · HOLD → HOLD.** The screen exceeded the registered compute cap. Four completed one-GPU Slurm records total 27,342 GPU-seconds. Taking only the longer later gs09 lane on each distinct GPU adds 26,260 GPU-seconds in a disjoint period. That gives at least **14.89 allocated GPU-hours** for base alone, against the 12 GPU-hour cap. Including the separate collection, training and N chain raises the bound to 18.86 GPU-hours. Record the allocation and omit the within-budget qualification.
2. **Nonblocking V · HOLD → HOLD.** The result is specific to the observed evaluator paths. Incumbent F3 task 0, init 0, seed 8000 succeeds at step 361 in the gs09 smoke and times out at step 1,200 in the Slurm smoke. The production incumbent also fails this cell. One changed outcome moves F3 by 0.5 pp. Replacing this one failure with the smoke success would move the contrast to +6.5 pp. Six net outcome changes in the opposite direction would be needed to reach the +10 pp point gate. Limit the claim to the observed paths unless paired trajectory comparison establishes evaluator equivalence.

## What could not be checked

The exact F3 and F2 bootstrap draws, inherited training-mix provenance, unresolved scheduler exits, production evaluator equivalence and underlying E-0032/E-0034 records remain unverified. Inherited fit overlap or a systematic evaluator effect could change the interpretation of the F3 contrast. All registered production outcome rows needed to apply the revised decision rule are present.

```audit
pass: true
verdict: hold
interval: "F3 +7 pp [−2,+16], static +1 pp [0,+3], descriptive F2 −2 pp [−18,+15]. Points independently counted, static interval checked analytically, F3 and F2 intervals inspected."
full_run_verified: true
scope: "Inconclusive LIBERO-Spatial simulation adoption screen for the recorded student-state π₀.₅ fine-tuning recipe on the observed evaluator paths. Keep the incumbent. F3 does not clear adoption or kill, static clears the regression gate, and F2 is descriptive."
published:
  - {ref: "TurboVLA v3 Table 1, LIBERO average and Spatial", published: "97.6% four-suite average, 97.0% clean Spatial", ours: "Inherited dynamic Spatial success 62% F3 and 49% F2", diff: "undefined", status: "not comparable", note: "Perturbed tasks and deadline differ. Clean-suite parity remains open."}
  - {ref: "TurboVLA v3 Tables 1 and 6, RTX 4090 inference", published: "31.2 ms without CUDA Graph", ours: "No matched value", diff: "undefined", status: "not comparable", note: "Paper-hardware query latency parity remains open."}
blocking: []
nonblocking:
  - {class: V, flip: "hold -> hold", bound: "At least 14.89 allocated GPU-hours for completed base runs versus a 12 GPU-hour cap.", finding: "The within-budget qualification is unsupported.", fix: "Record allocated GPU-hours and omit the within-budget qualification."}
  - {class: V, flip: "hold -> hold", bound: "Same incumbent seed succeeds at 361 in gs09 smoke and times out at 1200 in Slurm smoke. One outcome is 0.5 pp.", finding: "The observed evaluator paths have unverified equivalence.", fix: "Restrict attribution to the observed paths unless paired trajectories establish equivalence."}
```