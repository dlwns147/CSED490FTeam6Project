# Continuing the project on a Slurm GPU cluster

The project started on GS11, a single server with 4 GPUs. This folder holds what a fresh checkout needs on a Slurm cluster.
State lives in `RESEARCH.md` (Now / Queue), `process/directives.md` and `decisions.jsonl`. A new PI session reads these files and does not need any chat history.

## 1. Checkout + kit (once)
```bash
git clone git@github.com:dlwns147/CSED490FTeam6Project.git project && cd project
git clone git@github.com:dlwns147/ai-research-loop-template.git ../ai-research-loop-template   # private
bash cluster/bootstrap.sh ../ai-research-loop-template     # copies kit (git-ignored), applies site override, installs hook
```
Then edit the `project:site` block of `CLAUDE.md`:
- Project root
- Claude binary
- Compute: partition / account / GPU limit
- Assets

Commit that change as a normal edit.

## 2. Environment
- Python env with LIBERO / LIBERO-Plus / LIBERO-PRO and MuJoCo (EGL, headless). `scripts/renv.sh` sets the EGL / MuJoCo / HF variables. It uses GS11 paths, so set `ASSETS` and edit it.
- GS11 builds EGL from `/SSD/dl_imp_vla/gl`. On a cluster node with an NVIDIA driver, `MUJOCO_GL=egl` usually works without it.

## 3. Assets (from GS11 `/SSD/dl_imp_vla`, 305 GB total; copy only what the queue needs)
| need | path | size |
|---|---|---|
| deployed heads, HEF, Pi servers | handover/ | 4.7 GB |
| checkpoints (BCall, paraphrase heads) | ckpt/ | 15 GB |
| LIBERO / -Plus / -PRO envs | env/, env_plus/, env_pro/ | 8 GB each |
| training data (LeRobot) | data/ | — |
| encoder features cache | feat/ | 34 GB (regenerable) |
| board chains + job lists | rt/ | 6.9 GB (scripts small) |
| baselines (π0.5, TurboVLA) | baselines/, turbo_ft/ | 15 GB / 118 GB (only for E-0021) |

Example: `rsync -a gs11:/SSD/dl_imp_vla/{handover,ckpt,env_plus} $ASSETS/`

## 4. What runs where
- **GPU work** (training heads, sim evaluation, analysis) goes through `sbatch cluster/job.sbatch <cmd…>`. Never take GPUs outside your allocation.
- **Board work** (the Pi 5 + Hailo-8L) runs as one job at a time from a host that can ssh to the Pi, for example a login node or GS11.
  - Access values stay in an untracked `pi.env`. Copy it by hand, never via git. It sets the Pi host, port, user and key.
  - Check from a compute node that the Pi is reachable. If not, run the board chains (`/SSD/dl_imp_vla/rt/g3xx.sh` style) on the login node with `nohup`, or keep them on GS11.
  - Board chains hard-code GS11 paths (`/SSD/dl_imp_vla`, the project root). Edit them per site.
- **Codex** reviews read a secret-scanned stdin pack: `scripts/agents/codex_ro.sh` via `cx` in `scripts/kit.sh`. The Codex CLI must be installed and logged in on the host that runs it.

## 5. Resume
Open Claude in the project root; the SessionStart hook prints `# Resume`.
- The project is **stopped** (D-008) until the user says resume.
- Next after resume: E-0029 (paraphrase head on all 210 fresh LIBERO-Plus cells on the board). The restart command is in RESEARCH.md Now.
- Open decisions: Q-001..Q-004 in `decisions.jsonl`.
