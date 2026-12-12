# Audit E-0025

**The registered Pi verdict is `unscorable`.** The retained episodes give Language-minus-Robot-init gaps of **0, +1, and +4 placements**. Those outcomes score `hold` for the configuration that produced them. The episode records identify a CUDA policy with `npu=0`. They do not establish three fresh repeats of the deployed Pi/Hailo policy. The distinction changes what can be recorded for both C-0042 and C-0027.

## Recomputed verdict

I recomputed the family counts, gaps and cell reversals from the 180 placement rows in [per_unit.jsonl](experiments/E-0025/results/per_unit.jsonl). They agree with [metrics.json](experiments/E-0025/results/metrics.json).

| Registered condition | Recomputed value | Uncertainty and decision |
|---|---:|---|
| Minimum fresh gap strictly below zero | 0 placements | Fails exactly at the boundary. No interval was registered for the observed minimum. |
| Maximum fresh gap strictly above zero | +4 placements | Passes by four on seed 5349. No interval was registered for the observed maximum. |
| Both strict orderings and enough cell changes to account for the original two-placement gap | 0 Robot-init leads, 1 tie, 2 Language leads | Fails. The observed gap moves by four placements, but never becomes negative. |
| Robot-init lower on all three seeds and mean-gap interval excludes zero | Lower on 2 of 3. Mean +1.67 placements | Fails both conditions. Recomputed paired-block 95% *t* interval **[−3.50, +6.84]**. Its half-width, 5.17 placements, exceeds the observed mean. |

The interval uses the three complete, paired seed gaps, with both fixed panels intact and two degrees of freedom. It describes repeat variation for these cells. The extrema and reversal fractions are exact descriptions of the retained outcomes. The mean-gap interval is the only inferential interval I recomputed. The registered joint decision follows from the [locked decision table](experiments/E-0025/prereg.md). No `results/verdict_record.json` was supplied for a gate-by-gate comparison.

## Per level and outputs

| Seed | Language placements | Robot-init placements | Gap | Mean delay, Language / Robot-init, in control steps |
|---|---:|---:|---:|---:|
| 5101 | 22/30 | 22/30 | 0 | 1.332 / 1.359 |
| 5207 | 23/30 | 22/30 | +1 | 1.351 / 1.371 |
| 5349 | 23/30 | 19/30 | +4 | 1.360 / 1.337 |

| Seed pair | Language cells reversing | Robot-init cells reversing |
|---|---:|---:|
| 5101–5207 | 1/30 (3.3%) | 4/30 (13.3%) |
| 5101–5349 | 3/30 (10.0%) | 5/30 (16.7%) |
| 5207–5349 | 2/30 (6.7%) | 3/30 (10.0%) |

The largest gap came chiefly from Robot-init dropping from 22 to 19. The cells that changed at least once were Language **1259, 1270, 1372** and Robot-init **303, 407, 411, 412, 556, 562**. Robot-init cell 562 went **failure → success → failure**. Its middle episode recorded a lift at step 162 and successful placement at step 188. Language cell 1033 on seed 5349 lifted at step 126 and ended at step 282 without placement. These traces support the scorer’s distinction between lift and placement. [Robot-init success log](experiments/E-0025/results/g380/pibcallSp_Robot_sc5207_t562.log) · [Language failure log](experiments/E-0025/results/g380/pibcallSp_Langu_sc5349_t1033.log)

I inspected the reported delay summaries. All six groups have median 1 and p95 2 control steps, with 30/30 cells represented. The small family mean difference changes sign on the last seed. These measurements characterize the recorded runtime and cannot establish Pi latency or timing drift. The inspected outputs contain actions, delays and event times. I found no policy probability or margin supporting a separate confidence analysis.

## Validity

- **Coverage — fail for the registered arm.** Each family has 30 distinct cells on each of the three frozen seeds. In 178 episode JSONs checked together, every device was CUDA, every `npu` was zero, and every raw `ok` and `rate` agreed with its placement row. A separately inspected Robot-init episode also recorded `npu=0, dev=cuda:3`. The evidence establishes complete outcome blocks for the recorded configuration and zero verified complete Pi blocks. [Example episode](experiments/E-0025/results/g380/pibcallSp_Robot_sc5349_t562.json)
- **Production scoring — pass for placement arithmetic, fail for deployment identity.** The finalizer uses the single-episode Boolean `ok`, checks agreement with `rate`, checks panel membership, and pairs reversals by cell ID. Its provenance checks can accept the CUDA reference configuration and then emit the group `fresh_board_repeats`. The group label therefore cannot certify execution on the board. [Finalizer](experiments/E-0025/code/finalize_scores.py) · [Reversal scorer](experiments/E-0025/code/reversal_scorer.py)
- **Fit/evaluation leakage — pass for this repeat comparison.** The design evaluates a frozen checkpoint with three prespecified seeds. No fitting or selection on these 180 outcomes appears in the evaluated workflow. Reusing the same cells is required by the fixed-panel estimand. [Frozen seeds](experiments/E-0025/frozen_seeds.json)
- **Matched baseline and registered rival — fail for Pi, pass within the recorded configuration.** Both families use the BCall checkpoint on LIBERO-Spatial, asynchronous execution, four function evaluations and reset seed 5000. The frozen start and instruction reference explicitly identifies g339 as the Q-Pi39 **simulation** arm. Its 22/30 and 20/30 matching the historical board totals does not establish the identity of the original board episodes or their realized starts. The two rival orderings can be assessed for the CUDA records only. [Frozen provenance](experiments/E-0025/frozen_provenance.json) · [Runtime record](experiments/E-0025/results/sanity/runtime_record.json)
- **Job exit and execution stamps — fail to verify.** The launch ledger identifies `E-0025-board-g380` on the gs hosts, and the finalization marker repeats that ID. I could not match the production run to a retained START/EXIT log pair or scheduler accounting record. The per-episode logs substantiate outcomes. They do not establish serial board execution or the 12-board-hour budget. [Job ledger](experiments/E-0025/jobs.jsonl) · [Finalization marker](experiments/E-0025/results/finalize.done)
- **Preregistration lock — pass.** The independently computed SHA-256 was `259ba18aa10301f4df1037fccfd9571d5f975fe4c09fe5b59d2588ca9f617572`, exactly matching [prereg.lock](experiments/E-0025/prereg.lock).
- **Sanity and smoke — pass for the scorer checks; production code identity unverified.** The retained sanity record and smoke note report 28/28 checks, including duplicate and planted-flip behavior. The planted finalization cases exercised changed starts and missing cells. The smoke note explicitly excludes the SSH/pull path. The audit packet has no `results/smoke/manifest.md` or independently matched production code hash. [Sanity results](experiments/E-0025/results/sanity/sanity_result.json) · [Smoke record](experiments/E-0025/results/smoke/smoke.md)
- **Figures and aggregate — pass for decision quantities.** The recomputed placement totals, extrema, reversal fractions and mean interval agree with the aggregate. The figure list is empty. Its comment predates the retained g380 results. [Figure list](experiments/E-0025/results/figures.yaml)
- **Preregistration citations — historical source unverified.** The prereg cites internal `context/latest_results.md` for the original board counts. That source is absent from the packet. The retained sanity check reproduces those numbers from simulation. The prereg names no external published reference number or reproduction tolerance.

## Against published work

The available arm scored **68/90 Language and 63/90 Robot-init** across repeated fixed cells. None of the seven contextual references reports this matched BCall seed-gap endpoint. For each, the matched **our value, difference and uncertainty are unavailable**, and reproduction status is **not comparable**. The published results below identify the respective setting and the comparison that stays open.

| Reference | Published result | What differs |
|---|---|---|
| InteractVLA | 99.4% LIBERO-Plus with recursive self-improvement; 88.5% MR-0 alone in the literature map | Agent-guided policy, practice and overall success. No corresponding BCall arm. [Paper](https://arxiv.org/abs/2611.22584) |
| Unlocking Hidden Skills | 3.7–7.8× base success on held-out LIBERO tasks; real Franka 32% → 79% | Target-conditioned steering and different tasks. No steering or Franka comparison here. [Paper](https://arxiv.org/abs/2611.39249) |
| FastOPD | 81.8% two-step versus 71.4% base student in the literature map | Distilled student on four clean suites. No matched student or suite aggregate here. [Paper](https://arxiv.org/abs/2610.02832) |
| HarnessPAI | 96.5% LIBERO-PRO in the literature map | Agent harness and a different benchmark. No matched harness evaluation. [Paper](https://arxiv.org/abs/2609.29166) |
| Restoring the Right Stream | Robot-init 26.3% → 32.2%; reported gain 5.8 points, 95% CI [3.2, 8.5] | Gated proprioceptive restoration on OpenVLA-OFT. The BCall family gap cannot estimate that intervention effect. [Paper](https://www.mdpi.com/1099-4300/28/9/975) |
| Looking Back to Move Forward | TeV/TACO/base Robot-init 75.6%/77.1%/72.3%; seven-family means 79.8%/76.0%/73.2% in the literature map | LIBERO-10 subset, different policies and candidate selection. No verifier comparison here. [Paper](https://arxiv.org/abs/2609.39038) |
| RHO | 45.0% LIBERO-PRO versus 12.83% for π0.5 | Code-generated control with different primitives and perturbations. No matched LIBERO-PRO arm. [Paper](https://arxiv.org/abs/2606.16458) |

I checked the paper identities. Values marked as coming from the literature map were inspected there without independent table-level verification. [Literature map](experiments/E-0025/related.md)

```audit
pass: false
verdict: unscorable
interval: "Registered Pi mean-gap CI unavailable. Recomputed CUDA fixed-panel mean +1.67 placements, paired-seed 95% t interval [-3.50, +6.84], df=2."
full_run_verified: false
scope: "Across three complete CUDA BCall repeats of the frozen LIBERO-Spatial panels, Language tied Robot-init once and led twice. The Pi family ordering and its repeatability remain unresolved. Preserve C-0042 and the original C-0027 observation."
published: []
blocking:
  - class: D
    flip: "hold on the retained rows -> unscorable for the registered Pi comparison"
    bound: "Three complete scored blocks, zero verified Pi blocks. All 178 jointly checked episode headers recorded npu=0 and CUDA; the frozen provenance reference also identifies GPU simulation."
    finding: "The finalizer accepts simulation episodes under fresh_board_repeats. Their outcomes and delay measurements cannot establish the registered board decision."
    fix: "Record g380 under its CUDA configuration. Require deployment identity in scoring against the original board provenance before accepting any block as a fresh Pi repeat."
nonblocking: []
```