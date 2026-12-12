# Audit E-0035

## Recomputed verdict

**HOLD (INCONCLUSIVE).** Keep the incumbent and do not advance N to the board stage.

The filename and registration history conflict. The SHA-256 lock matches `prereg.r1.md`, which contains the original two-family BOARD-GO rule. The revised, single-family adoption rule appears in `prereg.md` and `analyze2.py`. I evaluated the latter as the PI-directed verdict of record and separately checked whether the hash-locked rule is recoverable.

| Decision quantity | N | Base | Difference | 95% task-cluster interval |
|---|---:|---:|---:|---:|
| F3 v10 success at 60 s | 123/200 | 109/200 | +7 pp | −2 to +16 pp |
| Static success by step 220 | 99/100 | 98/100 | +1 pp | 0 to +3 pp |
| F2 d8t success at 60 s, descriptive | 51/100 | 53/100 | −2 pp | −18 to +15 pp |

I independently counted the point estimates from the retained outcomes. I inspected the reported 20,000-draw bootstrap intervals and the implementation. I did not execute the analyzer or regenerate those draws. The static interval also follows directly from resampling ten task clusters with one positive difference and nine zero differences.

| Analyzer gate | Observed | Result |
|---|---:|---|
| WIN requires F3 point ≥ +10 pp | +7 pp | Fail |
| WIN requires F3 lower bound > 0 | −2 pp | Fail |
| WIN requires static lower bound > −10 pp | 0 pp | Pass |
| KILL requires F3 upper bound < +10 pp | +16 pp | Fail |
| Alternative KILL requires static lower bound ≤ −10 pp and negative point | 0 pp, +1 pp | Fail |

The primary estimate misses the adoption threshold by 3 pp, inside the uncertainty interval. Both zero improvement and a practically sufficient improvement remain compatible with the results.

`metrics.json` and `report_tables.md` agree with these estimates and the decision. `results/verdict_record.json` is absent from the supplied directory, so I could not compare its individual fields.

## Per level and outputs

### Task breakdown

Each entry gives N/base success percentages and the paired difference in percentage points.

| Task | F3 v10 | F2 d8t | Static |
|---|---:|---:|---:|
| 0 | 65/55 (+10) | 60/70 (−10) | 100/100 (0) |
| 1 | 55/60 (−5) | 60/70 (−10) | 100/100 (0) |
| 2 | 65/35 (+30) | 60/90 (−30) | 100/100 (0) |
| 3 | 65/65 (0) | 80/20 (+60) | 100/100 (0) |
| 4 | 70/45 (+25) | 0/0 (0) | 100/100 (0) |
| 5 | 40/55 (−15) | 10/0 (+10) | 90/90 (0) |
| 6 | 85/60 (+25) | 90/80 (+10) | 100/100 (0) |
| 7 | 60/55 (+5) | 20/70 (−50) | 100/100 (0) |
| 8 | 35/30 (+5) | 80/80 (0) | 100/90 (+10) |
| 9 | 75/85 (−10) | 50/50 (0) | 100/100 (0) |

F3 improves on six tasks, declines on three and ties on one. Tasks 2, 4 and 6 contribute 16 additional successes, exceeding the aggregate net gain of 14. The remaining seven tasks together lose two successes.

F2 shows strong opposing effects, particularly tasks 3 and 7. Static's entire improvement comes from task 8.

### Initial-state breakdown

Entries give paired N−base differences in percentage points across ten tasks, in ascending initial-state order.

| Setting | Initial states | Differences |
|---|---|---|
| F3 | 0–9 | −30, 0, +10, +30, −20, 0, +20, 0, +40, +10 |
| F3 | 10–19 | +20, −10, 0, −20, +20, +10, +10, 0, +20, +30 |
| F2 | 5–14 | −10, −10, +10, +30, −10, 0, −30, −10, 0, +10 |
| Static | 0–9 | 0, +10, 0, 0, 0, 0, 0, 0, 0, 0 |

On the original F3 stage-S overlap, initial states 5–14, N scores 62/100 against base's 54/100. The remaining initial states give 61/100 against 55/100. Both subsets fall below the +10 pp point threshold.

No independent within-task or within-initial-state intervals were regenerated. A single task has only one cluster under the registered resampling scheme.

### Failures and recorded signals

| Setting and arm | Approach | Grasp | Transport | Place | Median successful time | Successes/min |
|---|---:|---:|---:|---:|---:|---:|
| F3 base | 1 | 0 | 27 | 63 | 5.8 s | 1.022 |
| F3 N | 0 | 0 | 22 | 55 | 6.1 s | 1.301 |
| F2 base | 22 | 4 | 15 | 6 | 9.3 s | 0.910 |
| F2 N | 23 | 4 | 15 | 7 | 7.1 s | 0.869 |

F3 place failures fall by eight episodes, transport failures by five and approach failures by one. Placement remains the predominant failure. F2 approach and placement failures each increase by one.

Concrete trajectory checks support the scoring interpretation.

- **F3 task 2, init 3.** Base lifts at step 50 and times out after 1,200 steps and 150 decisions. N lifts at 48 and succeeds at 112 with 14 decisions. Their minimum receptacle distances are 0.0226 and 0.0156 respectively.
- **F3 task 5, init 5.** Base succeeds at step 181. N lifts earlier, at 51, but times out with minimum receptacle distance 0.2544. The transport classification is consistent with that trajectory.
- **Static task 5, init 5.** N eventually succeeds at 330 and base times out. Both correctly receive zero at the registered cap.
- **Static task 8, init 1.** Base succeeds at 224 and correctly receives zero. This four-step overrun accounts for the entire static advantage.
- **F2 task 5, init 5.** Both arms encounter the displacement, fail to lift and consume 150 decisions. Their minimum target distances exceed 0.05.

The delay traces show comparable simulated timing. F3 mean decision delays are 1.072 ticks for N and 1.072–1.074 for base. The host measurements differ substantially, so these results support a simulated timing comparison only. Policy logits, probabilities and action-confidence margins were unavailable.

## Validity

- **PASS — Coverage.** All 200 F3, 100 F2 and 100 static cells per arm are represented. The 800 current-arm rows agree with the expected design. No missing-cell substitution was needed.
- **PASS — Production scoring.** `finalize2.sh` invokes `analyze2.py`. Its task resampling, paired difference, strict inequalities and static cutoff implement the revised adoption rule. Generic `score.py` cannot express that registration.
- **PASS — Dynamic fit/evaluation separation.** The 80 collection records contain five episodes each, starting at 20, 25, 30 or 35. Evaluation uses 0–19, 5–14 and 0–9. Collection and evaluation seed ranges differ. The inherited training mix was unavailable for independent seed inspection.
- **PASS — Collection and training.** The full log reports 31,225 labelled rows among 248,990 dynamic frames, consistent with 18,123 F2 and 13,102 F3 queries. All 400 collection episodes have no takeover. The training log confirms incumbent initialization, 80 dynamic files, group weight 0.5 and 178,465 other DAgger frames. The recorded data and checkpoint hashes agree with `p1.md`.
- **FAIL — Matched baseline execution.** Both arms use asynchronous E8, four inference steps, 0.07 delay mixing and matching episode seeds. Base uses `rt_eval_e35.py` across Slurm and gs09, while N uses `rt_eval_e35c.py` on gs09. The same nominal base smoke cell gives different outcomes across the paths.
- **PASS — Registered rival.** The incumbent comparison tests whole-recipe adoption against insufficient improvement. The result cannot distinguish a capacity limit from ineffective training.
- **FAIL — Run reconciliation.** The main four-GPU chain has matching start and successful exit stamps. Eight later gs09 lanes have successful exits. Earlier lanes lack corresponding exits in the retained logs, and `basefull-s10` and `s11` explicitly have unknown reconciliation status.
- **FAIL — Registration identity.** `prereg.r1.lock` matches the SHA-256 of `prereg.r1.md`, `31385fdfd3452649dabcedf6cea381c86d461f5aca7b36c500c96992afa6f4cd`. That text specifies the earlier BOARD-GO design. The revised adoption text in `prereg.md` has a different digest. I could not authenticate the revised rule as the hash-locked registration.
- **PASS — Runtime target.** The retained raw configurations and logs support simulation on gs09 and Slurm. All 60 evaluation configurations have `npu=0`. No board result is established.
- **FAIL — Sanity and smoke equivalence.** Known-answer WIN, null KILL, regression KILL and missing-cell cases agree with their expected results. The base smoke paths disagree on F3 task 0, init 0. Exact production equivalence is unverified.
- **FAIL — Compute budget.** The registered 12 GPU-hour cap is exceeded even under conservative allocation accounting, detailed below.
- **PASS — Aggregates and figures.** The retained numerical tables agree with the decision quantities. No plotted figures were supplied.
- **PASS — Citation existence.** The named external methods and benchmark exist. The E-0034 and E-0032 internal records were not supplied for independent verification.

## Against published work

The evaluated N is a fine-tuned Spatial student initialized from `t2_ours_para_t.pt`, using the existing training mix and decision-point labels from `lerobot/pi05_libero_finetuned`. Its execution uses simulated asynchronous delays. The teacher is a training component. TurboVLA and π0.5 comparison rows are inherited descriptive results.

I verified the titles of [TurboVLA](https://arxiv.org/abs/2607.27205), [π0.5](https://arxiv.org/abs/2504.16054), [LIBERO](https://arxiv.org/abs/2306.03310) and [the original DAgger paper](https://proceedings.mlr.press/v15/ross11a.html).

The registration supplies no published numerical reproduction target or tolerance. The [TurboVLA project](https://h-embodvis.github.io/TurboVLA/) reports 97.7% average LIBERO success and 31.2 ms on an RTX 4090. Those quantities are not comparable to the inherited 62% F3 moving-receptacle result. A reproduction difference or uncertainty would be misleading.

The inherited π0.5 F3 result is 68%. It is an internal dynamic-task reference. Neither the original π0.5 paper nor the literature-map results establish a matched published benchmark for this experiment's F3 or F2 configuration.

## Findings

### 1. Blocking D — The authenticated registration specifies a different decision

**Flip:** hold → unscorable as a locked confirmatory verdict.

The authenticated text specifies 100 stage-S seeds per family, a two-family improvement rule, a TurboVLA throughput gate and a mechanism requirement. The production analyzer uses 200 primary F3 seeds and removes those gates.

The original overlapping F3 point estimate is +8 pp and F2 is −2 pp. Neither reaches the original improvement threshold, so there is no supported board advancement under either reading. The supplied registration nevertheless cannot authenticate the revised WIN/KILL classification.

**Smallest correction:** Recover the pre-execution lock or independently timestamped revision for the single-family decision. Until then, retain the numerical HOLD as an exploratory adoption result.

### 2. Nonblocking V — Compute exceeds the registered budget

**Flip:** hold → hold, with the budget-qualified claim removed.

Four completed one-GPU Slurm records alone account for 27,342 GPU-seconds. Taking only the longer of the two overlapping later gs09 lanes on each distinct GPU adds 26,260 GPU-seconds. These periods are disjoint.

That gives a conservative **14.89 GPU-hours**, already above 12, before counting the separate collection, training and N evaluation chain. Including that chain's four allocated GPUs for 3,571 seconds brings the allocation estimate to **18.86 GPU-hours**.

**Smallest correction:** Record the actual allocation and remove any assertion that the recipe was screened within 12 GPU-hours. No prior authorization for an increase was available in the packet.

### 3. Nonblocking V — Nominally matched base execution changes a smoke outcome

**Flip:** hold → hold, restricted to the observed execution paths.

For F3 task 0, init 0, the gs09 base smoke succeeds at step 361. The Slurm base smoke records failure at 1,200. Both use checkpoint `t2_ours_para_t.pt` and seed 8000. The full-run base also fails this cell.

One changed F3 outcome moves the estimate by 0.5 pp. Six net changed outcomes would bridge the observed three-point gap to the adoption threshold. The evidence establishes one discrepancy and does not establish a six-cell bias.

**Smallest correction:** Resolve the discrepant paired trajectory and establish whether the two evaluator paths preserve equivalent initial states, perturbations and policy actions before attributing the full difference exclusively to fine-tuning.

## What could not be checked

The missing verdict record prevents direct gate-by-gate comparison against that artifact. I independently evaluated the gates from the retained quantities. Exact bootstrap draws, inherited training-set provenance, complete scheduler reconciliation, the full E-0034 source records and an authenticated revised registration remain unverified.

The full experimental outcomes are present. The limitation concerns confirmation of the registered decision and execution conditions.

```audit
pass: false
verdict: unscorable
interval: "Revised analyzer HOLD: F3 +7 pp [-2,+16], static +1 pp [0,+3], descriptive F2 -2 pp [-18,+15]. Point estimates independently counted; bootstrap intervals inspected, static interval analytically checked."
full_run_verified: true
scope: "Exploratory simulation screen of the recorded Spatial student fine-tuning recipe. F3 gains are heterogeneous and inconclusive, static regression passes, F2 does not improve overall. Keep incumbent. No board, mechanism, published-reproduction or within-budget claim."
published:
  - {ref: "TurboVLA, average LIBERO success", published: "97.7%", ours: "62% inherited TurboVLA F3", diff: "undefined", status: "not comparable", note: "Published standard LIBERO versus moving-receptacle Spatial with a simulated deadline."}
  - {ref: "TurboVLA, RTX 4090 inference", published: "31.2 ms", ours: "unavailable", diff: "undefined", status: "not comparable", note: "No matched RTX 4090 benchmark in the audited run."}
blocking:
  - {class: D, flip: "hold -> unscorable", bound: "Locked F3 overlap +8 pp over 100 pairs versus analyzer +7 pp over 200 pairs; locked rule also includes F2, throughput and mechanism gates.", finding: "The SHA-256-authenticated registration contains the earlier decision design. The revised analyzer rule lacks a matching supplied lock.", fix: "Recover the pre-execution authenticated adoption revision or retain the result as exploratory."}
nonblocking:
  - {class: V, flip: "hold -> hold", bound: "At least 14.89 allocated GPU-hours from completed base records alone versus the 12 GPU-hour cap.", finding: "The budget-qualified screen is unsupported.", fix: "Record actual allocation and remove the within-budget qualification."}
  - {class: V, flip: "hold -> hold", bound: "Base F3 task 0 init 0 succeeds at step 361 in gs09 smoke and times out at 1200 in Slurm smoke. One outcome is 0.5 pp.", finding: "Execution-path equivalence is unresolved.", fix: "Reconcile the discrepant trajectory and verify evaluator equivalence before exclusive attribution to fine-tuning."}
```