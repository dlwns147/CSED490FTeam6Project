# Site notes (for executor briefs; no secrets here)

## all sites
- Pi 5 + Hailo-8L: access values only in untracked pi.env (never print / commit). One board job at a time. Pi may be modified freely (D-017, D-019: back up originals, log each change); each experiment deletes its unneeded files on the Pi and servers when it ends (D-019).
- Never use pgrep/pkill -f patterns that match your own shell; kill by PID. No `cd /SSD.. &&` compound commands.
- Stats: task/family-cluster bootstrap, 20k draws, seed 20261201; preregs sha256-locked (prereg.lock).
- Commits: as dlwns147 only, no AI co-author trailers. Repo is PUBLIC.
- Environment: everything runs inside the actquant image (python /opt/conda/bin/python, torch 2.5.1+cu121, LIBERO / -Plus / -PRO, MuJoCo EGL); `source scripts/renv.sh` sets EGL / MuJoCo / HF paths under /SSD/dl_imp_vla, which every site provides at that same path.
- Per-experiment working files go under /SSD/dl_imp_vla/work/<E>/ (inside every image / container); process/site_cleanup.sh removes them once the experiment is closed.

## gsai-login-2
- Login node: no GPU, no heavy CPU / disk work here (use a Slurm job or gs09). Codex read-only sandbox works here (plain kit `cx`).
- Slurm: `sbatch -p RTX3090,RTXA5000 --gres=gpu:N -J pi_<E>-<run> cluster/job.sbatch <cmd...>` runs <cmd> inside the Singularity image with /data-store1/leesangjun/dl_imp_vla/ssd bound to /SSD and this checkout bound to /NAS/SJ/POSTECH/dl_imp/project; node scratch /local-data; max 3 days per job; this project's RTX3090 + RTXA5000 GPUs <= 4 in total (D-013, D-014).
- gs09: `ssh gs02-gs09 docker exec -e IS_SANDBOX=1 dlimp bash -lc '<cmd>'`; check the GPU is free (nvidia-smi) before using it: other users share gs09.
- /login2-data quota: 500 GB and a 200k soft file limit (already exceeded): assets and caches go to /data-store1/leesangjun.
- Compute nodes have their own ~/.ssh (not the login node's): ssh from a job uses -F /data-store1/leesangjun/dl_imp_vla/ssh_config (aliases gs02-gs09 etc.).

## gs09-dlimp
- If ssh to gs09 hangs: test `ssh -o ControlPath=none gs02-gs09 uptime`; if that works, the ControlMaster mux (~/.ssh/cm, ControlPersist) is hung: find its pid with `ps -u $USER -o pid,cmd | grep "\[mux\]"` (socket name = sha1 of "<login host>10.2.2.922022acp_user") and kill that pid only. 12-12 21:00-21:26 lost to this; gs09 itself was up.
- Updating the run checkout: dlimp has no GitHub key and plain ssh git trips safe.directory; pull via gs11: `ssh gs02-gs11 docker exec actquant git -C /NAS/SJ/POSTECH/dl_imp/project pull -q --ff-only` (same /NAS share).
- Run checkout /NAS/SJ/POSTECH/dl_imp/project (network disk, CIFS): code and small results only; large or many-file outputs go to /SSD/dl_imp_vla/<E>/ and are copied home at close.
- gs09 root disk and /SSD are ~80% full and shared: delete task-only files at close.
- Code sync (the login checkout is not visible on gs09): edit code in the login checkout, then copy it with `rsync -a experiments/<E>/code/ gs02-gs09:/SSD/sj_dl_imp/dl_imp_vla/work/<E>/code/` (host path; inside dlimp it is /SSD/dl_imp_vla/work/<E>/code). Run there; copy small results back with rsync into experiments/<E>/results/. Shared repo helpers (scripts/, src/) are read from the gs09 run checkout /NAS/SJ/POSTECH/dl_imp/project (the PI keeps it pulled); a helper you change goes to the PI as a note in report.md, not a silent copy.
- gs09 /SSD has ~190 GB free: keep any one experiment's work dir under 30 GB.
- D-020 (2026-12-13): at most 2 concurrent model calls of this project on gsai-login-2: scripts/kit.sh exports RLOOP_MAX_CALLS_PROJECT=2 (kit.sh is a kit copy: reapply this line after every kit upgrade).
