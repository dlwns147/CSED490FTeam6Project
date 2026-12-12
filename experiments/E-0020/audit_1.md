# Audit E-0020

**Verdict: HOLD.** The frozen student switched on 57 of 200 paired prompt draws in layout 0 and 31 of 200 in layout 1. The layout 0 interval crosses 0.50. The layout 1 interval lies below 0.50, but ExpertP also failed the registered qualification on those states. Neither layout supports a prevalence verdict, and the eight-action fallback also failed qualification in both layouts.

## Recomputed verdict

I recomputed the student point estimates from the ten task rows per layout. Each task contributed five episodes and each episode contributed four paired noise draws. I inspected the reported 95% whole-task bootstrap intervals and the scorer’s resampling specification. I did not independently rerun the 20,000 resamples. The counts below are paired **draws** for which both names hit their respective objects.

| Registered prediction | Switches | Task-weighted value | 95% interval | Decision against 0.50 |
|---|---:|---:|---:|---|
| First moving action, layout 0 (`s0B`) | 57/200 | 0.285 | [0.060, 0.510] | Threshold inside interval by 0.010. Expert qualification also failed. |
| First moving action, layout 1 (`s1A`) | 31/200 | 0.155 | [0.030, 0.345] | Upper bound 0.155 below threshold. Expert qualification failed. |

Both point estimates agree with `metrics.json`. The generic `score.py` produced `checks: []` because neither prediction has a `win` or `kill` role. The locked prose supplies the applicable decision rule. Its task-count, single-prompt and paired-switch thresholds are respectively ≥8, ≥0.75 and ≥0.60. All eight layout-by-horizon comparisons below had ten contributing tasks. Qualification uses the point estimates.

| ExpertP decision | Layout 0 hit [95% interval] | Layout 0 paired switch [95% interval] | Layout 1 hit [95% interval] | Layout 1 paired switch [95% interval] |
|---|---:|---:|---:|---:|
| First, one action | .670 [.568, .778] | .340 [.135, .560] | .500 [.453, .543] | .050 [.005, .100] |
| First, eight actions | .780 [.673, .883] | .560 [.340, .770] | .550 [.458, .640] | .170 [.060, .300] |
| Last, one action | .528 [.435, .610] | .160 [.070, .265] | .458 [.390, .518] | .035 [.000, .085] |
| Last, eight actions | .438 [.315, .538] | .115 [.035, .210] | .445 [.343, .545] | .080 [.000, .200] |

The closest fallback was layout 0 at the first eight-action window. ExpertP cleared the hit gate and missed the paired-switch gate by 0.040. In layout 1 even the expert’s upper paired-switch bound at the first action was only 0.100. Applying the thresholds to the retained expert estimates gives the same eight open decisions as `finalize_summary.json`. I inspected the expert intervals and a per-state expert record; I did not independently reconstruct every expert aggregate. No `verdict_record.json` was supplied for a separate comparison.

## Per level and outputs

Student switched draws out of 20 per task and layout are shown below. The reset and last columns use the matched one-action score.

| Task | Layout 0 reset | Layout 0 first | Layout 0 last | Layout 1 reset | Layout 1 first | Layout 1 last |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 18 | 0 | 0 | 20 | 0 | 4 |
| 1 | 14 | 0 | 0 | 15 | 0 | 0 |
| 2 | 20 | 0 | 0 | 20 | 19 | 0 |
| 3 | 20 | 15 | 3 | 20 | 4 | 0 |
| 4 | 12 | 12 | 2 | 2 | 2 | 0 |
| 5 | 15 | 0 | 11 | 17 | 0 | 0 |
| 6 | 17 | 12 | 0 | 20 | 2 | 0 |
| 7 | 15 | 18 | 1 | 9 | 0 | 0 |
| 8 | 19 | 0 | 4 | 17 | 0 | 2 |
| 9 | 0 | 0 | 0 | 0 | 4 | 0 |

Four tasks supplied all 57 first-action switches in layout 0. Task 2 alone supplied 19 of 31 in layout 1. Its eight-action first score was 0/20 despite its 19/20 one-action score. Layout 0 task 5 went from 0/20 at the first decision to 11/20 at the last. The aggregate decrease therefore does not describe every task. A task-specific whole-task interval has only one cluster and supplies no independent estimate of task uncertainty.

| Student comparison | Layout 0, estimate [95% interval] | Layout 1, estimate [95% interval] |
|---|---:|---:|
| Reset, one action | .750 [.560, .895] | .700 [.460, .905] |
| First minus reset, one action | −.465 [−.720, −.205] | −.545 [−.790, −.280] |
| Last, one action | .105 [.025, .220] | .030 [.000, .080] |
| Reset, eight actions | .775 [.600, .925] | .625 [.385, .845] |
| First, eight actions | .355 [.090, .645] | .075 [.010, .145] |
| First minus reset, eight actions | −.420 [−.670, −.180] | −.550 [−.750, −.330] |
| Last, eight actions | .075 [.025, .135] | .050 [.000, .125] |

The paired intervals support a decrease in the **measured switch score** on this panel. Expert qualification leaves the interpretation as a decline in name control open.

Layout 0 task 0, reset 60 shows what a zero means. At request step 8, execution step 10, the object bearings were 62.46° apart. The soup prompt hit on all four draws and the butter prompt missed on all four. Their mean directional margins were +0.475 and −0.731, with mean commanded displacement 43.51 mm. The reset score had been 4/4. On this same first moving state ExpertP also scored zero paired switches at one action and switched on all four draws at eight actions. The factual instruction requested butter, while the first recorded lift was soup. The retained commands, margins and lift identity distinguish a directional miss from a negligible command and from later episode completion. The policy emitted continuous seven-component actions. Token counts are null, and no token probabilities enter this score.

## Validity

- **PASS — coverage.** The full run contains both registered panels of ten tasks × five resets, 60–64, at rollout seed 9500. Both first-decision panels had 50 eligible records. The full-run decision uses production rows.
- **PASS — production scorer.** The capture selects the executable window at the arrival-minus-request index. The scorer clips controller inputs, applies the 0.05 m scale, enforces the 2 mm planar floor and tests positive projection and positive directional margin for both prompts on the same draw. The first action is scored directly. The eight-action sum truncates at closure.
- **PASS — fit/evaluation separation within the assay.** The evaluated student was frozen and the probe fits nothing on the 100 episodes. Historical checkpoint-training membership could not be checked from this packet.
- **PASS — matched prompt baseline.** Both names use the same learner decision, history, executable index and four noise seeds, 7000–7003. Layout 0 uses factual instruction B and layout 1 uses factual instruction A. A cross-layout difference therefore also changes factual instruction history.
- **FAIL — registered rival qualification.** ExpertP used the served LIBERO-finetuned π0.5 checkpoint on captured learner states. Every layout and horizon missed at least the paired-switch threshold. This failure triggers the registered open decision. No verified BCall or slot-consistent-head comparison was supplied.
- **PASS on recorded checks — factual replay and restoration.** The production path compares all seven clipped factual components at tolerance \(10^{-5}\), validates the queue index and compares the queued prefix with executed commands. The inspected layout 0 record had zero replay and prefix error. Raw image/state `.npz` sidecars are absent from the audit packet, so I could not independently recompute their capture IDs or verify every restored image and history.
- **PASS — planted sanity checks.** The opposed post-prefix case switched, scoring the queued action reversed the result, and the duplicate command scored zero. Controller clipping, sub-floor motion, closure and mismatched expert-state cases also produced their expected outcomes.
- **FAIL to verify — exact smoked-code identity.** The smoke and full launch paths use the same named production scripts. The full-run START stamps identify the host and GPU. They do not bind the executed files to the final smoke code digest.
- **FAIL — every job independently stamped.** All five production jobs have matching START, EXIT and `rc=0` ledger entries. The first smoke run and final retained smoke capture/expert pair also match. The retained logs do not establish matching stamps for `smoke4` or the two earlier `smoke5` capture/expert pairs.
- **PASS — preregistration lock.** The computed SHA-256 is `08464b38ac71ab9aa356a535c8117fd52125c41f4b66aa3990a87a314d9356d1`, exactly the locked value.
- **PASS — aggregate agreement.** Both registered means match the per-task rows. There is no full-run figure in the supplied results to compare.
- **Citation and reproduction check.** The preregistration contains no *Published reference numbers* section, named external reproduction target or tolerance. Its internal `g363.jobs` and `selection_line_queue.md` references were unavailable for independent verification. Two relevant literature-map entries could be identified at primary sources. LIBERO-Para varies paraphrases, and MicroVLA reports 90.45% closed-loop success with 16 executed actions. E-0020 measures paired directional switches from a frozen flow student with eight-action execution and two-step delay. Neither source supplies a matched published value, difference or uncertainty for this assay. [LIBERO-Para author dataset](https://huggingface.co/datasets/HAI-Lab/LIBERO-Para) · [MicroVLA model card](https://huggingface.co/Ngseo/microvla-seqgru-libero)

I could not establish bit identity with the original E-0010 training checkpoint, historical trajectory identity across all 100 episodes, or a verified relationship between historical lift failure and the prospective probes. Those limits affect historical attribution. The full-run rows are sufficient to verify that the registered qualification failed.

```audit
pass: true
verdict: hold
interval: "First moving action, task-bootstrap 95% intervals: layout 0 0.285 [0.060, 0.510]; layout 1 0.155 [0.030, 0.345]. Point estimates recomputed; intervals inspected."
full_run_verified: true
scope: "On the prospective 100-episode simulation panel for t2_obj_hmix_unp.pt at rollout seed 9500, the paired first-action score decreased from reset in both crossed cells. ExpertP failed qualification at the first and last decisions on both one- and eight-action measures. The prevalence of name steering and its decline remain open."
published: []
blocking: []
nonblocking: []
```