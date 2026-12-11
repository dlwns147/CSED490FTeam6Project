# Dispositions — batch 261212-0410-G4 (R: G-4)

Scouts: codex (literature) returned gaps: [] (one dropped first pass on delay reversal; lead: fork after a verified pickup, delay only in transport); claude (observations) returned 2.

| K | source | Codex gate | Claude gate | repair rounds | rule applied |
|---|---|---|---|---|---|
| K1 stage cue vs compounding error (LIBERO-10) | claude #2 | REJECT · strong (rival meets the whole WIN rule; repair: matched method comparison stage-cue distillation vs robot-state correction) | not sent (Codex REJECT) | 1 done; re-gate 1: REJECT · strong (board S−R must decide deployment in either direction; book-in-caddy has 0 eligible handovers; 17-18 GPU-h > cap); repair 2 running | repair by author |
| K2 grasp tied to training slot vs grounding | claude #1 | REJECT · moderate (approach undershoot meets WIN; repair: identical pregrasp handoffs, vary learned slot) | not sent | 1 done; re-gate 1: REJECT · strong (noun-to-location shortcut survives; null-instruction guidance ≠ PSG pathway guidance; u_other undefined at exact swaps); repair 2 running (last) | repair by author |

## Round 2 (last)
- K1: re-gate 2 (Codex) PARK · strong; missing = end-to-end GPU-hours of the three-arm comparison (time one rollout-and-label batch + a fine-tune segment on a 3090; <= 12 GPU-h -> advance; > 12 -> hold pending user approval or a costed design keeping the three contrasts). Repair notes: score S_aux vs R directly; paired bound on routing before calling S_aux equal. Sent to the Claude gate (blind).
- K2: re-gate 2 (Codex) REJECT · strong after two repairs -> not adopted (verdict stands). Reason: noun retrieval + visual fallback + re-layout can satisfy the visual WIN; ECT ablation (arXiv:2609.39971 Table 4: Object swaps 38.3 -> 71.1 data, 70.8 paired) already shows ~0 pairing effect. Open (kept for a future batch only with something new): does the slot bias follow the request or the visible identity on valid crossed trials; does paired ECT add over re-layout data on the board student.
- Codex scout lead (not a candidate): fork after a verified pickup, delay only in transport (moving belt, G-0003 context).
- K1: Claude gate (blind) REJECT · moderate (false choice: predicate labels are free, so S_in − R mixes label source with routing; DAgger + completion input R_in never tested; cause contrast undecidable on the board at 20 episodes/task (binomial floor ~13.7 pt per-task SD vs 8.4 needed); no measured share of LIBERO-10 failures after a satisfied predicate). Two repairs already used -> verdict stands: NOT ADOPTED. Open (for a new batch with something new): 2x2 {student / teacher label states} x {completion input / auxiliary} with R_in, cause contrasts in sim, board only for the best recipe vs R; first measure the share of LIBERO-10 failures after >= 1 satisfied goal predicate.

## Result
Zero adoptions (normal). R: G-4 batch 1 closed: both gaps finally not adopted after two repairs. Frontier rows still uncovered by any candidate: A (board Plus / PRO; robot-init axis), B (object synonyms without an LM; LIBERO-Para on a small policy), C (variable delay; paired board-sim gap). Next batch on those rows needs the user's go for scouting cost only (no GPU).
