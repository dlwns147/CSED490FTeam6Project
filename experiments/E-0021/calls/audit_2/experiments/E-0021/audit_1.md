# Audit E-0021

## Recomputed verdict

**Unscorable for the matched comparison.** The full runs contain 150 episodes each for π0.5 and BC-adapted TurboVLA. The audit packet contains no frozen BCall episodes. I verified the comparison policies’ absolute rates, but the registered decision depends on which BCall outcomes occurred on the **same tasks and resets**. Neither `per_unit.jsonl` nor `verdict_record.json` is present. The four predictions also lack the `role` field used by the reference scorer, so I applied the locked preregistration’s prose rule.

| Registered row | Reported difference vs BCall, percentage points | Reported paired 95% interval | Audit result |
|---|---:|---:|---|
| π0.5 crossed named first lift | +17 | [+4, +33] | Reported interval clears zero. Pairing unverified. |
| π0.5 crossed named placement | +10 | [+2, +19] | Reported interval clears zero. Pairing unverified. |
| BC-TurboVLA crossed named first lift | −5 | [−15, 0] | Touches zero. Its observed 0/100 rules out a positive point advantage over any BCall rate. |
| BC-TurboVLA crossed named placement | −5 | [−15, 0] | Same conclusion. The interval gives no equivalence verdict. |
| π0.5 standard retention | −2 | [−6, 0], conditional | Fails the required lower bound **above −5**. |
| BC-TurboVLA standard retention | −4 | [−10, 0], conditional | Fails the same gate. |

I inspected the four crossed intervals in the figure metadata. The entries in `metrics.json` agree arithmetically with the verified arm rates **if** BCall had the reported 5/100 for each endpoint. I independently calculated the two retention intervals conditional on the figure’s claim that BCall succeeded on all 50 controls. With a perfect baseline, the paired difference is the comparison policy’s task-bootstrap success rate minus 100%. Thus even accepting the reported BCall aggregate, **neither policy establishes retained standard competence under the registered rule**.

## Per level and outputs

Absolute rates below use every scheduled episode, including episodes with no certified lift. Brackets give 95% whole-task percentile intervals. I calculated the exact empirical bootstrap distribution from the ten task counts, preserving both layouts within task for the pooled rows. These are independent calculations of the absolute intervals. I did not reproduce the scorer’s particular 20,000 random draws.

| Policy | Layout | Named first lift | Named placement | Standard task success |
|---|---|---:|---:|---:|
| π0.5 | s0B, original layout, instruction B | 11/50 · 22% [4, 44] | 7/50 · 14% [0, 34] | — |
| π0.5 | s1A, swapped layout, instruction A | 11/50 · 22% [0, 50] | 8/50 · 16% [0, 36] | — |
| π0.5 | Both crossed | 22/100 · 22% [4, 45] | 15/100 · 15% [2, 32] | — |
| π0.5 | s0A control | — | — | 49/50 · 98% [94, 100] |
| BC-TurboVLA | s0B | 0/50 [0, 0] | 0/50 [0, 0] | — |
| BC-TurboVLA | s1A | 0/50 [0, 0] | 0/50 [0, 0] | — |
| BC-TurboVLA | Both crossed | 0/100 [0, 0] | 0/100 [0, 0] | — |
| BC-TurboVLA | s0A control | — | — | 48/50 · 96% [90, 100] |

The zero-width intervals follow from resampling ten tasks with zero observed successes on every task. The reported BCall first-lift rates of 10% on s0B and 0% on s1A would imply per-layout lift differences of **+12 and +22 points** for π0.5 and **−10 and 0** for BC-TurboVLA. The underlying BCall task counts, per-layout placement counts and paired intervals are unavailable.

**Task breakdown.** Each crossed entry is named first lifts / named placements out of five resets. BC-TurboVLA was 0/0 on every crossed task in both layouts.

| Task | π0.5 s0B | π0.5 s1A | Standard successes, π0.5 / BC-TurboVLA |
|---:|---:|---:|---:|
| 0 | 0/0 | 1/1 | 5/5 |
| 1 | 5/5 | 5/3 | 5/5 |
| 2 | 0/0 | 0/0 | 5/5 |
| 3 | 0/0 | 0/0 | 4/4 |
| 4 | 1/0 | 0/0 | 5/5 |
| 5 | 0/0 | 0/0 | 5/5 |
| 6 | 0/0 | 0/0 | 5/5 |
| 7 | 0/0 | 0/0 | 5/4 |
| 8 | 3/2 | 0/0 | 5/5 |
| 9 | 2/0 | 5/4 | 5/5 |

Tasks 1 and 9 account for **17 of π0.5’s 22 named first lifts and 12 of its 15 named placements**. Five tasks contributed neither endpoint on either layout. Equal first-lift rates across layouts therefore conceal different task outcomes.

**Joint episode outcomes.** Each entry is named placement / no named placement, grouped by first-lift identity.

| Policy and layout | Named first | Usual-slot occupant first | Other first | No certified lift |
|---|---:|---:|---:|---:|
| π0.5 s0B | 7/4 | 0/21 | 0/14 | 0/4 |
| π0.5 s1A | 8/3 | 0/34 | 0/1 | 0/4 |
| BC-TurboVLA s0B | 0/0 | 0/44 | 0/0 | 0/6 |
| BC-TurboVLA s1A | 0/0 | 0/46 | 0/0 | 0/4 |

π0.5 had 8 no-lift failures and 77 failures after a lift, including seven episodes that began with the correct object. In s1A task 9, reset 0, it first lifted the requested orange juice but ended about 24 cm from the basket center. On that same indexed trial, BC-TurboVLA lifted the barbecue sauce and ended with it about 1 cm from the basket center. Across its crossed panel, BC-TurboVLA had 10 no-lift failures and 90 failures after a usual-slot lift.

The environment’s `ok` flag would give BC-TurboVLA **49/50** on s0B, where its named-placement score is **0/50**. I verified that the crossed scorer selects the instructed object and tests its final position. This distinction changes the scientific answer. The available signals support an account of object selection and final position. I could not verify a policy-confidence, logit-margin or action-probability explanation.

## Validity

- **FAIL — coverage for the decision.** Both new arms cover ten tasks, five resets and three cells, with full-run logs for both. The 150 BCall reference episodes required for the matched contrasts are absent. The decorrelated-student comparison also lacks verified rows.
- **PASS — scoring retained outputs.** The experiment scorer reads rollout `xinst` identities and final coordinates. I checked named first lift, the 7 cm horizontal basket criterion and the above-base condition against retained episodes. Standard controls use `ok`. The four crossed arm counts agree with the plotted point estimates.
- **FAIL — exact matching.** The scorer builds a union of task and episode indices and silently skips missing keys separately in each arm. Its shared bootstrap draws pair task labels but do not enforce identical physical resets, object identities or complete cell keys. A partial reference panel can therefore produce a numerical contrast.
- **FAIL — fit/evaluation separation unverified.** Evaluation used frozen policies. The BC adaptation’s training-unit identities were unavailable for comparison with the pinned evaluation resets.
- **FAIL — baseline and registered rival.** The BCall path referenced by the scorer is unavailable. Its action scaling, physical reset states, object identities and execution schedule cannot be matched from the packet. The two retained policies do support the descriptive usual-slot counts above.
- **FAIL — standard retention.** Conditional on the depicted perfect BCall control, the lower bounds are −6 and −10 points. The preregistration requires each to exceed −5.
- **FAIL — execution and model identity only partly verified.** The retained configuration specifies seed 9500, asynchronous execution, eight-action intervals and two-step delay. A π0.5 control trace shows 139 actions, two holds and 18 inferences over 141 steps. I could not verify realized action indices and scaling against BCall. The π0.5 server logged a missing language-token embedding key during checkpoint remapping. It subsequently served episodes, but the log does not establish which embedding weights were active.
- **FAIL — job exit corroboration incomplete.** All four listed jobs have `rc: 0`. Their logs report completion of 1/1, 1/1, 30/30 and 30/30 cells respectively. I found no matching explicit START/EXIT stamp pair or scheduler record to verify each exit independently.
- **PASS — preregistration lock.** The SHA-256 of `prereg.md` matches `prereg.lock`, `e93414fb488cc73394e3c9ea4747ceedd75c83d196bb4c94773041481dcb8600`.
- **FAIL — sanity and smoke provenance incomplete.** The known-answer test source exercises A, B and neither under both instructions and layouts. Both smoke jobs completed on standard controls. No retained test-pass record, `results/smoke/manifest.md` or source digest ties the tested implementation to the full run.
- **FAIL — figures and metrics as decision evidence.** I inspected all three PNGs. Their comparison-policy bars agree with the retained rows, including the first-lift class fractions. Their BCall bars and paired intervals cannot be independently reconstructed. The competence figure’s title asserts retention despite both conditional lower bounds missing the gate.
- **FAIL — verdict-record comparison unavailable.** `verdict_record.json` is absent. The table above distinguishes the independently calculated gates from the reported paired intervals.
- **PASS — published citation identification.** The locked preregistration has no “Published reference numbers” section, external paper-title citation or reproduction tolerance. Its internal `g363.jobs` evidence pointer could not be verified. The two directly relevant external benchmark references checked below provide context for the actual arms.

## Against published work

| Published reference | Published | E-0021 | Difference and reproduction status |
|---|---:|---:|---|
| LeRobot π0.5, standard LIBERO-Object | 99.0% | 98.0% | −1.0 point, with an E-0021-only interval of [−5, +1] against the fixed published value. **Not comparable** for reproduction. The published evaluation executes ten actions per chunk. E-0021 uses eight with asynchronous delay and five pinned resets per task. [LeRobot evaluation configuration and results](https://huggingface.co/docs/lerobot/main/libero) |
| TurboVLA, Table 1, standard LIBERO-Object | 99.8% | 96.0% | −3.8 points, with an E-0021-only interval of [−9.8, +0.2]. **Not comparable** for reproduction. The local arm is `turbo_bcall.pth`, a 216M-parameter BC-adapted checkpoint with chunk length 12. The paper evaluates its published policy. Its Table 1 suite average is 97.7%. The behavior of that published checkpoint on these crossed trials remains open. [TurboVLA paper, Table 1](https://arxiv.org/html/2607.27205v1) |

The difference intervals hold the published rates fixed. Neither source supplies a paired uncertainty estimate for these resets. E-0021 also has no corresponding LIBERO-Plus language-perturbation or task-ID-ablation arm.

```audit
pass: false
verdict: [redacted]
interval: "Matched crossed intervals unavailable from retained units. Reported π0.5 lift +17 [+4,+33] pp and placement +10 [+2,+19] pp. Reported BC-TurboVLA lift and placement each −5 [−15,0] pp. Conditional standard-retention differences −2 [−6,0] and −4 [−10,0] pp."
full_run_verified: false
scope: "Absolute behavior of the two locally served checkpoints on ten LIBERO-Object tasks, five pinned resets, two crossed layouts and one rollout seed. π0.5 first lifted the named object 22/100 times and placed it 15/100 times. BC-adapted TurboVLA did neither. Usual-slot first lifts were 55/100 and 90/100 respectively. Matched advantage over BCall and retained standard competence are unestablished."
published:
  - {ref: "LeRobot π0.5 LIBERO-Object", published: "99.0%", ours: "98.0%", diff: "−1.0 pp [−5,+1], ours-only uncertainty", status: "not comparable", note: "Execution interval, delay protocol and reset panel differ."}
  - {ref: "TurboVLA Table 1, LIBERO-Object", published: "99.8%", ours: "96.0%", diff: "−3.8 pp [−9.8,+0.2], ours-only uncertainty", status: "not comparable", note: "Local BC-adapted checkpoint on the pinned asynchronous panel."}
blocking:
  - class: D
    flip: "reported positive π0.5 matched endpoints -> unscorable"
    bound: "A reference panel with all five BCall successes on s0B task 2 satisfies the reported pooled 5% rates and per-layout first-lift rates. It preserves the +17 and +10 pp point differences but gives exact paired task-bootstrap intervals of [−6,+43] and [−9,+30] pp."
    finding: "The missing BCall task allocation can change both above-zero decisions while preserving the reported point estimates. The scorer accepts partial arm coverage."
    fix: "Recover the original g363 rows, require identical physical reset, identity and schedule matches on every registered key, and score the paired task differences."
nonblocking:
  - class: V
    flip: "unscorable -> unscorable, with absolute standard rates only"
    bound: "Even granting 50/50 BCall control successes, the retention lower bounds are −6 pp for π0.5 and −10 pp for BC-TurboVLA, against a strict −5 pp threshold."
    finding: "The competence figure describes both systems as retained. The registered control leaves the grounding attribution open for both."
    fix: "Report 49/50 and 48/50 standard successes and record the retention gate separately for each policy."
```