# Sites
<!-- One block per machine or container the project runs on (PROCESS.md, "Moving to another site"). The hook prints
the block of the machine the session runs on (scripts/sites.py). Only machine facts here; research state stays in the
other files. Public repository: no addresses, user names, ports or keys here (ssh aliases only). -->

## gsai-login-2  gsai-login-2.gsai
- Session opened at: /login2-data/leesangjun/SJ/POSTECH/dl_imp/project (PI since 2026-12-12, D-011)
- Project root: /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
- Claude binary: auto
- Compute: dedicated: gs09 GPUs 0-7 (RTX 3090 24 GB) via ssh alias `gs02-gs09`, inside the container `dlimp` (image
  actquant:261212slim), used first; a GPU another user holds at launch is not ours that time. Shared: Slurm partitions
  RTX3090 and RTXA5000 (24 GB; D-014), image /data-store1/leesangjun/dl_imp_vla/img/actquant_261212.sif (Singularity). Never another
  GPU or partition.
- CPU partition cpu-max10 (qos nogpu) is allowed for file copies only (D-026).
- CPU jobs: gs09 container `dlimp` (64 cores) for analyses, tests and builds; `sbatch -p cpu-max10 -q nogpu -c 8 --mem 16G -t 30 <script>` only for file copies until the user widens D-026.
- Shared queue: RTX3090 + RTXA5000 together at most 4 GPUs of this project queued or running at once (D-013, D-014; jobs named `pi_*`; submit with `-p RTX3090,RTXA5000`)
- Board: Pi 5 + Hailo-8L, reachable from this node, gs09 and Slurm RTX3090 nodes (checked 2026-12-12); access
  values in the untracked pi.env of each checkout; one board job at a time (D-006).
- Assets: /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla (cluster copy; that ssd/ folder is bound to /SSD inside the image, HF cache in ssd/huggingface); gs09 copy at
  gs09:/SSD/sj_dl_imp; full set (305 GB) stays on gs11:/SSD/dl_imp_vla until no longer needed. Never > 1 GB under
  the project root (/login2-data quota 500 GB, file-count quota already over its soft limit).
- Template clone: /login2-data/leesangjun/SJ/ai-research-loop-template
- Call limit (D-020): start the session with `export RLOOP_MAX_CALLS_PROJECT=2` (read by scripts/slots.py since kit 14b8358)
- Site notes: process/site_notes.md "## gsai-login-2"
- Probe: process/site_status.gsai-login-2.sh

## gs09-dlimp  dlimp 46b9340cfd1f
- Template clone: /NAS/SJ/ai-research-loop-template
- Claude binary: auto
- Download: on this container directly (gs09 has network and GPUs; SSD 93% full, check space first)
- Runs only (no PI session here); started from the login node by ssh.
- 2026-12-18: PI session runs here while gsai-login-2 / Slurm are unreachable (user). GitHub key present (push/pull work; github.com added to known_hosts). No codex CLI here: every Codex seat (readings, consults, decision reviews, reviews, audits) goes to a fresh Claude Opus subagent (deviation noted in each prereg). NVML failed twice on 12-18 (docker restart dlimp restored it); at about 06:49 the user applied a fix and restarted. Fix as given by the user: on the gs09 host add `"exec-opts": ["native.cgroupdriver=cgroupfs"]` to /etc/docker/daemon.json, then `sudo systemctl restart docker` (can stop other containers on that server: agree a time with its users), so systemd no longer resets the container's device permissions. If NVML fails again, check the driver with `docker info | grep -i cgroup` on the host. work/E-0035 was already missing here before the first restart (cause unknown).
- Board access works from this container (checked 2026-12-18 17:30 board time): pi.env + the key it names in ~/.ssh; board idle, 50 C, not throttled, Hailo device present, SD card 89% full (3.2 GB free).
- Project root (run checkout): /NAS/SJ/POSTECH/dl_imp/project (pi.env there, untracked). Update before a run: `ssh gs02-gs11 docker exec actquant git -C /NAS/SJ/POSTECH/dl_imp/project pull --ff-only` (dlimp has no GitHub key).
- Slurm smoke 2026-12-12 (jobs 1756614, 1756726): torch sees the RTX3090 in the SIF; LIBERO spatial env resets and steps with EGL via cluster/smoke_sim.py.
- Smoke 2026-12-12: torch 2.5.1 sees the 3090; env / env_pro / env_plus (with the MAGICK_* vars of rt_run_plus.sh) import LIBERO; a LIBERO-Plus env resets and steps with EGL rendering. Python envs are venvs inside the assets (/SSD/dl_imp_vla/env*/bin/python), not the image's /opt/conda.
- Compute: local GPUs 0-7 (CUDA_VISIBLE_DEVICES); no Slurm here
- Container: docker run -d --name dlimp --gpus all --ipc=host --shm-size=64g --init --security-opt seccomp=unconfined --security-opt apparmor=unconfined -e IS_SANDBOX=1 -v /NAS:/NAS -v /SSD/sj_dl_imp/dl_imp_vla:/SSD/dl_imp_vla -v /SSD/sj_dl_imp/huggingface:/SSD/huggingface actquant:261212slim sleep infinity
- Assets: gs09 local /SSD/sj_dl_imp/{dl_imp_vla,huggingface} (~110 GB), mounted at /SSD/dl_imp_vla and /SSD/huggingface inside the container (same paths as on gs11, so board chains and scripts/renv.sh run unchanged). Not on the NAS: CIFS cannot hold the 1,861 symlinks (HF cache) and 950k files are too slow there.
- Site notes: process/site_notes.md "## gs09-dlimp"

## gs11-actquant  actquant
- Retired 2026-12-12 (D-011): PI and runs moved to gsai-login-2 / gs09 / Slurm. Old checkout /NAS/SJ/POSTECH/dl_imp/project
  (now the gs09 run checkout); full assets gs11:/SSD/dl_imp_vla. The container lacked --init and the security
  options (Codex ran through scripts/agents/codex_ro.sh there).
