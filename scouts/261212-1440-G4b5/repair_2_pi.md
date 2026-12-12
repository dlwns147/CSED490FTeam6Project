## K2
- **title:** dropped. Even with every objection answered, the label-placement contest on Robot-init can't produce a decision within the caps.
- **root_question:** For the current head's Robot-init failures, at a fixed π0.5 budget with every teacher action charged, which recipe gives the most paired held-out Robot-init board success? The recipes are boundary takeover, a fixed late window, uniform DAgger, approach labels, and TimelyDAgger-FTA, plus a no-label control.
- **contribution:** none that can be decided (reasons below).
- **source_type:** bridge (unchanged)
- **source:**
  - E-0027, E-0029, E-0024.
  - arXiv:2609.33157 TimelyDAgger, Alg. 1 and Fig. 8a.
  - arXiv:2608.24525 RoG-DAgger, §3.1–3.4. It times takeover by rollout solvability and fine-tunes on two things: the expert data after takeover and "preventive" expert labels on the states before takeover.
  - The read-only K1 board screen: episodes take a median ~87 s (160 s p90); near-equal heads differ on 28–35% of paired cells; a task-clustered half-width below 7 pp is not reachable in 12 board-h.
- **thesis:** T-3 / area A × the distillation row
- **hypothesis:** M1, labels at the recoverability boundary. Once objection k (charge every probe action) is applied, M1 can't be tested at a matched budget. Worked out below.
- **rival:** placement doesn't matter / OOD gating already times it / the plan is wrong (unchanged)
- **estimand:** paired difference in board Robot-init success between recipes (30 cells, ~10 task clusters)
- **poc:** none. Each attempt to build a feasible version ran into one of the three blockers below.
- **win_kill:** neither can fire on the board, so the contest has no outcome that leads to a decision.

**What each objection requires, and why the requirements together can't be met**

1. **One selection rule over all recipes, with an explicit inconclusive outcome (f, j).**
   - This needs six arms: 0, late window, uniform, approach, TimelyDAgger-FTA and boundary.
   - It also needs a retirement bound: "upper bound < +3 pp".
   - The board's half-width on Robot-init can't go below 7 pp, and with 30 cells and ~10 task clusters it is wider still. So the retirement bound can never fire.
   - WIN needs a lower bound > 0 against the best other arm. Between reasonable placements the differences would be a few pp. TimelyDAgger's 42→78 gap came from extreme timings on one task with an oracle expert.
   - So almost every result lands in "inconclusive".
2. **Board time (m).**
   - 12 board-h ≈ 43,200 s, which is ~496 episodes at the median length and ~270 at p90.
   - Six arms × 30 Robot-init cells × 3 seeds is 540 episodes. That is already over the cap before any other-family check.
   - The ≤2 pp retention criterion on other families is unattainable at a ≥7 pp half-width.
   - The charter makes simulation a screen only, so the contest can't be moved to sim and still count. A sim held-out set over the same ~10 tasks would also stay limited by task clustering.
3. **Charging all probe and suffix actions (k), with a probe rule that doesn't assume monotone success (h).**
   - Rough cost: a grid scan of ≥3 probes × 2 draws × ~50 remaining decisions × 5 actions × 60 episodes ≈ 90k teacher actions, about 15× B = 6k. Bisection with ~7 probes is about 35× B.
   - The only way to match budgets is to train on the successful takeover suffixes the probes produce.
   - At that point arm (i) becomes solvability-timed takeover with suffix training plus pre-takeover labels. That is RoG-DAgger §3.2–3.4 moved from CARLA to LIBERO.
   - The contest then reduces to two published timing rules (RoG vs TimelyDAgger) on our head. Charter §1.4 rules out incremental proposals.
4. **GPU time (i).**
   - 6 fine-tunes × ~3 GPU-h = 18 GPU-h, plus ~4 GPU-h of π0.5 collection.
   - The cap is 12 GPU-h. Shorter fine-tunes would change the recipe being judged.
5. **Keep TimelyDAgger's adaptive feedback and suffix training (l).**
   - Doing so makes arm (iv) an online collection with its own takeovers. It can't share the relabelling pass the other arms use, which adds to blocker 4.

**Mechanisms considered**
- **M1, boundary labels:** fails on blocker 3.
- **M2, approach labels as the main proposal:** weaker. Its states are where student and teacher already agree, and it runs into the same board-precision limit (blocker 1).

**Counterexample test (stage 2)**
- The rival "placement doesn't matter" is true. Then every paired difference is within ±7 pp, and the rule returns "inconclusive" every time.
- So the design can't tell the rival apart from M1 in either direction. Changing the contrast doesn't help, because the bound comes from the 30 cells and ~10 clusters, not from the arms.

```repair
repair:
- {id: "K2", answers: ["boundary WIN omits approach arm / one selection rule -> 6-arm rule needed, but board half-width ≥7 pp on 30 Robot-init cells / ~10 task clusters makes the +3 pp retirement bound unreachable and WIN improbable: inconclusive by construction", "fixed late window cheaper than bisection -> late window would be added; it does not change the precision bound", "non-monotone takeover invalidates last-recoverable -> grid-scan probe rule needed, which costs more (≥3 probes × 2 draws × ~50 decisions × 5 actions × 60 ep ≈ 90k ≈ 15× B)", "charge all suffix/onset actions -> once charged, (i) only fits B if trained on its takeover suffixes, which is RoG-DAgger §3.2–3.4 (solvability-timed takeover + suffix + preventive labels): incremental transplant", "keep TimelyDAgger FTA + suffix training -> needs its own online collection, adding GPU", "19 GPU-h over cap -> 6 fine-tunes × ~3 GPU-h = 18 GPU-h before collection; still over 12", "attainable paired board precision -> screen_k1: <7 pp unreachable in 12 board-h; 6 arms × 90 Robot-init episodes = 540 > ~496 median-length episodes", "replanning / missing recovery skill / onset as alternative approach / pseudo-replication (round 1) -> answered by the earlier method-contest recast, but that contest is the one that cannot be resolved"], changed: "none adopted; under charged accounting M1 converges to RoG-DAgger, and the contest cannot be resolved on the board", dropped: "Under full teacher-action accounting, the boundary arm only fits the budget as solvability-timed takeover with suffix training, which is RoG-DAgger (arXiv:2608.24525 §3.2–3.4) moved to our head, so the remaining contest is incremental. The contest also cannot be decided within the caps: 30 board Robot-init cells over ~10 task clusters give a half-width ≥7 pp (screen_k1), above plausible between-placement effects; six arms need ~540 board episodes vs ~496 in 12 board-h and ~18+ GPU-h vs 12."}
```

```searches
searches:
- {date: "2026-12-12", query: "arXiv:2608.24525 abstract", read: "RoG-DAgger abstract: rollout solvability guides takeover timing; preventive supervision", used: "confirms the timing rule"}
- {date: "2026-12-12", query: "arXiv:2608.24525v2 HTML §3.1–3.4", read: "solvability = collision-free kinematic rollout over 2 s (App. B.3); trains on post-takeover expert demos plus preventive expert-path labels on retained pre-takeover states (§3.2, §3.4.1, §3.4.3); no cost accounting for rollouts", used: "shows the budget-matched boundary arm reduces to RoG-DAgger"}
```

The two RoG-DAgger reads cover characters 0–100,000 of the paper's HTML (the rest was not read). The GPU numbers are the candidate's own estimates. The probe-cost figures assume LIBERO-10 episodes of about 100 decisions and haven't been measured.
