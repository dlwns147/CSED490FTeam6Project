**What changed.** E-0023 (the forensic reconstruction of historical command-selection scores, testing C-0036) returned an incomplete result — the scoring keys were verified correct for all 390 variants, but the original selector choices cannot be recovered from E-0018's archives — so C-0036 (record mismatches inflate command-selection errors) remains hypothesized.

**Question.** In E-0018, the off-board evaluation testing four text models on LIBERO-Plus Spatial paraphrases against ten candidate robot commands, did a mismatch in the archived records cause any correct choice to be counted as an error?

**Result.** The answer key is correct for all 390 variants (0 key mismatches, verified by stable identifier). Re-scoring the saved board-panel picks under the verified key reproduces E-0018's original counts exactly — bge-base-en-v1.5 at 24/30, Qwen2.5-7B-Instruct at 22/30, all-MiniLM-L6-v2 at 22/30, gte-Qwen2-7B-instruct at 14/30 — with 0 items flipping and 0 verified false errors. But E-0018 archived only the chosen-command string for board-panel cells and nothing for the 360 held-out cells, so 1440 of 1560 decisions are unresolved and no choice was independently confirmed as the selector's original output. The hypothesis stays open.

**Why we think so.** The key verification is a deterministic check from stable benchmark identifiers, verified as correct. The panel re-scoring is not independent verification of original outputs. The audit round 1 for E-0023 is still failing (three blocking issues); no passing audit is supplied.

**What would prove it wrong.** A complete independent reconstruction of all 1560 decisions — requiring a fresh re-run of E-0018 to supply held-out predictions — with zero verified false errors and a passing audit would refute C-0036 for these runs.

**Disagreements.** Both models agree on the core finding. One model proposed several boundary-exploration problems outside T03's scope (temporal threshold of name-use loss, dose-boundary capacity argument, init-offset gradient) and two fatally flawed claims (gate-flip from few corrections, reader-pilot ceiling below 95%); all were dropped from this synthesis.

**Next.** S8 to record E-0023's limits (incomplete reconstruction, failing audit); 0 GPU-hours. The key decision at S8 is whether a fresh E-0018 rerun (to archive held-out predictions) is worth pursuing to resolve C-0036.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._
