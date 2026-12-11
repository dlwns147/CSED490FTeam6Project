# E-0024 smoke manifest (code hash 40f3bcd7b44459bbab5e5bc8ce893e2c4d66cd8c003baff9e71ee50df71ccd65)
Prereg has no `role: win|kill` rows (all four rows are claim predictions): score.py returns verdict "none", checks []. The registered quantities and where they are computed:
| quantity (prereg) | computed at | scorer / units / split | smoke rows |
|---|---|---|---|
| nominal_minus_perturbed_placement / benchmark_pairs (C-0027, C-0040) | code/finalize.py:69-70 (per cell: nominal mean ok minus perturbed mean ok over draws); CI: code/score.py:121 paired_placement_bootstrap (clustered by base task), metrics.json | unit = Robot-init cell (30 in full run), no split | per_unit.jsonl, cell 270 (1 draw) |
| replicated_command_signature_tasks / qualified_benchmark_pairs (C-0037) | code/finalize.py:76-94 (rescue draws, command_limited + short command, both-sides rule), score.py:53,70 | unit = base task, value 0/1 (count in metrics.json) | rows exist, value 0 (no rescue in smoke) |
| replicated_posture_signature_tasks (C-0038) | code/finalize.py:76-94, score.py:70 (execution_limited + joint margin < 0.05 rad) | same | same |
| lift identity, secondary motion metrics | score.py:100 lift_identity, :70 opening_metrics; written to outputs.jsonl | per rollout | outputs.jsonl |
| no-op replay | code/smoke_check.py (tr rows through the 8th executed action, and whole trace) | smoke/rollouts vs smoke/replay | smoke_check.out |
Launch: code/launch.sh -> run_panel.py --gpus 0,1,2,3 on gs09 (/SSD/dl_imp_vla/rt_run_plus.sh -> rt_gate/rt_eval_exp.py; checkpoint /SSD/dl_imp_vla/ckpt/t2_ours_dagger3bcall.pt, md5 bc0799727f2345b2cd5561e375757146, same on the cluster copy). Config: libero_cfg_plus/config.yaml (in image assets), seed 5000, init0 0, E8 d2 async NFE4, noise_seed 0,1,2. Smoke: code/smoke.sh.
