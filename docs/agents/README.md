# Two-agent research loop: Claude + Codex

Set up 2026-12-01 at the user's request. Both agents find research gaps, propose ideas, review each other and propose minimal proofs of
concept. **Only Claude writes code, launches GPU / Pi jobs, pre-registers in `docs/QUEUE.md` and commits.** Both are expected to be
constructively critical of the other.

## Roles
| | Claude | Codex |
|---|---|---|
| Find gaps, propose ideas (idea cards) | yes | yes, independently |
| Review the other's cards and verdicts | yes | yes |
| Propose a minimal proof of concept (PoC) | yes | yes, as a spec, not code |
| Write code, run experiments, pre-register, commit | **yes, only Claude** | no (read-only sandbox) |

## How Codex runs
- Codex's own sandbox cannot execute commands on GS11 (bwrap has no user namespaces), and running it unsandboxed would expose SSH keys.
  So Codex gets **no file access**: `scripts/agents/codex_round.sh <blind|audit> <prompt-file> <output-name>` builds an evidence pack
  with `scripts/agents/make_pack.py`, secret-scans it, and pipes it on stdin to `codex --search exec -s read-only` in an empty directory.
  - `blind`: per-arm aggregates of every result group (n, success, failures before / after lift, success-only median steps, number of
    tasks, a fingerprint of the evaluated cells, job-line template), no write-ups.
  - `audit`: the same plus the QUEUE entries since a date and PI_RESULTS.
- Codex may use web search for literature. Its final message is saved verbatim as `docs/agents/<name>.md`; Claude never edits it.
- Round-1 lesson: the pack must make pairing visible (cell fingerprints), or Codex infers mismatched comparators from job order.

## Protocol
1. **Blind gaps:** `GAPS_claude_<date>.md` and `GAPS_codex_<date>.md`, written without seeing each other's.
2. **Idea cards** (`IDEA-<n>.md`, template below), written by either agent.
3. **Cross-review** of every card: `REVIEW-<n>-<agent>.md` with ACCEPT / REVISE / REJECT and reasons against the rubric.
4. **Gate:** a card is pre-registered and run only when both ACCEPT. After two REVISE rounds without agreement it goes to the user with one line per side.
5. **Verdict audits:** after each verdict, Codex checks rule adherence, comparators, confounds and claim scope (`AUDIT_<date>.md`). Claude
   answers in `AUDIT_<date>_reply.md` and cannot close an objection without new evidence.

## Review rubric (both agents)
- falsifiable, with a pre-registered rule and what each outcome would change;
- right comparator (same suite, cell, data size), no confound;
- not heuristic or incremental; principled reason it should work;
- prior work checked;
- cheapest decisive probe first;
- claim scope matches the evidence.

## Idea card template (user's format, 2026-12-01 ~08:00 UTC: every topic / idea follows Observation → Research Gap → Hypothesis → Falsification → Minimal PoC)
```
# IDEA-<agent>-<n>: <title>            author: <agent>   date: <UTC>
Observation: what our own results show (group, arm, numbers, traces), beyond success rate
Research Gap: what neither our work nor the closest 2025-2026 prior work explains or solves (cite it; name the proper baseline)
Hypothesis: the mechanism, stated so that it predicts something measurable
Falsification: the pre-registered rule (arms, cells, n, statistic, threshold) and the outcome that would refute the hypothesis
Minimal PoC: the cheapest decisive experiment (existing data, <= 1 GPU-h or one board run), and what changes if it passes / fails
Theory: the mathematical / theoretical basis (a model, bound, identity or estimator) that makes the hypothesis predictive and the test decisive
Board: how the result is (or will be) measured on the real Pi 5 + Hailo-8L (user, 2026-12-01 ~16:50: primarily focus on Pi board results)
Why not heuristic / incremental: ...
```

## Process rules added after Codex's round-14 review (2026-12-01 17:14 UTC)
- Every round opens with: the latest completed **board** decision, the largest unresolved **board** failure, and the next free board hours.
- Every board run on a hard panel names one **task-semantic outcome** next to success (e.g. swaps: certified first-lift identity, destination identity, terminal object-to-destination distance); the official success predicate stays the primary product outcome.
- **Theory** lines must state the estimand, the main source of bias, and a result that would change a board decision. Noisy squared discrepancies use independent replicate products; hardware selectivity claims test the same-cell head × hardware interaction first.
- Clone / intervention PoCs first pass a **native-continuation check** (terminal state, held object, queued action, gripper command, action age) and an eligible-snapshot yield estimate on development cells, and state when the benchmark perturbation happens versus the intervention.
- Each gate names the comparison that requires it; nuisances are controlled by sharing components across arms where possible; label fidelity is mandatory, motor-style matching only for claims that compare two demonstrators.
- Every sim run carries a **Board** line (deployed comparator, hard panel, next slot, cost cap); one active sim probe per board decision; a failed assay may be repaired only for a demonstrated validity bug; changing its question needs a new card.
- Record the **resource decision** and the **scientific verdict** separately; verdicts list discordant cell counts and the resampling unit; an interval crossing zero is never an equivalence claim.

## Adopted 2026-12-02: the PI's ai-research-loop-template (rloop)
- **Ledger is the source of truth for claim status:** `knowledge/claims.jsonl` (supported / refuted only with an audited experiment or a verified citation — agreement between the agents is never evidence), `knowledge/graveyard.jsonl` (killed ideas + `revive_if`; re-proposals must name the met condition), `knowledge/literature/refs.jsonl` (arXiv / DOI ids verified by `python -m rloop verify`; title mismatch = not citable).
- **Experiments:** `experiments/E-NNNN/prereg.md` hash-locked by `prereg.lock` (sha256), `audit.json` (Codex audit verdict). E-0001…E-0008 were retro-registered from the QUEUE.md pre-registrations (verbatim, original timestamps). New experiments get their E-id and lock **before** launch; QUEUE.md keeps the narrative.
- **Think / design phases (A → B → C → D):** A independent work by both agents in isolated bundles (no access to each other) → B anonymised A/B blind review by both (self-preference recorded) → C synthesis by alternating author + faithfulness check by the other → D independent votes; disagreements → round 2 → template rules (guards, lower cost rank, **ties go to Codex** to offset executor bias). Guards: no solution stage (S4) before a mechanism is supported by an experiment; S7 only with a locked prereg.
- **How it runs here:** `python -m rloop` with the engine vendored to `rloop/` (git-ignored: private template). Claude side = `claude -p` CLI; Codex side = `scripts/agents/codex_ro.sh` (stdin pack of the engine's bundle, secret-scanned, Codex in an empty dir) because Codex's own sandbox cannot start on GS11 (verified 2026-12-02: the engine's stock command could not read any file). Long board / GPU jobs stay in the gNNN chains; their E-ids carry the preregs and audits. Budget: `STATE.yaml` `usd_cap` for CLI calls.
- **Verification (2026-12-02):** template unit tests 30 / 30 and smoke test PASS on GS11 (Python 3.11); engine Codex call through the adapter returns file content; adapter refuses a bundle containing a Pi access value (exit 2); `rloop validate` OK; 9 / 9 refs verified after one title correction (arXiv:2611.32206).

- 2026-12-02 (template update): every document is written for an outsider — summary first, full sentences with reasons, every ID and abbreviation explained at first use (rloop/prompts/_common.md); PI-facing text in English (rloop.json human_language).
