# Exec report — E-0005 (P-PHASE), executor: Claude (this session; run outside the engine as gNNN chains)

**What was run (exact commands in results/chain_g361.sh, results/gate2_jobs.txt):**
1. Two heads from t2_obj_dagger3bcall.pt with `baselines/train_t2.py --phase_src GLOB --group_w GLOB:0.5 --early_w 8,0.5 --iters 8000 --seed 0`: ρ = 1 (expert stream dagger_obj_r1x2) and UNP (dagger_obj_unp2). Training-log excerpt: results/train_logs_excerpt.txt (demo frames kept post-close 41,732 / 63,662).
2. Gate 1: rt_gate/analysis/p_reach.py on the locked g345 panel with the g353 expert control → results/gate1_p_reach.txt.
3. Reset dumps of the gate-2 resets (g361d, 10 tasks × 2 layouts × init 55-59) for geometry.
4. Gate 2: 120 jobs, 3 arms (phr1, phu, frozen BCall) × 10 tasks × 4 cells × 5 pinned resets (init 55-59, seed 9400), async E8 d2 NFE4 → raw per-episode JSON in /SSD/dl_imp_vla/rt/g361 (not in git: size); per-episode table results/episodes.csv (600 rows); rule script output results/gate2_p_mix.txt; trajectory / paired table results/gate2_trajectories.txt.

**Environment:** GS11, 4 GPUs, LIBERO-Object sim, harness rt_gate/rt_eval_exp.py with the 2026-12-02 reset-index fix (episode k = init0 + k).
**Deviations from prereg:** none in design. Compute was not run through `python -m rloop job` (chains predate the adoption) → GPU-h unmeasured (≈ 0.3 GPU-h training + ≈ 2.5 GPU-h evaluation, estimate). p_mix.py was generalised (arm names as an argument) after the gate-2 data existed; the rule logic is unchanged and reproduces the earlier P-MIX numbers exactly (C0 − C1 +0.02 [0, 0.05], nominal 0 [0, 0]).
**Fix round 1 (after audit round 0):** (a) the no-first-lift counts in round 0 (64 / 61) were wrong — recomputed from the per-episode table: ρ1 88, UNP 83, BCall 18 of 200 (results/gate2_p_mix.txt, episodes.csv); (b) p_mix.py's exclusion flag now enforces the registered competence prerequisite (both trained arms' nominal − BCall lower bound > −0.05) and prints the no-lift counts; rerun on P-MIX reproduces its numbers and its exclusion (competence retained there); (c) attached: code/ (rule, trajectory and probe scripts; train_t2.py diff since P-CONF-2), results/jobs/ (per-job episode logs, 120 files), results/jobs.jsonl (job index; pre-adoption chain, GPU-h unmeasured), results/reset_provenance.txt (all 200 (cell, task, reset) keys have identical first-step target and EE positions across the 3 arms, max difference 0.0 m; dump vs. episode target position ≤ 5e-5 m); (d) the expert control's 370 near-paired starts are inherited from E-0008's g353 run (pre-fix) and only qualify the 8-step horizon.
**Sanity checks:** no-op replay exact in gate 1 (max diff 0.0); expert horizon control qualifies (H 1.00 / 0.98); descriptive placement score vs. env success flag agrees on 296 / 300 A rows.

**Factual results:**
| | gate 1 C_plan L0 / L1 | gate 2 H orig / swap | gate 2 C | nominal-A | no certified first lift / 200 |
|---|---|---|---|---|---|
| ρ = 1 | 0.10 / 0.00 | 0.29 / 0.25 | 0.02 | 0.46 | 88 |
| UNP | 0.37 / 0.46 | 0.38 / 0.26 | 0.04 | 0.38 | 83 |
| BCall | 0.23 / 0.00 | 0.52 / 0.30 | 0.05 | 1.00 | 18 |
C_UNP − C_ρ1 = +0.02 [−0.02, +0.07]; nominal UNP − BCall = −0.62 [−0.84, −0.38], ρ1 − BCall = −0.54 [−0.74, −0.34]. Nominal competence is **not** retained in either trained arm, so the registered exclusion clause does not apply (outcome: inconclusive / recipe rejected).

```exec-report
status: done
gpu_h_used: 2.8
results_dir: experiments/E-0005/results
sanity_test_passed: true
deviations: ["compute not run through rloop job (pre-adoption chain); GPU-h estimated", "p_mix.py generalised after data (rule logic unchanged, reproduces P-MIX)"]
changed_files_outside_experiment: ["baselines/train_t2.py (--phase_src, --group_w, --early_w; committed before the fits)", "rt_gate/analysis/p_mix.py, p_mix_traj.py"]
summary: "Gate 1 fails absolute thresholds (UNP C_plan 0.37/0.46); gate 2: nominal 0.38/0.46 vs BCall 1.00, C difference +0.02 [-0.02, 0.07]"
```
