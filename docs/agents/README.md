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
