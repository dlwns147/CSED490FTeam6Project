# E-0028 smoke manifest (code hash 51ecad40ab97a2de3a20e42e12592788c6f066e363265395079e2e54feaaaff0)
Prereg has no `role: win|kill` rows (three claim predictions): score.py returns verdict "none", checks [] (score.out). The registered values come from results/metrics.json.
| quantity (prereg) | computed at | scorer / units | smoke rows |
|---|---|---|---|
| teacher_signed_heading_error_perturbed / teacher_perturbed_starts (C-0043) | heading: code/fc_query.py:18 heading_rec; per cell mean over 3 seeds: code/finalize.py:91; mean + base-task-clustered bootstrap CI: finalize.py:109-111 | unit = Robot-init cell (30), metrics.json | cells 270, 291 (6 rows each) |
| bcall_signed_heading_error_perturbed / bcall_perturbed_starts (C-0037) | same, finalize.py:92 | same | same |
| teacher_student_heading_sign_agreement_rate / paired_reset_states (C-0043) | finalize.py:93 (majority sign over 3 seeds per model; 0 if either majority is 0), CI finalize.py:115 | same | same |
| secondary: saturation rate, nominal values, delayed window (plan[2:10]), divergence delta-delta | finalize.py:94-101, 112-117 | same | per_unit.jsonl |
| sanity (a) no-op replay | code/finalize.py:20 replay_check (student plan[2:10] = actions the d=2 async rollout executes, vs E-0024 rollout trace tr[:,12:15]); tolerance 5e-5 (records are rounded to 4 decimals) | cells with an E-0024 record | results/smoke/sanity.json |
| sanity (b) teacher nominal | finalize.py:123 | all cells x 3 seeds | sanity.json |
| sanity (c) synthetic +x offset | fc_query.py:74-81 (hand driven +0.1 m with OSC), finalize.py:127 | held-out task 271 | cells/synth_t271.json |
| sanity (d) pair isolation | fc_query.py:69 (max object-body shift after the arm substitution, arm q delta), excluded in finalize.py:63 | per cell | cells/*.json iso |
Conventions (frozen in fc_query.py header): heading = atan2 of the summed xy of plan[0:8] (action xy = world xy, checked by the synthetic drive: +x action moved the hand +x); target = hand -> the first free object of interest (the black bowl); offset d = hand_pert - hand_nom; sign s = sign(cross(u_nominal, d)); signed error = s * wrap(theta_chunk - theta_target(hand of that pose)).
Student query = P.plan(o, o) at torch seed A.seed+ep+1000003*ns, as rt_eval_exp.py does at t=0 (same obs, same history). Teacher = serve_pi05_seed.py (copy of serve_pi05.pre_vel.py + per-request torch seed), chunk[:16] stored.
Launch: code/launch.sh -> code/full.sh on gs09 (GPU 6 teacher server port 10461, GPU 7 student; run_cells.py --par 3 over the 30 cell ids in the E-0024 panel, then the synthetic cell 271) -> code/rt_run_fc.sh -> code/rt_eval_fc.py (copy of rt_gate/rt_eval_exp.py with --firstchunk hook at line 473). Smoke: code/smoke.sh.
Checkpoints: student /SSD/dl_imp_vla/ckpt/t2_ours_dagger3bcall.pt (same as E-0024, md5 bc0799727f2345b2cd5561e375757146 recorded there); teacher /SSD/huggingface/lerobot/pi05_libero_finetuned (model.safetensors 7473096344 bytes). Configs: libero_cfg_plus (renv + rt_run_fc.sh), seed 5000, init0 0, E8 d2 async NFE4.
