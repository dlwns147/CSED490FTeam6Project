# Audit E-0041

## Recomputed verdict

**KILL.** The unconditional π0.5 takeover gains 3.0 percentage points across the registered panel. Its reported task-cluster 95% interval is **[−2.0, +8.5] pp**, placing the upper bound 1.5 pp below the registered +10 pp threshold.

| Registered decision row | Recomputed value | 95% interval | Decision |
|---|---:|---:|---|
| `rescue_diff / teacher_minus_N` | +6/200 = +3.0 pp | [−2.0, +8.5] pp | KILL |

I independently counted 18 teacher-only completions and 12 N-only completions. The 79 ineligible cells contribute zero. The resulting mean agrees with `metrics.json`.

The interval includes zero, so the observed improvement itself remains within sampling uncertainty. The registered minimum useful improvement lies outside the interval.

### Decision gates

| Gate | Independent check | Result |
|---|---|---|
| Completeness | 200 uninterrupted episodes, 121 eligible, 121 teacher suffixes, 121 restored N suffixes | PASS |
| Branch-state equality | 242 recorded successful matches | PASS |
| Reconstruction agreement | 118/121 = 97.52%, minimum 85% | PASS |
| WIN | −0.020 ≥ 0.100 | No |
| KILL | 0.085 < 0.100 | Yes |

The specialized analyzer in `code/score41.py` implements the registered ordering and boundary comparisons. The generic `scripts/score.py` is not the registered decision procedure.

I recomputed the point estimates, task contributions and agreement counts. I inspected the bootstrap implementation and recorded interval. The read-only audit prohibits executing code, so I could not independently regenerate the 20,000 seeded bootstrap draws. `results/verdict_record.json` is absent, preventing a direct comparison against that record.

## Per level and outputs

Each task contains 20 scheduled cells. Arm totals include the registered carry-forward outcome for cells without a branch.

| Task | Eligible | Uninterrupted N | Teacher b | Restored N c | Teacher only | N only | Net pp |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 11 | 15 | 13 | 15 | 0 | 2 | −10 |
| 1 | 11 | 13 | 15 | 13 | 3 | 1 | +10 |
| 2 | 12 | 8 | 10 | 8 | 2 | 0 | +10 |
| 3 | 7 | 16 | 17 | 17 | 2 | 2 | 0 |
| 4 | 5 | 15 | 14 | 15 | 0 | 1 | −5 |
| 5 | 17 | 4 | 6 | 4 | 3 | 1 | +10 |
| 6 | 11 | 11 | 15 | 11 | 5 | 1 | +20 |
| 7 | 12 | 11 | 11 | 11 | 1 | 1 | 0 |
| 8 | 19 | 9 | 8 | 9 | 0 | 1 | −5 |
| 9 | 16 | 6 | 6 | 6 | 2 | 2 | 0 |
| **Total** | **121** | **108** | **115** | **109** | **18** | **12** | **+3** |

The effect varies materially by task. Task 6 supplies four of the six net completions. Tasks 1, 2 and 5 reach exactly +10 pp as point estimates. Three tasks lose successes and three break even. Removing task 6 leaves +2/180, or +1.11 pp.

The registered bootstrap resamples tasks. Within one task there is only one cluster, so applying that bootstrap separately would yield a degenerate interval. No independent within-task uncertainty intervals were retained or recomputed.

### Recorded behavior

- **Teacher recovery, `t6_i35`.** Both suffixes start at step 120 with matching observation, simulator and scheduler hashes. The teacher succeeds at step 514 after 49 plan arrivals. Restored N reaches the 1,200-step deadline without success.
- **Rapid completion, `t3_i43`.** The teacher succeeds 12 steps after branching, with two plan arrivals. N times out. This is evidence of a successful continuation, but the summary alone cannot establish a complete new grasp-and-place sequence.
- **Lost recovery, `t8_i25`.** Restored N succeeds at step 297, 193 steps after branching. The teacher receives 137 plans and still times out. Such losses materially reduce the gross rescue estimate.
- **Ineligible failure, `t4_i27`.** N reaches step 1,200 without success or a branch. The registered zero contribution is correct. The development observation that every N failure has a branch does not extend to the entire evaluation panel.

The teacher-only successes span **12–844 steps** after branching and **2–106 plan arrivals**. The recorded delay examples agree with the simulated two-or-three-step teacher timing and one-or-two-step N timing.

Among eligible cells, teacher success is 37/121 and restored N success is 31/121. Their conditional difference is +4.96 pp. The registered full-panel difference remains +3 pp.

`outputs.jsonl` retains timing, requests, geometric summaries and state comparisons. The referenced action-log files are absent. No policy logits, action distributions or confidence signals are available for independent inspection.

## Validity

- **PASS — Coverage.** All 200 registered task/init combinations contribute primary outcomes. The retained arm counts agree with the eligibility count.
- **PASS — Production scoring path.** `finalize.sh` invokes `score41.py` with the registered schedule. Its primary contrast uses b minus c and carries forward ineligible outcomes correctly. Some supplied source expressions are redacted, limiting executable-source verification.
- **PASS — Branch-state gate.** All 242 restored-arm comparisons report equality. Inspected examples include matching observation hashes, instruction, qpos, qvel, simulation time and scheduler indices.
- **PASS — Reconstruction.** Agreement is 118/121, comfortably above the registered minimum.
- **PASS — Evaluation separation by scheduled init.** The registered evaluation indices exclude the stated E-0034, E-0035 and E-0040 development ranges. The runner pins the init index and uses the registered seed progression. Training provenance was unavailable for an independent leakage check.
- **PASS — Matched baseline and rival.** Both suffixes use restoration from the same branch. N-only successes count against the teacher. The uninterrupted episode serves as the reconstruction check.
- **FAIL — Run exit verification.** The full-run completion stamp agrees with the full job's return code and timestamps. Server exit evidence is missing. Smoke and reference runs lack independently matching logs or scheduler records.
- **PASS — Lock.** The recomputed SHA-256 matches `prereg.lock`, `96f72eb793a12860baf1b585db8b45254b2721280c8bb891ec22c2d6a62f866f`.
- **PASS — Sanity checks.** The E-0040 rescore has one positive and one negative discordance, yielding 0/40. Its recorded interval is [−7.5, +7.5] pp. All seven retained fixture results match their expected decisions, including threshold equality and validity precedence.
- **FAIL — Smoke equivalence verification.** `results/smoke/` and its manifest are absent. Smoke and full jobs record different revisions. I could verify the scheduled argument patterns, but could not establish executable equivalence or independently inspect the reference run.
- **FAIL — Runtime target verification.** Job declarations identify gs09 GPUs 4–7. Per-row hardware evidence and runtime logs are absent. The full completion stamp implies 2,908 seconds, approximately 3.23 GPU-hours at four GPUs. Total server-inclusive usage cannot be verified.
- **PASS — Aggregate consistency.** Recomputed net completions, mean, eligibility and reconstruction agreement agree with the retained aggregate.
- **FAIL — Verdict-record verification.** The required `verdict_record.json` is absent. The retained metrics and per-unit outcomes support the decision, with the interval verification limitation described above.
- **N/A — Figures.** No figures were supplied.
- **PASS — External citation identity.** The cited RoboRecover title and identifier exist. Internal E-0034, E-0035 and E-0040 source evidence was unavailable beyond the supplied excerpts and development rescore.

## Against published work

The actual comparison uses the `t2_ours_E35_N.pt` student with four flow integration steps and asynchronous eight-step scheduling, versus a remote `serve_pi05.py` continuation with simulated delay probability 0.414 for three steps and 0.586 for two. The expected teacher delay is 120.7 ms. The server implementation and checkpoint were unavailable for independent identification.

The preregistration supplies no published numerical reproduction target or tolerance.

| Reference | Published comparable value | E-0041 | Difference | Status |
|---|---:|---:|---:|---|
| [RoboRecover](https://arxiv.org/abs/2609.28952) | No matching F3 contrast | +3 pp [−2, +8.5] | Undefined | Not comparable |
| [π0.5](https://arxiv.org/abs/2504.16054) | No matching takeover contrast | 37/121 eligible successes | Undefined | Not comparable |
| [LIBERO](https://arxiv.org/abs/2306.03310) | No matching moving-receptacle intervention | 115/200 teacher-arm successes | Undefined | Not comparable |

RoboRecover evaluates recovery from selected deviation states reconstructed through action-prefix replay. E-0041 evaluates a particular endogenous trigger under a modified motion contract. The experiment leaves published benchmark reproduction and native π0.5 performance open.

## Code and findings

I found no demonstrated primary scoring error that changes the registered KILL decision.

**Nonblocking V — The secondary re-grasp measure counts commands.** `score41.py:47–48` counts positive gripper-command transitions, including a positive initial command. A closure without object contact increments this count. For example, the secondary records include a failed continuation with 54 counted closures. These data cannot establish 54 successful physical re-grasps. The smallest correction is to describe the metric as closing attempts and reserve physical re-grasp claims for contact-verified events.

The 18 teacher-only successes represent 9 pp of observed gross rescue opportunity. They do not establish that a selective controller could identify those cells prospectively or recover additional jointly failed cells.

## What remains unverified

The missing seeded bootstrap reproduction is the principal numerical limitation. A corrected upper endpoint reaching +10 pp would change KILL to HOLD. Missing runtime, smoke, server and action-log evidence also limits independent verification of the executed implementation. The full-run decision rows themselves are present, so the experiment remains scorable from the retained records.

```audit
pass: true
verdict: kill
interval: "rescue_diff = +0.030, recorded task-cluster 95% CI [-0.020, +0.085]. Point estimate independently recomputed. Seeded interval inspected only."
full_run_verified: true
scope: "On the 200 registered LIBERO-Spatial F3 v10 release-stopped simulation cells, unconditional remote pi0.5 takeover at the registered settled post-release request boundary, with the simulated 120.7 ms delay law, falls below the +10 pp net improvement criterion versus restored E-0035 N at 60 s. No conclusion about selective recovery, transfer, the charter's resting endpoint, or board deployment."
published: []
blocking: []
nonblocking:
  - class: V
    flip: "kill -> kill"
    bound: "A failed continuation records 54 positive gripper-command transitions. Such transitions require no successful grasp."
    finding: "The secondary re-grasp counter measures closing commands and cannot establish physical re-grasp counts."
    fix: "Label the retained count as closing attempts or verify contact and object acquisition before claiming re-grasps."
```