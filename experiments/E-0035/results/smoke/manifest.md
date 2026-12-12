# E-0035 smoke manifest (prereg revision 1)

Registered quantities and where they are computed (code/ in this experiment; copied to gs09 /SSD/dl_imp_vla/work/E-0035/code):
| quantity / rule row | computed at | scorer, units, split | smoke rows carrying it |
|---|---|---|---|
| F3 v10 success at 60 s per episode (ok within 1200 env steps incl. holds) | rt_eval_e35c.py (episode loop; `ok`, `t_ok`, `t` in rows) -> analyze2.py:11-27 `load`, :27 `succ` | per_unit.jsonl metric `success_60s`, group `F3_v10|{base,N}`, unit `F3_v10_t{task}_i{init}`, by {family,setting,arm,task,init,phase} | results/smoke/per_unit.jsonl (task 0, init 0-1) |
| N - base on F3 (point, 95% interval) | analyze2.py:29-37 `boot` (task-cluster bootstrap, 20k draws, seed 20261201, percentile 2.5/97.5), :39 `P` | verdict_record.json `primary_F3_N_minus_base` | results/smoke/verdict_record.json |
| static regression N - base (success within the 220-step cap) | analyze2.py:27 `succ` (ok and t_ok <= 220 for REG_static), :39 `G` | metric `success_static_220`, group `REG_static|{base,N}` | per_unit.jsonl |
| WIN / KILL / INCONCLUSIVE | analyze2.py:40-41 | verdict_record.json `decision` | known_answer/{WIN,KILL_null,KILL_regression,missing_half} |
| missing cell -> failure for that arm | analyze2.py:24-26 `cells` (FAIL row), listed in verdict_record.json `missing_cells`; one re-run: run_all2.sh runs pool2.sh twice | | known_answer/missing_half |
| labels at decision points; queries, labelled states, label wall time | rt_eval_e35c.py:668-671 (`wm` = 1 at one step per decision, `qt` ms per query) and the np.savez at :1129; collect_stats.py | collect_stats.md/json per family and task | results/smoke/train_collect_stats.txt (8 episodes: labelled states = ninf per episode) |
| training rows without labels never sampled | train_t2_e35.py:116 (WMs), :225 (WMs.append), :274-277 (group weight fw*wm/sum(wm)) | train.log line `E35 labelled rows in group 553 of 4405` | train_collect_stats.txt |
| descriptive: F2 d8t N - base, TurboVLA / pi0.5 on overlapping seeds, failure phase, throughput | analyze2.py:44-52 -> descriptive.json, report_tables.md | | results/smoke/descriptive.json |

Launch commands (smoke, gs09 dlimp GPUs 4-7): code/smoke2.sh (teachers on ports 10504-10507 via serve_pi05_mt.py; 8 collection jobs F2/F3 tasks 0-3 x 1 episode, init 20; train_N2.sh 30 iterations; eval N via gen_jobs2.py eval/reg --smoke), then code/smoke_base2.sh (base through the same eval jobs). Full chain: code/launch2.sh -> code/run_all2.sh.
Configuration files loaded: /SSD/dl_imp_vla/turbo_ft/bcall_text_para.json, dagger_r[12], dagger_bcall_Sp, dagger_sp_para (copied from gs11 this call), turbo_ft/spatial_meta.npy (copied), t2_ours_para_t.pt (init and base), E-0034 raw rows experiments/E-0034/results/raw (TV, PI0).
