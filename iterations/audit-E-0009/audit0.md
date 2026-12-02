**E-0009 audit fails.** [OBS:E-0009] The supplied probe outputs satisfy the registered robustness threshold in all six seed–layout comparisons. They also trigger the separate rule to restate the legacy magnitudes. [INFER] The missing run records, checkpoint provenance, and probe implementation prevent accepting E-0009 as audited evidence for C-0003.

### Numerical checks

[OBS:experiment/results/g362_reach_s0.txt] [OBS:experiment/results/g362_reach_s1.txt] [OBS:experiment/results/g362_reach_s2.txt] The table uses the paired contrasts printed on lines 19–20 of each seed log. The last two columns subtract the rounded legacy UNP scores in the 01:31 P-DOSE table. [OBS:context/selection_line_queue.md]

| Seed | UNP − ρ1, layout 0 [95% CI] | UNP − ρ1, layout 1 [95% CI] | Fixed − legacy UNP, layout 0 | Fixed − legacy UNP, layout 1 |
|---|---|---|---:|---:|
| 0 | 0.747 [0.377, 0.980] | 0.840 [0.637, 0.987] | ≈ +0.343 | ≈ +0.400 |
| 1 | 0.715 [0.297, 0.975] | 0.840 [0.635, 0.990] | ≈ +0.365 | ≈ +0.430 |
| 2 | 0.718 [0.302, 0.975] | 0.828 [0.618, 0.987] | ≈ +0.317 | ≈ +0.418 |

[INFER] For example, seed 1 layout 0 gives 0.855 − 0.140 = 0.715. The ρ1 seed means are (0.117 + 0.140 + 0.138)/3 ≈ 0.132 in layout 0 and 0 in layout 1, both below 0.30. All six fixed-minus-legacy UNP changes exceed 0.15 even allowing for rounding. The report’s literal “contrast >= +0.72” overstates the minimum of 0.715. [OBS:experiment/exec_report.md]

### Blocking findings

1. **All seven fits and four probe invocations lack matching measured-run records.** [OBS:experiment/results/g362.sh] Lines 4–8 specify the invocations. The bundle contains neither `results/jobs.jsonl` nor logs under `results/jobs/`. Lines 5–6 launch concurrent fits and use bare `wait`, which does not check each fit’s exit status. Line 9 writes the completion marker regardless of earlier failures. The seven history-count lines carry no run identifiers, and the four probe transcripts identify checkpoints by reusable filename. [INFER] A failed refit followed by a probe of an older checkpoint could produce this evidence. Acceptance requires successful job logs linking each fit’s saved checkpoint to the artifact loaded by its probe. The reported 0.2 GPU-h is an estimate. [OBS:experiment/results/train_hist_fix_lines.txt] [OBS:experiment/exec_report.md]

2. **The primary metric and its intervals cannot be independently reconstructed.** [OBS:experiment/exec_report.md] Line 3 identifies `p_reach.py`, but the bundle omits its source and the frame- or task-level scores. The transcripts show 272 eligible frames, ten contributing tasks per layout, and summary intervals. [INFER] Those summaries permit the arithmetic above but cannot establish the same-frame two-prompt hit calculation, four common noise draws, model evaluation mode and gradient handling, equal-task weighting, or preservation of pairing across the 20,000 resamples. The registered g354 training resets 20–29 and g345 evaluation resets 35–49 are disjoint by design. The loaded panel keys, training manifests, and resolved instruction labels are unavailable for a leakage or label audit. This matters because the trainer’s `if _d in TT` branch takes precedence over the file’s `desc` and can fall back to a task-level instruction. [OBS:experiment/results/train_t2_at_run.py] [OBS:context/selection_line_queue.md]

3. **The history correction lacks a run-linked known-answer check.** [OBS:experiment/results/train_t2_at_run.py] Static inspection of `_same`, `_po`, `_kp`, `PV`, and `dbatch` supports the intended indexing for contiguous episode rows. The file offset is added before concatenation, and both features and state use the resulting indices. [OBS:experiment/results/train_hist_fix_lines.txt] Lines 1–7 show 200 self-history rows per fit, with three totals of 43,115 and four of 42,422. [INFER] The count alone cannot establish that those rows are the 200 starts or that every other row uses its immediate predecessor. The preregistration gives no specific boundary-test criterion. A run-linked comparison of the actual index vector against expected indices derived independently from file, episode, and frame keys would substantiate the fix. The reported exact no-op replays and qualified expert horizon are genuine probe checks with different targets. [OBS:experiment/prereg.md] [OBS:experiment/results/g362_reach_s0.txt]

### Nonblocking findings and deviations

- **Baseline fairness and claim scope.** [OBS:experiment/results/g362.sh] Lines 4–6 specify the registered arms, seeds, common BCall initialization, file balancing, early weighting, and 4,000 updates. [OBS:experiment/results/train_t2_at_run.py] The active `no_demo` branch takes 512 rollout draws per update, or 2,048,000 draws per fit, and saves the final head. [INFER] The planned update budget is matched. Equality of actual bank contents and all settings with E-0003 remains unverified. This diagnostic tests the early-weighted ρ contrast at reset. It supplies no corrected plain-dose comparison, closed-loop result, or board measurement.
- **Reporting omissions.** [OBS:experiment/prereg.md] [OBS:experiment/exec_report.md] The report omits the registered seed-matched magnitude comparison shown above. Its prose discloses separate bootstrap draws per pairwise contrast, while its structured deviations list mentions only compute accounting. [INFER] Separate draws for different contrasts can preserve each marginal paired interval. The unavailable scorer prevents checking pairing *within* each contrast.
- **Expert control and NCON interpretation.** [OBS:experiment/results/g362_reach_ncon.txt] Lines 7–9 and 16–21 report 370 expert start-state mismatches above 1 mm, an empty-slice warning, expert `nan` plan cosine, and finite qualifying expert H and C_plan in both layouts. The expert control is approximate at the start state. The last contrast in this invocation compares **NCON with UNP**, as established by the checkpoint order in `g362.sh` line 8. Its generic “rho0 − rho1” label and automatic decision text do not implement the E-0009 decision rule.
- **Scope and experiment identity.** [OBS:experiment/exec_report.md] The structured report declares the external trainer change. Its prose also mentions a scorer JSON serialization edit and refers to an E-0009 verdict in `docs/QUEUE.md`. The timing and full scope of those changes cannot be established without a revision diff or `exec_stdout.md`, both absent. [OBS:STATE.yaml] [OBS:prev/decision.yaml] State and the preceding decision identify E-0005, while the supplied run info and registration identify E-0009. [INFER] This audit applies to E-0009 only. The supplied lock digest was not independently verified.

```verdict
pass: false
blocking:
  - "Seven fits and four probes lack matching job records, successful per-run logs, and a verified checkpoint chain."
  - "Missing scorer source, resolved inputs, and underlying scores prevent verification of labels, split, metric, and paired confidence intervals."
  - "Aggregate self-history counts do not verify the actual predecessor indices used at and between episode boundaries."
nonblocking:
  - "The smallest printed paired contrast is 0.715. The report gives the rounded value 0.72 as a literal lower bound."
  - "The expert control has start-state mismatches and an undefined ancillary cosine. Its printed qualification metrics are finite."
  - "The NCON transcript labels its NCON-minus-UNP contrast generically as rho0 minus rho1."
  - "External edit scope, preregistration digest, and the E-0005 versus E-0009 bookkeeping discrepancy remain unverified."
prereg_deviations:
  - "The required measured-job workflow was bypassed. GPU usage is self-reported."
  - "The executor reports a JSON serialization change to the nominally identical probe and separate bootstrap draws per contrast. The latter is omitted from the structured deviations."
  - "The registered fixed-versus-legacy magnitude trigger was omitted from the report. It fires in every seed and layout."
```