# Registration provenance (PI, for audit 2)
- prereg.md (revision 1) sha256 399e931428b9697a307924bbf4c66d753d68286022c6ba429ceb82909f3c42fb. `git show 8d52711:experiments/E-0035/prereg.md | sha256sum` gives the same hash: commit 8d52711 "E-0035 revision 1 after review_1", 2026-12-13 02:08:20 +0900; the file has no later commit.
- prereg.r1.md / prereg.r1.lock (sha256 31385fdf...) is the ORIGINAL design that review_1 saw (the PI's audit-1 packet note called it revision 1: that note was wrong).
- First registered data: base Slurm shards submitted in commit b90382b 02:45:05 +0900 (jobs.jsonl lines 20-21); N collection + training + eval chain2 log START epoch 1797098542 = 2026-12-13 03:02:22 +0900. Smoke runs before that are not scored.
- So revision 1 was fixed in git 37-54 minutes before any registered data; it was not reviewed before data (prereg line 17 says so) and has no prereg.lock file. The verdict of record is code/analyze2.py implementing revision 1.
