# Smoke, base arm on Slurm (call 3)
- Run E-0035-basesmoke2-s0 (Slurm 1765475, n27, 1 GPU): F3 v10, task 0, 2 episodes (init 0,1, seed 8000), base t2_ours_para_t.pt, flags as code/slurm_base_gen.py. Log: results/smoke_base_F3_t0.log.
- Result: exit 0, 1105 s total; both episodes ran to the 1200-step cap without success (ok False, t 1200, t_lift 51 / ~, first close at step 40 / 37); json written with rows, trace (1200 steps), target/receptacle final poses.
- First attempt (E-0035-basesmoke-s0, 1765474) was cancelled: its --out path was a host path the container cannot see; fixed in slurm_base_gen.py.
- Not smoked: F2 d8t and static shards (same flags as call 2's gen_jobs.py eval/reg); they start in the later waves of the chain (see report).
- Wall time per failing F3 episode: ~485 s in this smoke (n27); in the full run the first episodes on other nodes took ~2 min.
