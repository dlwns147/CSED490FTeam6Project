# Every gate objection so far on K2, quoted
## Round 1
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
## Re-gate 1 (after repair 1)
```gate
gate:
- id: "K2"
  verdict: REJECT
  class: moderate
  pattern: ""
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused the prior Robot-init failure, expert-takeover, recoverability and replay searches, and the E-0024/E-0027/E-0028/E-0029 records. Revision-only queries covered 'last recoverable state bisection expert takeover timing label allocation hindsight DAgger' and 'TimelyDAgger Bridge PCA FTA OpenDrawer 42 78 takeover timing expert actions'. Followed the solvability-aware takeover result to RoG-DAgger §3."
  nearest: "TimelyDAgger, arXiv:2609.33157, Algorithm 1 and Fig. 8a. RoG-DAgger, arXiv:2608.24525, §§3.2–3.4. E-0029 promoted the current head, with 21/30 Robot-init successes. E-0027 held after π0.5 solved 5/8 older-head board failures from reset. E-0024 held on the pose contrast. E-0028 abandoned its first-command proxy."
  shown: "TimelyDAgger compared takeover times at matched expert-action budgets and measured trained-policy success on ManiSkill OpenDrawer. Its adaptive comparator updates thresholds from completed interventions and trains on successful expert suffixes. RoG-DAgger already uses rollout solvability to time intervention in CARLA and reports improved closed-loop driving with a bundled method. Neither tests a π0.5 probe budget against approach, uniform and adaptive gating on this deployed student's held-out Robot-init board cells. The internal experiments did not allocate training labels."
  open: "Does the downstream board gain from episode-specific takeover probes repay the labels spent locating intervention states, relative to a cheap late window, early approach labels, uniform collection and adaptive feature gating?"
  reason: "Boundary WIN omits the approach arm, allowing both adoption rules to fire. A fixed late window could also beat uniform and feature gating while yielding more training labels than bisection. Nonmonotone takeover success invalidates the last-recoverable interpretation. The stated 19 GPU-hours exceed the 12-hour cap before board feasibility is considered."
  contribution: "A resolved win changes where this project spends π0.5 actions on Robot-init. An upper bound excluding a useful advantage over cheaper placements would retire boundary search for this head and budget."
  repair: "Use one selection rule covering all eligible recipes, with an explicit inconclusive outcome and a useful-gain bound for retirement. Compare the paid search with a prespecified late window. Define an implementable probe rule and charge all suffix and onset-discovery actions. Preserve TimelyDAgger's adaptive feedback and successful-suffix training, identifying any feature substitution. Fit training and retention evaluation within the approved budgets and establish attainable paired board precision."
```

## Feasibility fact from this batch (read-only screen of archived board runs, scouts/261212-1440-G4b5/screen_k1/result.md)
Board episodes ~87 s median (160 s p90) on LIBERO-10; near-equal heads differ on 28-35% of paired cells; with ~10 task clusters a task-clustered half-width below 7 pp is unreachable in 12 board-h. Robot-init on the board is 30 cells (E-0029: 21/30 for the method in use). Caps: 12 GPU-h and 12 board-h per question. This is the last repair allowed.
