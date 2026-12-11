# Re-audit E-0021

**Promote the pooled π0.5 behavioral result under C-0026. Hold the grounding attribution.** On 100 matched crossed episodes, π0.5 first lifted the named object 22 times and placed it 15 times. Frozen BCall did each five times. Both paired differences clear zero when the two layouts are pooled. Neither layout clears zero on its own. BC-adapted TurboVLA showed no named-object advantage. Both comparison policies missed the registered standard-retention gate.

## Recomputed verdict

All differences are policy minus frozen BCall, in percentage points. I recomputed the six point estimates from the ten task rows per comparison and calculated the exact percentile intervals for resampling ten whole tasks with replacement. All six agree with the retained 20,000-draw intervals. The four crossed means also agree with `metrics.json`. [Per-unit rows](./experiments/E-0021/results/per_unit.jsonl) · [Scoring detail](./experiments/E-0021/results/score_detail_v2.json) · [Locked decision rule](./experiments/E-0021/prereg.md)

| Registered comparison | π0.5 difference [95% interval] | BC-TurboVLA difference [95% interval] | Gate |
|---|---:|---:|---|
| Crossed named first lift | +17 [+4, +33] | −5 [−15, 0] | π0.5 clears zero by 4 points at the lower bound |
| Crossed named placement | +10 [+2, +19] | −5 [−15, 0] | π0.5 clears zero by 2 points at the lower bound |
| Standard placement | −2 [−6, 0] | −4 [−10, 0] | Both intervals cross −5. Their lower bounds miss the strict retention threshold by 1 and 5 points |

The preregistration authorizes recording a positive matched endpoint under C-0026 and uses retention to control its interpretation. Its predictions have no `role` fields, so the generic scorer cannot encode that decision. I applied the locked prose rule. The TurboVLA intervals touching zero establish neither superiority nor equivalence.

## Per level and outputs

| Policy and crossed layout | Named first lift, difference [95% interval] | Named placement, difference [95% interval] |
|---|---:|---:|
| π0.5, original layout / instruction B | +12 [0, +26] | +4 [0, +12] |
| π0.5, swapped layout / instruction A | +22 [0, +50] | +16 [0, +34] |
| BC-TurboVLA, original layout / instruction B | −10 [−30, 0] | −10 [−30, 0] |
| BC-TurboVLA, swapped layout / instruction A | 0 [0, 0] | 0 [0, 0] |

The table gives the registered scorer’s per-layout intervals. The exact π0.5 task-bootstrap intervals agree except for swapped-layout placement, whose exact upper endpoint is +36 versus the sampled +34. Both lower endpoints are zero. TurboVLA’s swapped-layout interval reflects zero observed successes for both arms on all ten tasks.

**The recovered reference resolves the earlier blocking finding.** BCall’s five named lifts and five named placements all occurred on original-layout task 1. The five first-lift records name `alphabet_soup_1`, the requested object, while the environment’s `ok` flag is false. Using `ok` on those crossed episodes would erase the baseline successes. The production scorer instead uses the instructed identity and its final basket position. [Recovered task 1 episodes](./experiments/E-0021/results/ref_g363/bcall_s0B_t1.json) · [Endpoint scorer](./experiments/E-0021/code/score.py)

| Task | π0.5 extra named lifts / placements vs BCall, out of 10 | BC-TurboVLA extra lifts / placements, out of 10 | Standard success difference in episodes, π0.5 / BC-TurboVLA, out of 5 |
|---|---:|---:|---:|
| 0 | +1 / +1 | 0 / 0 | 0 / 0 |
| 1 | +5 / +3 | −5 / −5 | 0 / 0 |
| 2, 5, 6 | 0 / 0 each | 0 / 0 each | 0 / 0 each |
| 3 | 0 / 0 | 0 / 0 | −1 / −1 |
| 4 | +1 / 0 | 0 / 0 | 0 / 0 |
| 7 | 0 / 0 | 0 / 0 | 0 / −1 |
| 8 | +3 / +2 | 0 / 0 | 0 / 0 |
| 9 | +7 / +4 | 0 / 0 | 0 / 0 |

Tasks 1 and 9 account for 12 of π0.5’s 17 extra lifts and seven of its ten extra placements. Seven π0.5 episodes began with the named object and ended without placing it. Of the remaining first lifts, 55 went to the usual-slot occupant and 15 to another object. Eight episodes had no certified lift. BC-TurboVLA lifted the usual-slot occupant 90 times and had ten no-lift episodes. These outputs locate failures at selection and after selection. The fix supplies no policy-confidence signal for attributing their cause. [Episode cross-tabulation](./experiments/E-0021/results/score_detail_v2.json)

## Validity

- **PASS — full-run coverage.** The recovered BCall panel and both comparison arms cover ten tasks × five resets × three cells, giving 150 episodes per policy. The revised scorer checks for missing and extra registered keys before computing contrasts.
- **PASS — production scoring path.** The revised scorer imports the rollout scorer’s named-lift and named-placement functions, includes no-lift episodes, weights the two crossed layouts equally and pairs bootstrap draws by task. Standard controls use `ok`. [Revised scorer](./experiments/E-0021/code/score_v2.py)
- **PASS — baseline matching on recorded fields.** The match record reports 150 keys per comparison policy and zero discrepancies in object identities, instruction, swap, target, initial height, recorded step-zero target and end-effector coordinates, description and listed execution arguments. The shared settings include seed 9500, an eight-action interval and two-step asynchronous delay. Complete scene state, action scaling and realized action indices remain outside that check. [Match record](./experiments/E-0021/results/match_check.json)
- **PASS — behavioral rival.** The retained first-lift identities distinguish the requested object from the usual-slot occupant. The recovered baseline supports the registered BCall contrasts. The decorrelated student remains outside the verified panel.
- **FAIL — fit/evaluation separation unverified.** The prior audit could not compare BC-adaptation training identities with the evaluation resets. The fix adds reference evaluation episodes only.
- **FAIL — job-exit corroboration incomplete.** The recovered `g363` materials identify the reference run. The earlier finding about independent exit corroboration for the comparison jobs was outside this fix.
- **PASS — preregistration lock.** The prior audit verified the SHA-256 match. The fix changes the scoring inputs and implementation.
- **FAIL — smoke-to-full provenance incomplete.** The packet has no `results/smoke/manifest.md`. The earlier limits on smoke provenance and the active π0.5 embedding weights carry forward.
- **PASS — numerical figure and metric checks.** The pooled endpoint differences, per-layout rates and standard-control rates agree with the retained numerical figure descriptions. The unchanged PNGs were inspected in audit 1. [Figure metadata](./experiments/E-0021/results/figures.yaml)
- **FAIL — competence interpretation.** The revised score correctly marks both retention gates false. The competence figure still asserts retention and rules out impaired competence as an explanation. This is the remaining nonblocking finding.
- **FAIL — verdict-record comparison unavailable.** The packet contains no `verdict_record.json`. The six gate decisions above can be checked against `score_detail_v2.json`.
- **PASS — citation scope.** The preregistration specifies no published reference value or reproduction tolerance. The previously missing internal `g363.jobs` pointer is now represented in the packet. External benchmark identifications below carry forward from audit 1.

## Against published work

The fix changes neither comparison checkpoint nor standard success rate. The difference intervals below hold each published rate fixed and reflect E-0021 task uncertainty only.

| Reference | Published | E-0021 | Difference [95% interval], pp | Reproduction status |
|---|---:|---:|---:|---|
| LeRobot π0.5, standard LIBERO-Object | 99.0% | 49/50, 98.0% | −1.0 [−5, +1] | **Not comparable.** Published execution uses ten actions per chunk. E-0021 uses eight with asynchronous delay on pinned resets. [LeRobot evaluation](https://huggingface.co/docs/lerobot/main/libero) |
| TurboVLA Table 1, standard LIBERO-Object | 99.8% | 48/50, 96.0% | −3.8 [−9.8, +0.2] | **Not comparable.** E-0021 served the local BC-adapted `turbo_bcall.pth` checkpoint. Crossed behavior of the published checkpoint remains open. [TurboVLA Table 1](https://arxiv.org/html/2607.27205v1) |

```audit
pass: true
verdict: promote
interval: "Pooled paired 95% task-bootstrap differences in pp. π0.5 lift +17 [+4,+33], placement +10 [+2,+19]. BC-TurboVLA lift and placement each −5 [−15,0]. Standard retention π0.5 −2 [−6,0], BC-TurboVLA −4 [−10,0]."
full_run_verified: true
scope: "Record the locally served π0.5 policy’s higher named-first-lift and named-placement rates versus frozen BCall on the equally weighted pair of crossed layouts, ten LIBERO-Object tasks, five pinned resets and one rollout seed. Neither layout independently clears zero. BC-adapted TurboVLA shows no positive endpoint advantage. Standard retention and controlled grounding attribution remain open for both comparison policies."
published:
  - {ref: "LeRobot π0.5 LIBERO-Object", published: "99.0%", ours: "98.0%", diff: "−1.0 pp [−5,+1], E-0021 uncertainty only", status: "not comparable", note: "Execution interval, delay protocol and reset panel differ."}
  - {ref: "TurboVLA Table 1 LIBERO-Object", published: "99.8%", ours: "96.0%", diff: "−3.8 pp [−9.8,+0.2], E-0021 uncertainty only", status: "not comparable", note: "Local BC-adapted checkpoint on the pinned asynchronous panel."}
blocking: []
nonblocking:
  - class: V
    flip: "promote pooled π0.5 endpoints -> promote pooled π0.5 endpoints with grounding attribution open"
    bound: "Standard-retention lower bounds are −6 and −10 pp. Both miss the strict −5 pp gate."
    finding: "The revised score marks both retention gates false, while the competence figure still asserts retention and excludes competence loss as an explanation."
    fix: "Give the control counts and paired intervals in the competence figure and its metadata. Mark both retention gates unmet."
```