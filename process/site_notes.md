# Site notes (for executor briefs; no secrets here)
- GS11: 4 GPUs, ours; free them after jobs. Conda/renv: scripts/renv.sh. Large assets: /SSD/dl_imp_vla (board chains in /SSD/dl_imp_vla/rt/g3xx.sh).
- Pi 5 + Hailo-8L: access values only in untracked pi.env (never print/commit). One board job at a time. No installs on the Pi.
- Codex: bwrap sandbox fails on GS11 -> use `cx` from scripts/kit.sh (site override -> scripts/agents/codex_ro.sh, secret-scanned stdin pack). Re-apply the override after kit updates.
- Never use pgrep/pkill -f patterns that match your own shell; kill by PID. No `cd /SSD.. &&` compound commands.
- Stats: task/family-cluster bootstrap, 20k draws, seed 20261201; preregs sha256-locked (prereg.lock).
- Commits: as dlwns147 only, no AI co-author trailers. Repo is PUBLIC.
