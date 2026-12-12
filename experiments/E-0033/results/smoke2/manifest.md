# Manifest (call 2)
- Cells: F1 v15 TV/PI0; F1 v25 L0/SAT/TV/PI0; F2 (t*=26, 8 cm) L0/SAT. F1 v15 L0/SAT are reused from the first screen (results/full_raw).
- Job list: code/gen_jobs2.py; runner code/rt_eval_e33b.py (built by code/make_runner_b.py from rt_eval_e33.py); pool code/pool2.sh; servers code/servers.sh; launch code/launch2.sh (run_screen2.sh).
- Success scorer: analyze.py rows (ok = env success; F2/F1 per-episode). Contrasts: analyze.py boot_diff (selection.md "Deployment contrasts" section). TV = serve_turbovla2.py (official stats), E 12, d 24 sync; PI0 = serve_pi05.py, E 8, async, delay 2/3 steps (p 0.586/0.414).
