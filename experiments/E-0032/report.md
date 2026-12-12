status: infeasible

# Report E-0032

## Milestones
- [ ] code written — not started (blocked at step 1, before any code)
- [ ] sanity test / smoke / full run — not run

## Why infeasible (prereg as written cannot run)
The prereg's comparator and the starting point of arms C and R is `t2_ours_para_t` evaluated on LIBERO-10. That checkpoint is a **Spatial-suite head**, not a LIBERO-10 head:
- Evidence: `/SSD/dl_imp_vla/ckpt/t2_ours_para_t.pt` on gs09 (read with torch.load, 48 MB, dated Dec 2) has `suite='spatial'`, `state_dim=8`, `feat='x4dn3'`. The LIBERO-10 BCall head `ckpt/t2_l10_dagger3bcall.pt` has `suite='ten'`.
- Its training (E-0019, `rt_gate/spatial_lang_split.json`, "from Spatial BCall") used Spatial rows plus Spatial paraphrase data only. E-0029 evaluated it only on the 210 LIBERO-Plus Spatial cells.
- The board 62.9 vs pi0.5 81.0 on LIBERO-10 in the prereg's "Why" belongs to the LIBERO-10 BCall head (docs/PI_RESULTS.md Q-Pi35), not to `t2_ours_para_t`. No recorded LIBERO-10 number for `t2_ours_para_t` exists in the files I read (E-0019, E-0029 report, docs/PI_RESULTS.md).
- I did not run it on LIBERO-10. A head that never saw LIBERO-10 scenes or instructions is not a usable starting point for distillation and not a meaningful comparator.
- Consequence: step (1) baseline would measure a Spatial head on LIBERO-10, and step (3) "train C and R from t2_ours_para_t" would fine-tune a Spatial head on LIBERO-10 data, which is a different experiment from the one registered (it would also not be "the method in use" on LIBERO-10).

## Smallest change that would fix it (PI decision; prereg and lock untouched)
One of:
1. **Re-base on the LIBERO-10 head**: comparator and start = `ckpt/t2_l10_dagger3bcall.pt` (LIBERO-10 BCall, x4dn3, same head architecture). Recorded sim number 57.1 (Q-Pi35). The paraphrase data is dropped (or re-added by retraining), so "keeping the paraphrase data" in recipe step (4) needs a rewording.
2. **Build a LIBERO-10 paraphrase head first** (E-0019 recipe with `train_t2.py --suite ten` or `--suite all`, `--task_text_raw 1`, `--hist_fix 1`, 8000 updates) and use it as comparator and start. Costs one more training run before stage S, within the 12 GPU-h cap.

Pipeline I found for reuse once the base is fixed (nothing run or changed):
- Training: `baselines/train_t2.py` (`--suite ten`, `--dagger "<npz globs>"`, `--group_w`, `--early_w`, `--hist_fix 1`, `--init_ckpt`, `--iters`, `--task_text_raw`), example launch `experiments/E-0010/results/g363.sh`.
- Teacher serving and episode collection: `baselines/serve_pi05.py` plus `rt_gate/rt_eval_exp.py` via `/SSD/dl_imp_vla/rt_run_plus.sh` (as in rt/g375.sh on gs09). Recovery segments (rewind and run pi0.5 from a failure state) have no existing script; it would be new code on top of rt_eval_exp.py.
- Resources: gs09 GPUs 0-7 all idle (3 MiB used each); Slurm lanes idle (0 of 4 used), checked with `scripts/watch.py --lanes`.

## Calls
2026-12-12 · read prereg, E-0019/E-0029/E-0010 records, gs09 checkpoint metadata and rt scripts; found the suite mismatch; wrote this report. Files changed: experiments/E-0032/report.md, experiments/E-0032/results/ (empty dir). Nothing outside experiments/E-0032/ changed. No job launched (jobs.jsonl has only the setup line).

## Breakdown and outputs
None (no run).

## Deviations from the prereg
None executed.

## Cleanup
Nothing created besides report.md and an empty results/ dir; no files on gs09 or Slurm.
