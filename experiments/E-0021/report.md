status: done

# Report E-0021 — audit-1 fix (re-score only; no new rollouts, no GPU)

## Milestones
- [x] BCall rows recovered (`results/ref_g363/`, 3.8 MB)
- [x] strict re-scorer `code/score_v2.py` (rejects partial coverage and any reset/identity/schedule mismatch)
- [x] re-scored: `results/metrics.json`, `results/per_unit.jsonl`, `results/score_detail_v2.json`, `results/match_check.json`
- Smoke/launch rules do not apply (no new jobs). `python scripts/score.py experiments/E-0021` runs with no problems but returns verdict `none` (the prereg has no `role: win|kill` rows). The registered intervals are those in `score_detail_v2.json`.

## Audit 1 response
1. **Rows recovered.** The g363 folder is at `/SSD/sj_dl_imp/dl_imp_vla/rt/g363/` on gs09 (also readable from the login node at `/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/rt/g363`). It has 240 files: 4 cells (s0A, s0B, s1A, s1B) × 10 tasks × {bcall, hmr1, hmu} × (json + log). I copied the 30 `bcall_{s0A,s0B,s1A}_t*.json` files plus `g363.jobs`, `g363.sh`, `g363.done` and the 40 bcall job lines into `results/ref_g363/`. `bcall_s1B`, `hmr1_*` and `hmu_*` are not used by the prereg. `g363d` is a separate run in the same launch script: 20 jobs of the E-0010 `t2_obj_dagger3bcall.pt` checkpoint with `--seldump` (`use_s0/s1_t*`, s0A and s1A only). It is not used here. The BCall arm is `t2_obj_dagger3bcall.pt`, written 2026-12-02.
2. **Matching.** For all 150 keys (task, cell, ep) per policy, BCall and each policy agree on `xinst` A, B, swap and instr, on target, on `z0` and on step-0 target and end-effector position (`tr[0]`). The args also agree on suite, task, eps, E=8, d=2, mode=async, nfe=4, seed=9500, init0=60, v and xinst, and the task description is identical. **Mismatches: 0** (`results/match_check.json`). My first attempt used `poi` as the reset key. It failed on 45 and 52 keys because `poi` is recorded at episode end, not at reset. I replaced it with `tr[0]`. The args-level differences between arms are only the device, the output path, the port, `policy` (sp vs remote) and `ckpt`.
3. **Partial coverage.** `score_v2.py` requires all 10 tasks × 5 episodes × 3 cells in every arm and exits with code 2 otherwise. Test: with `bcall_s1A_t9.json` removed it exits 2 with "bcall: partial coverage, missing 5".
4. **Paired task bootstrap.** 20,000 whole-task draws, seed 20261201, 10 tasks, the two layouts equally weighted within a task. The point estimates are unchanged from the earlier report. The intervals are recomputed on the recovered rows.

| Row (pp, policy − BCall) | rate policy / BCall | diff | 95% CI |
|---|---|---:|---|
| π0.5 named first lift, crossed | 22% / 5% | +17 | [+4, +33] |
| π0.5 named placement, crossed | 15% / 5% | +10 | [+2, +19] |
| TurboVLA named first lift, crossed | 0% / 5% | −5 | [−15, 0] |
| TurboVLA named placement, crossed | 0% / 5% | −5 | [−15, 0] |
| π0.5 first lift, s0B / s1A | 22/10, 22/0 | +12 / +22 | [0, +26] / [0, +50] |
| π0.5 placement, s0B / s1A | 14/10, 16/0 | +4 / +16 | [0, +12] / [0, +34] |
| TurboVLA first lift and placement, s0B / s1A | 0/10, 0/0 | −10 / 0 | [−30, 0] / [0, 0] |

   The BCall reference is 5/100 for each endpoint. All five come from task 1 in s0B (named lift 5/5, placement 5/5). BCall has 0 on every other task and layout.
   **Per-task breakdown** (mean over the two crossed layouts, five resets each; order tasks 0–9): π0.5 first lift 0.1, 1.0, 0, 0, 0.1, 0, 0, 0, 0.3, 0.7. π0.5 placement 0.1, 0.8, 0, 0, 0, 0, 0, 0, 0.2, 0.4. BCall (both endpoints) is 0.5 on task 1 and 0 elsewhere. TurboVLA is 0 on every task. The π0.5 advantage rests on tasks 8 and 9 (+0.3, +0.7 first lift) and, in a smaller way, task 1 (+0.5). It is not spread over the ten tasks. Five tasks are 0 for every policy. The task-level difference rows are in `per_unit.jsonl` (`by`: task, model, setting).
   **Outputs.** First-lift class × named placement, crossed cells. π0.5: named 22 (15 placed), slot occupant 55 (0 placed), other 15, none 8. TurboVLA: slot occupant 90, none 10, nothing named. Counts are in `score_detail_v2.json`.
5. **Standard control** (s0A, 10 tasks × 5 resets): BCall 50/50, π0.5 **49/50**, TurboVLA **48/50**. The retention gate (lower bound of the paired difference > −5 pp), recorded separately per policy:
   - π0.5: diff −2 pp, CI [−6, 0], lower bound −6 → **gate not met**.
   - TurboVLA: diff −4 pp, CI [−10, 0], lower bound −10 → **gate not met**.
   The earlier "competence retained" wording is not supported by the registered gate. The rule is a lower bound, so with one BCall rate at 100% and a single seed this gate cannot be met unless the policy also scores 50/50.

## Calls
2026-12-12 · a1 audit fix: recovered BCall rows, wrote strict scorer, re-scored, wrote report · new: `code/score_v2.py`, `results/ref_g363/*`, `results/match_check.json`, `results/score_detail_v2.json`, `report.md`; overwritten: `results/metrics.json` (same values), `results/per_unit.jsonl` (new). Nothing outside `experiments/E-0021/` changed. `code/score.py` is unchanged and is still imported by `score_v2.py`.

## Deviations from the prereg
None new. The unit for the paired rows is the task (10 tasks), as the prereg's whole-task bootstrap requires. `figures/` were not regenerated.

## Problems / what a fix round needs
- The prereg predictions have no `role` field, so `scripts/score.py` returns verdict `none`. The decision rests on the intervals above.
- The retained rollouts carry one seed and one checkpoint per policy, as registered.

## Cleanup
Deleted: scratch partial-coverage test copy (scratchpad `pt/`, ~4 MB). Left on purpose: `results/ref_g363/` (3.8 MB, the audit needs it).

## PI close (2026-12-12)
- Verdict: PROMOTE (audit_2 pass; audit_1 failed for missing BCall reference rows, recovered by exec_a1). Scope (audit_2): pi0.5 higher named-first-lift and named-placement than frozen BCall on the equally weighted pair of crossed layouts, 10 LIBERO-Object tasks, 5 pinned resets, one rollout seed; neither layout alone clears zero; BC-TurboVLA no positive advantage; retention and grounding attribution open for both.
- Audit 1 finding 1: rerun (reference rows recovered, scorer rejects partial coverage, same intervals). Audit 2 finding 1: caveat — retention gates unmet for both (lower bounds -6, -10 pp); the competence figure is not regenerated and must not be cited as showing retention.
- Against published work: not comparable (LeRobot pi0.5 Object 99.0 vs ours 98.0; TurboVLA 99.8 vs 96.0; different execution / delay / reset panels).
