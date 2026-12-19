# Process changelog

- 2026-12-02: adopted the PI's ai-research-loop-template: CHARTER.md, STATE.yaml, rloop.json, knowledge/ (claims, graveyard, literature refs + matrix), experiments/E-NNNN (hash-locked preregs + audit.json), process/ (directives, changelog, retros). Engine vendored to rloop/ but git-ignored (private template). `cycle` not used (Codex sandbox unavailable on GS11; secrets); the two-agent phases A/B/C/D are run through scripts/agents/codex_round.sh. Existing QUEUE.md / REVIEW.md / PI_RESULTS.md stay as the narrative log; the ledger is the source of truth for claim status.
- 2026-12-02: verification on GS11 — template pytest 30/30 + smoke PASS; stock Codex read path FAILS here (sandbox cannot start; Codex answered without reading) → rloop.json agents.codex.read_cmd = scripts/agents/codex_ro.sh (stdin pack + Pi-secret guard; negative test exit 2); `file` is not installed (adapter uses grep -I); engine requires outfiles inside the root; STATE gpu_h_cap must be numeric (base_info arithmetic). Ledger backfilled: 10 claims, 13 graveyard entries, 9 refs (8 verified first pass, 1 title corrected), E-0001…E-0008 retro-registered with sha256 locks. First real engine iteration (S3 on C-0005/C-0006, usd_cap 25) launched.
- 2026-12-02: engine patch — experiment bundles keep results/jobs/*.log (stock copy ignored *.log, hiding the job logs that audit.md requires); template pytest 30/30 with the patch. train_t2.py: --hist_fix (Codex audit of E-0005 found DAgger history crossing episode/file/phase boundaries) with an in-run index assertion. E-0009: C-0003 robust to the bug; magnitudes bug-affected.
- 2026-12-02: merged the template update 97f7a38 (history views: HISTORY.md, process/report.html, `rloop history/show/diff/report`) into the vendored engine, keeping the local keep_logs patch (loop.py hunks applied with a 2-line offset); template tests with the merged loop.py: pytest 34/34, smoke PASS; HISTORY.md generated (committed), report.html local (gitignored).
- 2026-12-02: merged template updates dbd8c07 + 8083dda (PI briefs per iteration -> iterations/<N>/brief.md, RESEARCH.md overview rewritten in S3/S4/S8, `human_language` for PI-facing text, 'write every document for an outsider' rules in prompts/_common.md, checker rejects unreadable/overstated briefs); local keep_logs patch kept (loop.py patched cleanly); rloop.json human_language = en; template pytest 37/37 + smoke PASS with the merged loop.py; rloop validate OK. Same outsider-readability rule adopted for Claude's own QUEUE / REVIEW entries.
- 2026-12-02: merged template update de9ea09 (idea lineage graph + hypothesis board + per-iteration change line in HISTORY.md / report, `rloop flow`, periodic digests every digest_every=5 iterations via one model call); keep_logs patch kept; template pytest 39/39 + smoke PASS; rloop validate OK.
- 2026-12-02: merged template updates 2d1d0cb..144c496 (one-screen HISTORY.md + history/{chapters,ideas,records}.md, per-problem idea graphs, research threads with a model-managed work queue: split / priority / coordinate every 5 decisions, `rloop thread …` overrides; no truncation in history views); keep_logs patch kept (loop.py patch applied cleanly); template pytest 46/46 + smoke PASS; rloop validate OK. Threads stay idle here until the engine budget is reset (blocking cost cap).
- 2026-12-02: merged template updates e09176e..5855ed1 (idea engine ↔ experiment engine via FIFO experiment queue: up to 3 preregistered tickets per S1/S6 synthesis, S8 analyses its inbox and may cancel pointless tickets; PoC one-pagers with figures; usage accounting; English by default); one conflicting loop.py hunk (S8 results_inbox copy) merged by hand onto the keep_logs patch; template pytest 52/52 + smoke PASS. Configured for parallel idea search per PI request: threads.exec_slots 2, max_concurrent_calls 4/4, backlog 8, budget usd_cap 150; escalation resolved with --next S2; cycle launched.
- 2026-12-02: merged template update 0b7b904 (per-job model + effort routing, rloop/models.py; lean bundles). Codex adapter now forwards {model_args} (codex exec -m <id> -c model_reasoning_effort=<e>); verified the three Codex tier ids answer on this account and an engine Codex vote call routes to the vote model (metrics record the model). Template pytest 54/54 + smoke PASS with the merged loop.py.
- 2026-12-02: merged template routing refinement 58d1267..590f66d (Codex follows Claude's tier and effort per job; Codex-only jobs: audit astra/medium, pre-run check sol/low); pytest 54/54.
- 2026-12-02: merged template update b94fb78 (fewer, lighter calls: re-tiered jobs, each model cross-reviews only the other's answer, round-1 votes written inside synthesis / faithfulness check, block reminders, engine pre-checks a run before the Codex audit); keep_logs patch kept; pytest 56/56 + smoke PASS; engine restarted on it at the next decision boundary.
- 2026-12-02: merged template updates 65950ef..a11e7ee (unified cycle S0 → S2 → P/D/A with migration of S1–S8 threads, solo stages with review gates and counter-proposals, blind analysis gate, main as scout, escalate-on-failure model tiers, idle rules); upstream loop.py taken whole and the keep_logs patch re-applied; template pytest 61/61 + smoke PASS; rloop validate OK. PI resumed the process: E-0022 cancelled, cap 200 USD, engine restarted; hourly cron and E-0029 restarted.
- 2026-12-12 · kit 563c2e4 -> 11ecda5; site moved GS11 -> gsai-login-2 / gs09 / Slurm RTX3090 (D-011); CHARTER restructured (1.1-1.4, goal_sources G-0..G-3); D-001/D-002 -> goal sources, D-005/D-007/D-009/D-010 retired.
- 2026-12-18 · kit 463b2d9 -> 14b8358: PROCESS.md, prompts/, templates/, hooks/, scripts/ copied whole (old copies: reference/engine/kit_before_cfdb038_261218.tgz); CLAUDE.md rebuilt; Now in the new format; kit.json "machine": false because the installer changes ~/.claude, ~/.ssh and crontab and the user has not been asked; scripts/directives.py left uncommitted (Q-003).

## 2026-12-18 kit 14b8358 -> 0e782c0
PROCESS.md, score.py (composite rule rows), watch.py (UNASSESSED), templates; CLAUDE.md one sentence. No derivations here to assess.

## 2026-12-18 kit 0e782c0 -> 60bae6b
Cycle lines in Now; Advances: in probe briefs; strategy review reminder.

## 2026-12-18 kit 60bae6b -> 150d34c
Model tiers for derivations, framing check; nothing to migrate here.

## 2026-12-18 kit 150d34c -> a7c87c6
Contribution on Cycle lines and contest briefs; framing source for derivations; session_check.py for the move.
## 2026-12-19 kit 2ab9032 -> cd42527
scripts/slots.py (54cc121): over the load limit a call starts while the CPUs are measured under 50% busy. Our issue 261219-1431; the E-0059 p6 reading had waited 66 min on an idle machine, was ended by pid and restarted 14:40.
## 2026-12-19 kit cd42527 -> f4770b9
Cheaper executors and plans, retry briefs name the cause, marks on goal_sources entries, track needs a pid. The project's limit of 2 concurrent calls stays (user directive).
## 2026-12-19 kit f4770b9 -> 1f9aab4
Scripts and prompts of the idea cycle copied; not switched on (the trial names two other projects, kit.json has no `idea_cycle`).
## 2026-12-19 kit 1f9aab4 -> 5399cae
Shorter probe briefs after 19:00; plan line read at its first branch (our issue 261219-1814). The optional Gemini slot stays off (kit.json has no `gemini`).
- 2026-12-19 19:42: kit 5399cae -> 205e903 (PROCESS.md, prompts/idea_select.md, scripts/kit.sh, idea.py, idea_cycle.sh; local copies equalled the old version).
- 2026-12-19 20:41: kit 205e903 -> 711ef92 (PROCESS.md, 6 scripts, prompts/idea_author_onecall.md; CLAUDE.md Models and wake lines). Gemini slot stays off.
- 2026-12-19 21:41: kit 711ef92 -> d4e7f63 (template session only; nothing to copy).
