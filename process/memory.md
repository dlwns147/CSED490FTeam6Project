# Project memory
<!-- The project's own memory: travels with git (templates/memory.md). One line per item, newest last, <= 3 KB. -->

- (2026-12-07) lesson: the user stopped all work twice (12-06); nothing restarts without the user's explicit go (D-008).
- (2026-12-07) pointer: engine-era history in archive/engine/; main results page docs/PI_RESULTS.md; claims knowledge/claims.jsonl.
- (2026-12-12) pointer: same asset paths everywhere (/SSD/dl_imp_vla inside every container / image), so board chains (rt/g3xx.sh) and scripts/renv.sh need no per-site edits.
- (2026-12-12) lesson: the gs11 container held a 62 GB delta (pip installs, HF cache) on top of actquant:260804; the old tar lacks the LIBERO env, so actquant:261212 was committed from the live container, then slimmed (actquant:261212slim, /NAS/SJ/actquant_261212.tar): pip / HF / IDE caches (other projects' data) and credentials removed. Images carry only the environment; data is mounted (user 12-12).
- (2026-12-12) preference: the user wants an hourly progress report and kit update (D-011); replies in Korean, files in English.
- (2026-12-12) lesson: /NAS (CIFS, nounix) cannot store symlinks (HF cache) and is slow for many small files: never mount assets from it; use local disk (gs09) or /data-store1 (Slurm).
- (2026-12-12) lesson: the base LIBERO env (/SSD/dl_imp_vla/env) had no libero/libero/assets in the staged copy; LIBERO silently downloaded 408 MB to ~/.cache/libero per container / node. Fixed by copying assets into the configured path on gs09 and /data-store1; a 'Fetching 586 files' line in a job log means the asset path is missing again.
- (2026-12-12) lesson: runs writing results into the gs09 run checkout (/NAS/SJ/POSTECH/dl_imp/project) block later 'git pull' once those results are committed from the login copy. 12-12 fix: stash 'gs09-run-artifacts-E0020-E0024-1212' + moved 801 untracked files to /NAS/SJ/dl_imp_gs09_untracked_1212/files2.tar (delete both after 12-19 if unneeded). Runs should write under /SSD/sj_dl_imp/dl_imp_vla/work/<E>/ instead.
- (2026-12-12 17:35) kit 39a5eb1 -> e8b9708 applied: Codex astra only for scouts/gates/decisive audits, sol for reviews/other audits/repairs/checks; Claude Sonnet for scout repairs (cls/clsr); executors sonnet-low for no-code calls.
- (2026-12-12 19:25) kit e8b9708 -> fc5435a: preregs of hardware-bound runs add '- Runs on: <target>'; per_unit rows carry ran_on from the runtime; score.py refuses mismatches. For board runs the target is the Pi (ran_on from pi_ms / Pi server reply), not the scene host.
