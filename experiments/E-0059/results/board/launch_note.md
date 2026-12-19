# Board run launch (2026-12-19, PI)
- S2 gate met: dev70 ratio 2.15 (both lower bounds above 1), success 62 vs 59 of 70.
- Runs on gs09 instead of Slurm: compute nodes cannot read the Pi key. Same block script; only the GPU number differs (GPU 0 there is another user's). Launcher `code/p9_board_gs.sh all`; its dry block passed the block check.
- E-0058 p9 (simulation) shares gs09 during the first blocks; load per episode is in `eps/*.load`.
