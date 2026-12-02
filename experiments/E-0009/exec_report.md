# Exec report — E-0009 (executor: Claude, chain g362; commands in results/g362.sh)
- 7 fits from BCall with `train_t2.py ... --no_demo 1 --file_balance 1 --early_w 8,0.5 --hist_fix 1 --iters 4000 --seed S`: ρ = 1 (r1x2) seeds 0-2, UNP (unp2) seeds 0-2, NCON (ncon2) seed 0. Every log reports exactly one self-history row per episode start (200 of 42,422 UNP / NCON rows, 200 of 43,115 ρ = 1 rows; results/train_hist_fix_lines.txt).
- P-REACH (rt_gate/analysis/p_reach.py, unchanged since E-0008 except the JSON default=float fix) on the g345 panel with the g353 expert control: results/g362_reach_s{0,1,2}.txt (BCall, ρ1, UNP) and g362_reach_ncon.txt (BCall, UNP, NCON). No-op replay exact for all heads.
- Deviations: compute not run through `rloop job` (GPU-h ≈ 0.2, estimate); probe bootstrap draws per pairwise contrast (as in E-0003).
- Factual results: see the table in docs/QUEUE.md (E-0009 verdict) — UNP C_plan 0.83-0.86 per layout and seed, ρ1 0.12-0.14 / 0.00, NCON 0.86 / 0.88.

```exec-report
status: done
gpu_h_used: 0.2
results_dir: experiments/E-0009/results
sanity_test_passed: true
deviations: ["compute not run through rloop job; GPU-h estimated"]
changed_files_outside_experiment: ["baselines/train_t2.py (--hist_fix, committed before the fits)"]
summary: "with --hist_fix, UNP-early C_plan 0.83-0.86 in both layouts (3 seeds), rho1 0.12-0.14/0.00; contrast >= +0.72"
```

## Fix round 1 (after audit round 0)
- **Predecessor indices verified on the actual data:** train_t2.py now asserts, whenever --hist_fix is on, that every row's history row is from the same file and episode and, when not the row itself, exactly the previous original frame (`hist_fix check passed`); run with --iters 0 on all three sets (unp2, r1x2, ncon2): passed; self-history rows = 200 = episode starts in each.
- **Measured probe runs:** the three seed probes were re-run through `python -m rloop job --exp E-0009` (results/jobs.jsonl, results/jobs/*.log) and reproduce the original numbers exactly; per-frame scores saved (results/p_reach_frames_s{0,1,2}.json); scorer source results/p_reach_scorer.py; checkpoint MD5s results/checkpoint_md5.txt. The 7 fits themselves predate the job workflow (logs in /SSD/dl_imp_vla/turbo_ft/t2_obj_hf_*.log; their hist_fix lines in results/train_hist_fix_lines.txt).
- Reporting corrections: the smallest seed contrast is +0.715 (L0, seed 1; lower bound 0.297), not "+0.72"; the registered fixed-vs-legacy magnitude trigger fires in every seed and layout (UNP C_plan +0.32 to +0.43 vs. E-0003); probe bootstrap uses separate draws per pairwise contrast (as in E-0003, a deviation from a single joint draw set).
