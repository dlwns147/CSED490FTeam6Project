# Gate objections, round 1 (Codex value gate, quoted)
- id: K2
  verdict: REJECT
  class: incremental
  pattern: association-as-mechanism
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused 'LIBERO-Plus robot initial state failure analysis early trajectory compounding error distillation student teacher 2026'. Live follow-up: expert takeover from learner failure states, recoverability, switching point, backtracking, DAgger intervention recovery, LIBERO RoboRecover, and newer Robot-init takeover work through 2026-12-12. Searched internal records for Robot-init, teacher overlap, takeover, relabelling, recovery and board/sim disagreement."
  nearest: "arXiv:2609.28952 Appendix A.2–A.3, replay-validated execution deviations. arXiv:2609.05178v4 §2.1–2.3, Eqs. 4–6 and recovery levels. E-0027 hold, E-0024 hold, E-0028 abandoned, E-0029 promoted. C-0028 remains open."
  shown: "RoboRecover evaluates policies from common replayed states on 200 LIBERO test scenarios and verifies reconstruction against simulator state. LIBERO-RECOVER distinguishes retrying a grasp from restoring displaced objects or clearing an obstruction. Neither compares label allocation on this head. E-0027 found that π0.5 succeeded from reset on 5/8 of the older BCall head's board-failing cells. E-0024's pose penalty was 0.0 pp [−10.26,+8.70]. E-0028 abandoned a first-command error proxy without a valid reference. E-0029 supplies the current head's 21/30 Robot-init result."
  open: "How often π0.5 can finish from the current head's actual board-onset states remains unknown. The proposed simulation estimates takeover on a selected subset of simulated failures. Neither rate identifies the better training intervention."
  reason: "A teacher that replans around an earlier mistake can clear the 60% WIN threshold even if onset labels have no value to the student. A teacher that lacks a recovery skill can clear the low-takeover threshold even when a recovery exists. First action-distance threshold crossing can also mark a valid alternative approach. Same-step successes and reset controls leave these rival explanations intact. Three takeover draws per state do not add independent failure cells or tasks."
  contribution: "High takeover would identify failure states recoverable by this teacher under the tested timing. Low takeover would retire reliance on that teacher at those states. Neither outcome chooses between onset relabelling and earlier approach training."
  repair: "Compare spending the same teacher budget on onset-state corrections versus pre-onset approach labels, then score the resulting students on paired held-out Robot-init board success. Use verified board action-prefix replays for the secondary takeover read."
```
