Old id: K1 (round 1 REJECT strong, strawman-rival). LAST REPAIR.
Diff: (1) question recast as the gate's alternative: a deployable causal forecast (velocity input z_t - z_{t-1} + constant-velocity lead labels from pi0.5) contested against the strongest eligible recipes (E8, E-0036 commitment, E-0035 state coverage) at matched measured Pi cost; cause secondary; (2) the release-to-contact lead is folded into the learned lead, so the pursuit-vs-contact split is no longer claimed; (3) new evidence: E-0036 probe p1 (releases are not postponed; 16-18 off-target releases per episode). Answers: strawman-rival, throughput-vs-success baseline mismatch.

## K1

The decision is unchanged, so this stays K1. The contrast, the hypothesis and the WIN rule are new.

**Original field decision.** D2 has to choose between two investments for the 12M on-device head on moving receptacles:
- **Motion information:** give the head velocity or foresight input (the KRA / WM4VLA family).
- **Commitment and state coverage:** postpone or execute through release (E-0036), or run DAgger on pi0.5 labels (E-0035).

**What makes it consequential.** The rival is that a single-frame head fails to place because of release gating or static alignment error, not missing motion information. The reactivity study (arXiv:2611.15491) points that way, and so does the E-0036 premise. On that account, motion input buys nothing.

- title: "Does handing a 12M single-frame head the receptacle's velocity, through foresight-labelled distillation, beat commitment and state coverage on moving-receptacle placement at matched Pi cost?"
- root_question: "For a <=20M student that fails to place on a receptacle moving at 10 cm/s, does a velocity-aware head trained on lead-corrected teacher labels beat the best commitment or state-coverage recipe (E8, execute-through-release, E-0035 DAgger) at matched Pi latency, and does the velocity input itself add anything beyond the lead-corrected labels?"
- contribution: "If it wins, D2 ships a velocity-aware head. The cost is one cached latent and a wider first layer, and the head's own time per decision stays under the 50 ms control step. If only the lead-corrected labels win (control I3), D2 ships a label change with no Pi cost, and the claim that velocity information is the lever is withdrawn. If the contest is lost, velocity and forecast input are retired for this student at <=10 cm/s, and D2 keeps commitment and coverage. This is a method contest. The cause is a secondary read."
- source_type: "bridge (our observation x a paper's account)"
- source: |
    (1) E-0034 obs: F3 v10 ours 50% vs pi0.5 68%; 34/54 failures in the place phase. This is the deficit and the units. Removing it leaves no deficit.
    (2) E-0036 probe p1 (development cells inits 40-43, n=40/arm, no bootstrap, not audited): RC 19/40 vs E8 20/40 (-2.5 pp, 3 discordant cells). All 41 failures are place-phase failures.
        - Hand offset at release is mostly 4-12 cm. Only 41 of 126 executed-through-release events landed the object within 0.08 m of the receptacle.
        - The sign of the along offset differs by task: positive in tasks 1-3 and 6, negative in tasks 0, 4 and 5. Task 2 init 43 holds about +0.10 m for 40 consecutive releases.
        - Removing it would leave the commitment rival with no evidence on our units. It shows that release timing alone does not move success, and that a release-position error of the size of a pursuit lag is present.
    (3) VLALagBench 2611.03103v2 §4.2: the staleness plus pause account. It is the rival that predicts no lead is needed at 27-32 ms.
    (4) KRA 2611.41679: the kinematic-residual comparator. It needs velocity (privileged in its headline run) and a constant-acceleration model.
    (5) Privileged Foresight Distillation, arXiv:2604.25859 (new in this repair): a teacher that sees the future is distilled into a current-only student. It is the design precedent for the label construction. Removing it removes the label route, and only the oracle-input arm would remain.
    (6) MotionVLA 2606.08288 (new): naive frame history cut Touch/Stack3 from 37 to 13%, so the history arm carries real risk. It is a rival for the deployable arm and the reason that arm uses a cached-latent difference, not stacked frames.
    WM4VLA is dropped as a comparator. Its 31.3 ms forecaster runs on a 4090 and is ineligible at Pi cost. Using it would mean recreating it on the Pi.
- first_pass: "Stage-1 entry 1, as repaired. The earlier oracle-render contrast (+delta vs re-render vs -delta) is replaced. A fixed shift could not separate pursuit lag from the release-to-contact lead, which both need."
- thesis: "D2 (dynamic head-to-head); D3 if the contest is won."
- hypothesis: |
    **Mechanism kept (M1: velocity information).**
    - A single-frame head cannot tell the receptacle's direction, speed or rest state, so it cannot lead it.
    - The correct lead (pursuit lag plus the release-to-contact term) is a function of the receptacle's velocity only.
    - The head therefore needs velocity as an input, and labels that contain the lead.
    - Lead label: pi0.5 sees the receptacle rendered at a constant-velocity extrapolation from its current velocity, over the measured delay plus the contact time. This is a deployable forecast of the kind KRA uses. It is not the scripted future, because the random reversals cannot be inferred from any observation.
    - Student input: the cached latent from the previous decision, as a difference z_t - z_{t-1}. The encoder runs once per decision as now.
    - The release-to-contact lead is learnable under M1, so the gate's objection no longer separates M1 from a pursuit-lag cause. Both causes ask for the same action.

    **Mechanism rejected (M2: KRA-style action-space residual).**
    - It needs an explicit velocity estimator and a motion model.
    - Reversals break the constant-acceleration assumption, and the 2 s rests are unmodelled.
    - It has no published recipe at this cost and no verified code.

    M1 is stronger because the learner decides how to use the lead.

    **Predictions.**
    - (i) The oracle-velocity head C1 beats the best incumbent by >= 15 pp.
    - (ii) The deployable head C2 recovers more than half of C1's gain.
    - (iii) The label-only control I3 gains less than half of C2's gain.
- rival: |
    **R2, commitment or static release gating** (the E-0036 premise).
    - It predicts C1, C2 and I3 all stay within about 5 pp of the incumbents.
    - Release-time error at rest is the same as in motion.

    **R3, terminal relative velocity.**
    - It predicts no lead label helps.

    **R4, label-only effect.**
    - It predicts I3 ≈ C2.

    **Counterexample, evaluated.** The strongest case has R2 true, with the lead labels incidentally making the head hold the gripper longer. C2 then beats the incumbents by >= 15 pp. The WIN fires, and the method ships, which is correct for a method contest. But the cause read fails: I3 ≈ C2 shows the gain is not velocity information. Under R2 proper (held gripper, same release error at rest) the gain is excluded.

    **Second counterexample.** C1 wins and C2 loses. This is "estimator-limited", not a WIN.

    **Outcome the WIN excludes.** C2 within 5 pp of the best incumbent, with I3 ≈ C2.
- estimand: "Paired F3 v10 success at 60 s, C2 minus the best of {E8 deployed, E-0036 recipe, E-0035 head}, on common cells; with C2 - I3 and C1 - C2 as secondary reads. Successes per minute is reported alongside."
- poc: |
    **Stage A (free, now, existing traces).**
    - On E-0034 stage S and E-0036 p1 traces, stratify each lifted release by receptacle state at the release step.
    - Strata: steady motion (no reversal or rest in the previous 1/K s), at rest or endpoint, or just reversed.
    - Fit the along offset on signed velocity for the steady stratum, with K taken from F2 post-teleport closing.
    - Output S_mov, the share of failing episodes whose failing releases occur in steady motion.
    - **Ceiling arithmetic.** The failure rate is 50%, so a velocity route can recover at most S_mov x 50 pp. Reaching the 15 pp margin needs S_mov >= 30%. If S_mov < 30%, the margin is unreachable and the gap is retired at this stage.
    - The probe's constant +0.10 m offset on task 2 init 43 is a candidate for a static error. The sign convention (belt velocity at the release step) can mislabel a recent reversal. I have not verified it.

    **Stage B (<= 4 GPU-h, sim, no board).**
    - Teacher feasibility: pi0.5 at 120.7 ms on F3 v10, 100 cells, arms C (current render) and F+ (constant-velocity-extrapolated render).
    - Same harness as E-0034.
    - Cost: 200 episodes, about 2-4 GPU-h (projection from E-0034 episode counts, unverified).

    **Stage C (decisive, after E-0035 reports, <= 12 GPU-h).**
    - Common state set: E-0035's F2/F3 states, so the data and teacher queries are matched across arms.
    - Arms, trained on that set:
        - I1: E-0035 head, current labels, single latent (incumbent coverage recipe).
        - I2: deployed E8 head and the E-0036 recipe (incumbent commitment).
        - I3: lead labels, single latent (label-only control).
        - C2: lead labels plus cached-latent difference (deployable).
        - C1: lead labels plus privileged signed velocity (ceiling, not deployable).
    - 200 fresh cells (20 inits x 10 tasks), not the development inits 40-43.
    - **Precision.** Paired discordance of 25-35% is borrowed from G4b5 K1, a board L10 population. That gives a half-width of about +-8 pp before task clustering, and about +-10-13 pp with 10 task clusters. A 15 pp margin is therefore marginal and needs 200 cells. The probe's 7.5% discordance is for two nearly identical arms, so it does not transfer.
    - **Cost.** The training cost of five heads is unknown and depends on E-0035's measured per-head cost. If it exceeds the cap, run only C2 vs I3 vs best incumbent.
    - **Pi cost check.** Microbenchmark the widened head on the Pi, with the board taking one job at a time. The baseline is 27-32 ms per decision at a 50 ms control step. Energy is not measured.
- win_kill: |
    **Margin.** 15 pp on F3 success at 60 s. It is tied to the pi0.5 gap (68 vs 50) and not to the TurboVLA throughput ratio, which compares a different baseline. If completion times stay as they are, a 15 pp gain moves ours/TurboVLA from 0.83 toward about 1.08. That is a projection and is not part of WIN.

    **WIN.**
    - C2 - best eligible incumbent >= +15 pp, with the task-cluster lower bound > 0.
    - Pi head latency stays within the 50 ms control step, measured on the board.
    - **Ships:** C2 into the D2 board comparison.
    - If I3 captures more than half of the gain, ship I3 instead (zero Pi cost) and say the velocity claim is unsupported.

    **KILL.**
    - Stage A: S_mov < 30%. Velocity routes are retired for this task. D2 keeps commitment and coverage.
    - Stage B: pi0.5 F+ - C < +10 pp. The lead-label route is retired.
    - Stage C: C1 upper bound < +10 pp. Velocity information is retired for <=20M single-frame students at <=10 cm/s.

    **Inconclusive.**
    - The interval straddles 10-15 pp. Extend once, then report it as inconclusive.
    - C1 wins and C2 does not. Retire the cached-latent estimator only. The oracle ceiling stays a finding, and the open question is a better velocity source.

    **Why Stage A comes first.** It is free and can cap the gain before any training.
- arithmetic: |
    **Cost.** C2 adds one cached latent and a wider first layer to the 12M head. I3 and I1 add nothing. C1 adds a scalar but is not deployable.

    **Borrowed effect sizes, all with different populations:**
    - VLALagBench release 48.5 to 81.5 (pi0.5, 0.1 m/s, 200 ms, sync to lazy). This is the staleness account's scale, not ours.
    - WM4VLA Meta-World stale 47.56 / forecast 55.91 / oracle 60.53. Static objects, an observation swap, a different population.

    **Pursuit lag.** At v = 10 cm/s and K unmeasured, the lag is v/K. With K ≈ 2/s that is about 5 cm. K comes from the F2 closing traces. If K >= 10/s, this mechanism predicts no effect.

    **Unverified:** FLARE (latent differences as velocity in RL; the arXiv id is not confirmed), PFD's numbers, and episode cost.

```repair
repair:
- {id: "K1", answers: ["a controller with accurate alignment needs the same lead from the release-to-contact delay, so every WIN clause fires without proportional lag -> the WIN is now a method contest on velocity information; the contact-time lead is learnable, so it no longer separates M1 from a lag cause; the cause is a secondary read (C2 - I3)", "fixed latency cannot establish independence -> no independence claim is made; the independently fitted K only sets the Stage A ceiling and the lead size", "a fixed image-shift loss cannot retire velocity feedback -> the retirement scope is limited to the tested head, task and <=10 cm/s, and the oracle-velocity arm C1 tests velocity feedback directly", "0.83 throughput ratio is vs TurboVLA while the 18 pp gap is vs pi0.5 -> the margin is tied to the pi0.5 success gap; the throughput projection is separate and not part of WIN", "separate pre-release pursuit from release-to-contact on common states -> Stage A stratifies release states by receptacle motion; Stage C trains all arms on one state set", "contest a deployable forecast against commitment and state coverage at matched Pi cost -> arms I1, I2, I3, C2 and C1, with a Pi microbenchmark"], changed: "Replaces the oracle-render cause test with a staged method contest. Stage A is a free ceiling check on existing traces. Stage B checks that a foresight teacher beats a normal one. Stage C trains five heads on one state set: foresight-labelled labels plus cached-latent velocity (C2), a label-only control (I3), an oracle-velocity ceiling (C1), and the two incumbents. The E-0036 probe p1 weakens the pure-commitment rival slightly but is n=40 and unaudited.", dropped: ""}
```

```searches
searches:
- {query: "Privileged Foresight Distillation arXiv 2604.25859 abstract", where: "arXiv", hits: ["arXiv:2604.25859 Privileged Foresight Distillation: Zero-Cost Future Correction for World Action Models"], open: "teacher sees true future, student current-only, residual distilled into an adapter; no moving-object or dynamic evaluation on the abstract page; numbers not read"}
- {query: "MotionVLA 2606.08288 trajectory fields motion memory", where: "agihunt.info summary of arXiv", hits: ["arXiv:2606.08288 MotionVLA"], open: "naive history 37 -> 13 on Touch/Stack3; no moving-target evaluation confirmed; no repo"}
- {query: "cached latent difference previous frame velocity input small flow policy edge moving target no extra encoder pass distillation privileged future teacher", where: "web", hits: ["FLARE (latent differences as velocity in RL; snippet only, id unverified)"], open: "no paper combining cached-latent velocity input with foresight-teacher distillation at <=20M"}
refs:
- {id: "arXiv:2604.25859", title: "Privileged Foresight Distillation: Zero-Cost Future Correction for World Action Models", url: "https://arxiv.org/abs/2604.25859", checked: "2026-12-13"}
- {id: "arXiv:2606.08288", title: "MotionVLA", url: "https://agihunt.info/en/papers/2606.08288", checked: "2026-12-13"}
papers:
- {id: "arXiv:2604.25859", title: "Privileged Foresight Distillation: Zero-Cost Future Correction for World Action Models", date: "2026-04", result: "teacher sharing the student's backbone but seeing true future video tokens; the residual between its action prediction with and without the future is distilled into an adapter on the current-only student; consistent LIBERO / RoboTwin gains at negligible latency (abstract; numbers not read)", assumption: "future observations available at training time", endpoint: "LIBERO and RoboTwin success", open: "no moving-object or dynamic task; no limitations on the page", contradicts: ""}
- {id: "arXiv:2606.08288", title: "MotionVLA", date: "2026-06", result: "frozen trajectory-field extractor as past-only motion memory on pi0; RoboTwin2.0 41 -> 53, LIBERO-Long 91.2 vs 85.2; naive frame history drops Touch/Stack3 37 -> 13; 5-frame window 41 vs 20-frame 23", assumption: "extractor works under non-occlusion, non-fast motion", endpoint: "benchmark success; throughput 7.1 vs 12.3 FPS", open: "moving targets not confirmed; Place fell 45 -> 37 with Recouple; no repo", contradicts: ""}
```

**What I could not verify:**
- The stage-S and probe-p1 traces are not in this folder, so every number cited from them comes from the packet text.
- The sign convention of "along" at a recent reversal.
- Whether `--amp 10` means a 10 cm amplitude.
- The cost of training five heads.
- PFD's and MotionVLA's full text; I read abstract pages only.
- The FLARE id.

Sources:
- [Privileged Foresight Distillation](https://arxiv.org/abs/2604.25859)
- [MotionVLA](https://agihunt.info/en/papers/2606.08288)
