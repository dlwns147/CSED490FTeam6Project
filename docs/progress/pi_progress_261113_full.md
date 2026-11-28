*Full record as of 2026-11-26 06:37 UTC (every figure, test row and closed item). The compact report is [pi_progress_261113.md](pi_progress_261113.md).*

# Progress, 2026-11-13 → 11-24: a 45 ms policy on a $100 robot board — what speed buys, and what it doesn't

**Question.** A Raspberry Pi 5 with a Hailo-8L NPU controls a robot arm whose target moves on a belt. How should the policy trade model size against reaction time?

*Last updated 2026-11-26 06:37 UTC. The other session works under 24 h user goals. **Current window (06:05 Nov 26 → ~06:00 Nov 27): the user re-set the goal, now also asking for cleanup of GPU memory / storage / temporary files on the Pi and the GPU server; at 05:54 the user asked "why are you stopping finding new methods?", so the method search continues** (new line: best-of-K selection with a verifier, P-V, headroom probe g212 running). Previous window (15:14 Nov 25 → 06:05 Nov 26, "recent research → ideas, novelty check, proper baselines"): camera line closed, LIBERO-Goal replicated (sim and real board), hybrid Pi ↔ π0.5 NO-GO, board-vs-server baseline (g211). Scope (user decision, Nov 21): simulation plus measured Pi/Hailo compute; no real camera or arm. Settled engineering detail is in the [appendix](pi_progress_261113_appendix.md).*

**In six lines:**

1. **The main result is robust and survives the real board.** DAgger with π0.5 labels beats the demo-only head everywhere we looked, with every rule fixed before data:
   - **3 suites** (Goal added 21:18: **+14.4 [+5.0, +24.4]**, g205), 3 training seeds each on Spatial / Object, 2 independent collections;
   - 4 belt speeds, one of them unseen in training;
   - a degraded camera (+14.0 [+4.0, +24.0], g173);
   - **on the real Pi 5 + Hailo-8L: Object +20.0 [+9.0, +32.0] (83 vs. 63), Goal +20.8 [+11.7, +31.7] (65.0 vs. 44.2, g210, new)**, Spatial +6.0 [−4.0, +16.0] (n = 100, unresolved).
2. **Baselines (user's third goal), complete: on Object ours beats every baseline even when the baseline gets free inference; on Spatial it ties TurboVLA at every deployment.** 10 cm/s, all rules fixed before data:
   - **Object:** ours 85.0 vs. TurboVLA at **zero latency +12.0 [+5.5, +18.5]**, NPU (hypothetical) +14.5, Pi CPU **+28.5 [+20.5, +37.0]**; SmolVLA (zero latency) **+26.5 [+18.5, +34.5]**; MINERVA invalid (Spatial-only checkpoint).
   - **Spatial:** ours 63.5 vs. TurboVLA 65.0 / 64.5 / 60.0 at zero / NPU / CPU latency: **−1.5 / −1.0 / +3.5, all ties** (non-inferiority at margin 5 *not* shown, g183). Beats MINERVA (+8.5) and SmolVLA (+26.0).
   - **Goal (new, g206):** ours 65.0 vs. TurboVLA CPU 57.5 / NPU 56.9 / zero latency 55.6: **+7.5 / +8.1 / +9.4**, only the last CI > 0, so the rule (every deployment) is **not supported**; SmolVLA +25.0. Ours reaches π0.5 there (−1.2 [−8.1, +6.9]). **Pattern: Object clear win, Goal ahead but unresolved, Spatial tie.**
   - **Where the Object margin comes from:** +12.0 skill (vs. a free-inference TurboVLA) + 16.5 latency (its real Pi CPU time). The skill part is the teacher's: our demo-only head (61.5) is 11.5 *below* free-inference TurboVLA.
   - **Board or server (g211, new):** against π0.5 on a server with every decision paying a 100 / 200 ms round trip, ours **ties on Object (+3.0) and Goal (+0.0) at 100 ms and wins on Object at 200 ms (+6.0 [+1.0, +11.0])**; on Spatial the server still wins at 100 ms (−6.5 [−12.0, −1.0]).
   - **Big VLAs as reference (not Pi-feasible):** π0.5 (3.6B) is ahead on Spatial (−10.0), behind on Object (+5.0 n.s.). **OpenVLA-OFT (7.5B), the static-LIBERO leader (97% on still bowls), is beaten even with free inference: +6.5 [+1.0, +12.0]** (g190). Static rank does not predict moving rank.
3. **Camera, closed (17:08): a realistic camera doesn't hurt; for a harsh one, plain feature augmentation is as good as our privileged round, so the camera method is not a contribution.** Physically rendered motion blur at 10-40 ms costs nothing significant (g179). Under the 1.5 px stress camera our plain head falls to 26.0 and *loses* to TurboVLA (45.5, −19.5). Training on degraded inputs fixes that: the privileged round reaches 62.0 / 59.0 (2 seeds) and **augmentation 60.0, a tie with privileged (+2.0 [−4.0, +8.0], g203)** at zero extra teacher queries. Both beat TurboVLA on that degradation (+13.5 to +16.5), but **on a held-out degradation (1 px blur + 30% darker) every trained arm only ties TurboVLA** (+1.5, +3.0; g201, g204).
4. **The board costs 0-6 points per head; the earlier "DAgger heads lose, demo heads don't" pattern did not hold on Goal.** Board − simulation on the same cells: Spatial demo −1 / DAgger −6, Object +3 / −5, **Goal −5.0 / −1.7** (g210); mean −2.6 over 6 pairs (my computation, descriptive). Cause untested.
5. **Nothing stacks on top of DAgger, and no Pi saving is shown.** Ten add-ons and two other students are null or worse: round 3, more data, RMD, a 6× head, replanning every 5 steps, self-imitation, **teacher takeover (+0.0, g185), a 3-head ensemble (−3.0 / −3.5, g186), up-weighting failures (±0, g188)**, and **a round labelled by a second teacher, OpenVLA-OFT (+3.0 [−2.0, +8.0] vs. a π0.5 round, g192)**. **New: calling π0.5 remotely at run time adds nothing either** (g207-g209): an uncertainty trigger ties VLA-ULAP's fixed schedule and random calls at the same 32% budget (−0.5 / −0.5), and calling π0.5 at *every* decision gives at most +3.5 [−3.0, +10.5] (arm held during the wait): **NO-GO**. Server-only π0.5 at 100 ms still beats the head on Spatial (+6.5 [+1.0, +12.0], g130), but not on Object or Goal (g211). **Next method line (05:54, after the user's question): best-of-K selection among the head's own samples with a teacher-distilled verifier; its oracle headroom probe (g212) is running, early trend flat.** Keeping only successful episodes *hurts* (−5.0 / −7.5, g187): π0.5's labels on the student's failures carry much of DAgger's value. Two teachers 16.5 points apart (π0.5 73.5, OFT 57.0) leave the student at the same ~62-64, so the plateau is not specific to π0.5's labels; π0.5 also rescues only 19.7% of the student's stuck episodes (g184). A different student interface (14 × 14 grid, g195) also ends at 63.0, and doubling the grid with the same encoder weights adds nothing (+2.5 [−5.0, +10.0], g196). **Eight DAgger heads and free-inference TurboVLA all sit at ~81% in normal episodes and ~16% in belt-collision episodes; π0.5 is better in both (90 / 32), and 6.4 of its 10.8-point lead is in normal episodes** (my decomposition), so the ceiling is shared by Pi-sized students, not set by the task. The other session's trace check (15:01) adds that failed collision episodes are mostly simulator ejections (bowl thrown ~15 cm up in 30 steps).  2 flow steps cost −3.5 [−9.0, +2.0] (not shown sufficient). One head for both suites passes at the boundary (−3.0 [−7.5, +1.0]).
6. **Still standing:**
   - latency ≤ 1.2 s costs our heads nothing;
   - ours beats SmolVLA;
   - the Pi loop takes 35-48 ms;
   - **our distilled, noise-trained Pi encoder beats the encoder it was distilled from by 18 points in closed loop** (54.0 vs. 36.0 for the same demo head, g196; cause untested).
   - π0.5 (3.6B) cannot run on the Pi.
   - Falsified: replanning every 5 steps as a recipe, the consistency rule, the teacher-clock rule, stitched labels, RMD, and three causes of π0.5's latency cost.

**Recipe now** (unchanged)**:** denoising-distilled student on the NPU → DAgger-from-π0.5 head on the CPU (4 flow steps, 46-48 ms per decision on the board) → execute 8 of 16 planned actions while computing the next plan. Optionally use one head for both suites. **Real board, clean frames, 10 cm/s: Object 83%, Goal 65%, Spatial 58%.** Simulation: Object 85.0 / 99.0 (moving / still), Spatial 63.5. It replaces si3v (+10.5 [+5.0, +16.0], each at its best setting). **Camera:** a realistic camera (motion blur ≤ 40 ms) needs no change; for strong blur, train with feature augmentation (no extra teacher round; line 3).

---

## Status board (Nov 26, 06:37 UTC)

![board or server](../../figures/server_vs_board.png)

*The deployment question after the hybrid NO-GO: run our 21M head on the board, or send every decision to π0.5 (3.6B) on a server. π0.5 sync E5 with a round trip of 0 / 100 / 200 / 1200 ms (it pauses while waiting); release belt 10 cm/s, no exclusion, n = 200 per point (Goal 160), Wilson bars. Spatial g127 / g130 / g129; Object g162 / g211; Goal g198 / g211 (200 ms still running, 6 / 32). Green line and band: our DAgger head in simulation at its measured on-board delay (g141, g162, g205); hollow diamond: the same head on the real Pi 5 + Hailo-8L (g156, g167, g210; own cells, n = 100 / 100 / 120). Bold: ours − π0.5, paired cluster bootstrap (cmp.py, verified); * CI excludes 0. Rules fixed before data (QUEUE 04:57); 100 ms treats server compute as free, so it is a lower bound for a real server.*

**Example.** A grasp on a 10 cm/s belt. Option A: our head on the $130 board decides in 47 ms. Option B: a GPU server runs π0.5 and each decision takes a 100 ms round trip. On Object, A grasps 85 times in 100, B 82 (a tie); at 200 ms B drops to 79 and **A wins (+6.0 [+1.0, +11.0])**. On Goal both reach 65. Only on Spatial, where π0.5 is much stronger to begin with (73.5 vs. 63.5), does B keep a lead at 100 ms (70.0, +6.5). The real board matches the simulated head within 2 points on Object and Goal (83, 65), and is 5.5 lower on Spatial (58, n = 100). So the board policy is not just "the best thing that fits on a Pi": for two of three suites it is as good as a 3.6B model on a fast server.


![hybrid trigger](../../figures/hybrid.png)

*New idea of this window (P-H0 / P-H1, rules fixed before data; QUEUE 19:38-21:31). Spatial, the round-2 DAgger head. (a) Offline, 57,678 held-out states (400 round-3 episodes the head never trained on): u = spread of 16 flow samples of the head's next 5 actions; target = top quartile of the distance between the head's plan and π0.5's label. Comparators at the same budget: time index, gripper state, random. Episode-cluster bootstrap CI. (b) Closed loop, release belt 10 cm/s, n = 200 per arm, no exclusion, Wilson bars, bold = paired cluster bootstrap vs. the head alone (g141). π0.5's plan arrives 3 steps (150 ms, VLA-ULAP's modelled delay) after the frame and runs 5 actions. Left group, π0.5 on 32% of decisions: u-trigger g207, VLA-ULAP's fixed schedule and random g208. Right group, π0.5 at every decision: aligned (plan arrives 150 ms late, runs from its 4th action; g207), arm held for 150 ms then plan from action 1 (g209), zero delay (g209). "acts i-j": which of π0.5's 16 planned actions run per call, my reading of `rt_eval_exp.py` (the next student plan lands 8 steps after each decision). π0.5 server-only, sync E5, stop-and-think at 0 / 100 / 200 / 1200 ms: g127 / g130 / g130 / g129 (server noise unseeded); TurboVLA g183. (c) Pi 5 timing of the deployed numpy flow head (random weights, 1 BLAS thread, median of 30): decision time = 45 ms + extra samples' cost; AUROC from the same offline data.*

**Example.** Our head draws 16 possible plans; when they disagree with each other, π0.5 would usually have done something different (AUROC 0.92, vs. 0.80 for simply "late in the episode"). That holds inside successful episodes and in the first 20 steps, so it is not just "this episode is failing". But route those decisions to π0.5 in closed loop and success does not rise: 61.5, the same as VLA-ULAP's fixed schedule and random calls (62.0 each) and as the head alone (63.5). Calling π0.5 at *every* decision tops out at 67.0, when the arm freezes for 150 ms each time and then runs π0.5's plan from its start: +3.5 [−3.0, +10.5], not significant, and still 6.5 below π0.5 by itself. **So a run-time teacher gives this head little to gain at 10 cm/s, and no trigger beats a schedule.** Why the ceiling is so low: the held-arm arm (67.0) is what π0.5 gets by itself with a ~150 ms pause per 5 actions (70.0 at 100 ms, 69.0 at 200 ms; the right group), and the zero-delay arm runs π0.5's plans 8 actions deep, past its 5-step habit, which costs π0.5 itself ~7 points (66.0 vs. 73.5). **Decision (other session, 00:38): NO-GO for the hybrid; the trigger signal is parked.** The honest framing: a server π0.5 at ≤ 100 ms is still ~6 points better on Spatial; the board policy's case is Object, Goal and running with no server at all. **Novelty, checked by the other session:** sample-dispersion triggers already exist (VLA Handover, 2611.08987: SmolVLA → π0.5 on paused LIBERO; VLA-ULAP 2609.18663 found adaptive triggers no better than a fixed schedule). What is ours: per-decision calls while the object keeps moving, a Pi/Hailo student, and the equal-budget test against ULAP's schedule. **On the board, 16 samples cost 102 ms per decision, over the simulated 100 ms budget; 4 samples keep AUROC 0.90 at 71 ms.**

![LIBERO-Goal by task](../../figures/goal_tasks.png)

*Third suite, LIBERO-Goal, pre-registered replication (g198 rules). Release belt 10 cm/s, belt seeds 5000-8000, 20 episodes per task; tasks 0 (open drawer) and 7 (turn on stove) have fixture targets and cannot move, so n = 160 (8 tasks). π0.5 g198 (zero latency, E5); our demo head g199 and DAgger round-2 head g205 (async d2, E8); TurboVLA CPU (1.18 s, sync), NPU estimate (0.35 s) and zero latency, SmolVLA zero latency: g206. Shaded: wine-bottle tasks. Per-task counts: my computation; overall differences: paired cluster bootstrap (cmp.py, verified).*

**Example.** Goal tasks put things somewhere specific: the bowl on the plate, the cream cheese in the bowl. With objects on a 10 cm/s belt, our demo-only head succeeds 51 times in 100; after two DAgger rounds 65, level with its teacher π0.5 (66.2) and **+14.4 [+5.0, +24.4]** over demos, so the DAgger gain now holds on all three suites. Against TurboVLA it is ahead by 7.5-9.4 at each deployment, but only the zero-latency CI clears 0, so the pre-registered "beats every deployment" rule fails. TurboVLA's three arms (57.5 CPU, 56.9 NPU, 55.6 instant) come out in reverse latency order, which shows how much they move by chance at n = 160. Task 5 shows the latency story directly: ours 14 / 20, π0.5 11, TurboVLA on the CPU 7. Without the two wine-bottle tasks (≤ 3 / 20 for everyone; post hoc, my computation): ours 86.7, π0.5 87.5, TurboVLA CPU 76.7, demo 65.0.


![baselines vs. time per decision](../../figures/baselines_pareto.png)

*Release belt 10 cm/s, belt seeds 5000-8000 (the reused test seeds), 40 clusters, n = 200 per point, no exclusion, Wilson bars; "DAgger − this" = paired cluster bootstrap. x = time per decision on the Pi: ours measured (47.5 ms); TurboVLA-CPU measured (1.18 s, simulated as sync d24, E12); TurboVLA-NPU estimated (~0.35 s, d7; hypothetical, because its DINOv3 vision did not compile for the Hailo); SmolVLA needs ~30 s but was scored at zero latency; MINERVA was run at our delay (d2), plotted at 0.1 s, its Pi time not measured. Dashed orange line: TurboVLA at zero latency (g183, sync, E12), i.e. its skill with free inference. Spatial: g141, g147, g121, g123, g182, g183. Object: g162, g150a, g182, g183. π0.5: g127, g150b. MINERVA on Object is excluded: its public checkpoint is Spatial-only and it scored 0%.*

**Example.** On Object, a bowl passing at 10 cm/s: our 21M policy, re-planning every 47.5 ms, grasps 85 in 100. TurboVLA (216M) on the Pi's CPU pauses 1.18 s per decision and grasps 56.5. Given a hypothetical NPU (0.35 s) it grasps 70.5, and even with free, instant inference it grasps 73. On Spatial the same TurboVLA ties ours at every latency (65.0 / 64.5 / 60.0 vs. 63.5). **So, against proper baselines: ours is never beaten by a Pi-feasible policy, wins clearly on Object even against free inference, and ties TurboVLA on Spatial at 1/7 to 1/25 of its time per decision.** The hollow green points show that this rests on the teacher: our demo-only heads (54.0, 61.5) are *not* ahead of TurboVLA.

![static vs moving](../../figures/static_vs_moving.png)

*Spatial. (a) Still bowls (standard LIBERO) vs. release belt 10 cm/s, n = 200 per point, no exclusion. Big models at zero latency (sync); ours at its real on-board delay (d2, async, E8). Still: π0.5 g126, OFT g190, ours g141; TurboVLA still is from an older batch (g95, 0.35 s stop-and-think, hollow), so its slope is approximate. 10 cm/s: g127, g190, g183, g141. (b) Paired cluster bootstrap on belt seeds 5000-8000 (reused test seeds).*

**Example.** On still bowls OpenVLA-OFT (7.5B) is near-perfect (97 in 100), as in its paper. Put the same bowls on a 10 cm/s belt and give it instant inference, and it grasps 57: fewer than our 21M policy (63.5) running at the Pi's real delay. π0.5 drops from 99 to 73.5 and keeps its lead. What a model scores on static LIBERO says little about how it handles a moving target. As a *teacher*, OFT then did no worse than π0.5 (M1, below): a weaker teacher labelled as usefully.

![where the margin comes from](../../figures/margin_anatomy.png)

*(a) TurboVLA at three deployments (zero latency g183; NPU estimate g182; Pi CPU g121 / g182) vs. our DAgger heads (g141, g162), 10 cm/s, n = 200 each, no exclusion; Object brackets: paired cluster bootstrap (skill) and difference of TurboVLA arms (latency). (b) Spatial success within episode class: "early-lift / collision" = the belt pushes the bowl into another object before or during the lift (58 of 200 episodes; Object has ~0). The other session's decomposition (QUEUE 19:59), descriptive, not pre-registered.*

**Example.** Take a normal Spatial episode (no collision). Our DAgger head and a free-inference TurboVLA succeed equally often (82.5 vs. 82.5), up from 69.0 for our demo-only head. In the 29% of episodes where the belt shoves the bowl into a neighbour, every Pi-sized policy fails ~80% of the time (16-21%), and DAgger adds nothing (17.2 → 15.8). Only π0.5 does better (31.6). So the Spatial tie is a genuine tie, not something the collision class hides. On Object, which has no collision class, DAgger's normal-episode level (85.0) is 11.6 above TurboVLA's (73.4). That gap is the "skill" bar in (a).

![dagger variants](../../figures/dagger_variants.png)

*(a) Each variant vs. the plain DAgger head of its suite (g141 Spatial, g162 Object), release belt 10 cm/s, n = 200 per arm, no exclusion, paired cluster bootstrap; all rules fixed before data. g144 round 3; g185 TILDE-style takeover (arXiv 2610.25376); g186 mean of 3 training-seed heads' plans, shared flow noise; g187 labels kept only from successful student episodes (after arXiv 2610.20989); g188 failed-episode frames up-weighted to equal total weight (×1.49 Spatial, ×2.98 Object); g192 dagger2 + one round labelled by OpenVLA-OFT (vs. dagger3: +3.0 [−2.0, +8.0]). (b) g184 collection, 400 student episodes at 0 / 5 / 10 cm/s, belt seeds 71000-74000: π0.5 takes over when the student hasn't lifted by step 97 or succeeded by step 143. Split by trigger: my computation from the collection files.*

**Example.** In 63 collection episodes our head had lifted the bowl but still hadn't placed it by step 143, about twice its usual episode length. π0.5 then took over with at least 136 steps left, and still finished only 10 of them. A teacher can only teach what it can do: from the states where our student gets stuck, π0.5 mostly can't do it either. That is the first measured reason for the plateau, though whether those states are recoverable at all was not tested (the OFT takeover probe was not run before the OFT servers stopped). The other three results fit one picture. Throwing away π0.5's labels on failed episodes costs 5-7.5 points, so those labels matter. Up-weighting them gains nothing, so plain DAgger already uses them enough. Averaging the plans of three heads loses 3 points, because the mean of two good grasps can be a bad one.

![teacher saturation](../../figures/teacher_saturation.png)

*Spatial, release belt 10 cm/s, belt seeds 5000-8000 (reused test seeds), n = 200 per point, no exclusion, Wilson bars; differences by paired cluster bootstrap. (a) Our head (async d2, E8) by DAgger round: demos g132, round 1 g136, round 2 g141, round 3 with π0.5 labels g144, round 3 with OpenVLA-OFT labels g192 (M1; OFT's 8-action labels stitched to 16). Dotted lines: each teacher's own success at zero latency on the same belt (g127, g190) and TurboVLA at zero latency (g183). "Student − OFT itself" is post hoc, my computation. (b) Interface probe: same head and recipe on 14 × 14 RN50-layer-3 features, demo g194, one π0.5 round g195 (vs. g132 / g136).*

**Example.** π0.5 grasps 73.5 moving bowls in 100, OFT only 57. Let each label one more round of our head's own mistakes, and the head ends at 61.0 with π0.5 and 64.0 with OFT, a tie (+3.0 [−2.0, +8.0]). The OFT-taught head even beats OFT itself by 7 (it inherited two π0.5 rounds first). So a better teacher no longer buys a better student after round 2. **Whatever caps the head is on the student's side.** Capacity is already excluded (6× bigger head, g169). The remaining suspect is what the head sees: 49 tokens of 64 numbers. The probe of that (b) used a 14 × 14 grid from an earlier RN50 layer. As a demo head it lost 24.5 points (that encoder was already known to be weak). After one π0.5 round it reached 63.0, level with the deployed head (+3.5 [−3.0, +10.5], rule not supported). A student that starts 24.5 points lower ends in the same place.

![ceiling by episode class](../../figures/ceiling_classes.png)

*Spatial, release belt 10 cm/s, n = 200 per policy, no exclusion overall. Normal-episode success = `cmp.py` per-arm rate with belt-collision (early-lift) episodes excluded; collision-class success = remaining successes / remaining episodes. Grey lines: equal overall success at the ~71 / 29 class mix. Green: g136, g195, g141, g144, g192, g185, g188, g169. TurboVLA g183, OFT g190, π0.5 g127, demos g132 / g194. My computation, descriptive, not pre-registered; collision-class n ≈ 58, so each green point's CI is about ±10.*

**Example.** Split each policy's 200 Spatial episodes into the ~142 normal ones and the ~58 in which the belt shoves the bowl into a neighbour. Every DAgger head, whichever teacher, grid or head size, lands in one small box: about 81% of normal episodes and 16% of collision episodes. TurboVLA with free inference lands at the box's edge (82.5 / 21). π0.5 sits well outside it on both axes (90 / 32). So the "~63% ceiling" is not the task: π0.5 shows that a policy can do better in normal episodes. Of its 10.8-point lead over the heads, 6.4 points come from normal episodes. The collision class is a second, smaller share (4.4). Something that all Pi-sized students lack and π0.5 has caps them, plausibly its pretrained 3.6B backbone. A smaller-student method would have to target that.

![interface resolution](../../figures/interface_resolution.png)

*Spatial demo-only heads: same head, recipe and demos; only the encoder at train and test differs. Release belt 10 cm/s (dark) and still (light), belt seeds 5000-8000 (the reused test seeds; the launch note says "fresh"), n = 200 per bar, no exclusion, Wilson bars; brackets by paired cluster bootstrap. Deployed: g132. rn50x4 teacher at 224 px (7 × 7) and 448 px (14 × 14), PCA-64 (73.7% variance kept at 14 × 14): g196. RN50 layer 3: g194.*

**Example.** Give the same small head a 4× finer view of the scene: 196 feature tokens from a 448 px image instead of 49 from 224 px, same encoder weights. At 10 cm/s it grasps 38.5 bowls in 100 instead of 36.0, which is no real change. The surprise is the left pair. Our Pi encoder, distilled from that same rn50x4 and trained with noise, lets the head grasp 54 moving and 92 still bowls; the original rn50x4 manages 36 and 68. The likely reason, untested: the training demos come from compressed video, the test frames are clean renders, and only the noise-trained encoder bridges the two. That makes the resolution test weaker than it looks (12:45 review).

![object and board](../../figures/object_board.png)

*(a) LIBERO-Object, release belt 10 cm/s and still, our heads at E8, π0.5 at its native E5, n = 200, no exclusion, Wilson bars (g150a / g150b / g162). Circles: training seeds 1 and 2 (g163). Diamond: both DAgger rounds re-collected on new belt seeds (g164). (b) Real Pi 5 + Hailo-8L, one serial board client, 20 clusters × 5 episodes per bar, vs. simulation on the same 20 clusters (g156, g167). Spatial DAgger r2 at E5 was not run in simulation; it is compared with the demo-only head on the board.*

**Example.** On the real board, Object bowls moving at 10 cm/s: the demo-only head grasps 63 of 100 and the DAgger head 83, each deciding in ~46 ms. That is the project's claim in one line: a 12M head on a $130 board, taught by a 3.6B model that cannot run there, gains 20 points.

The cost: on the same 20 clusters the DAgger heads score 5-6 below their simulation (Object 83 vs. 88, Spatial 58 vs. 64), while the demo heads match (52 vs. 53, 63 vs. 60). The DAgger heads track the bowl twice as strongly (tracking gain 0.32 vs. 0.16). One untested explanation is that they pass any board difference, such as the NPU's 8-bit features, through more strongly.

![camera story](../../figures/camera_story.png)

*Spatial, release belt 10 cm/s, async d2, E8, n = 200 per bar / point, no exclusion, Wilson bars; differences by paired cluster bootstrap. (a) Stress test (Gaussian blur σ 1.5 px + noise σ 0.02 on the simulator frame, inside our encoder only): g173, g177, g181, g176. "Blurred round" = one DAgger round (40 jobs, belt seeds 51000-54000) in which our head saw the degraded frame; π0.5 labelled either the same degraded frame (g180) or the clean one (g175). (b) g178, degradations not used in training. (c) g179: motion blur rendered physically from 5 sub-frames over the simulator states during the exposure; clean points g141 / g176. Superseded figures: camera.png, camera_fix.png.*

**Update 17:08: the camera method is superseded by plain augmentation (next figure).** **Example.** In the stress test the plain head sees a soft, grainy frame and catches the moving bowl 26 times in 100. One extra round driven with that camera brings it to 53.5 even when π0.5 also only sees the blurred frame; letting π0.5 look at the sharp frame instead adds another 8.5 (62.0, back to the clean level). A sharp extra round makes things worse (13.5). **But a physically plausible camera doesn't need any of this:** with real exposure-time motion blur (10-40 ms, the bowl smearing 1-4 mm) the plain head stays at 59-61.5 vs. 63.5 clean, with no dose-response. The stress test was much harsher than motion blur at this speed. Lighting, colour, lens and real-sensor effects are not modelled.

![camera vs. baseline](../../figures/camera_baseline.png)

*The same degraded camera applied to every policy's input, including the remote TurboVLA server (zero latency). Spatial, release belt 10 cm/s, belt seeds 5000-8000 (reused test seeds), n = 200 per bar, no exclusion, Wilson bars; bold: paired cluster bootstrap vs. TurboVLA. (a) Training degradation (blur σ 1.5 px + noise σ 0.02): TurboVLA g197; plain DAgger g173; privileged round seed 0 g176, seed 1 g202; feature augmentation (Pi-encoder features of degraded demo frames, p = 0.5, + clean DAgger rounds 1-2) g203. (b) Held-out degradation B (blur 1.0 px + brightness ×0.7): g201, g178, g178, g204.*

**Example.** Blur the camera for everyone. TurboVLA, with a DINOv3-based vision stack and free inference, still grasps 45.5 moving bowls in 100. Our plain head drops to 26. Train our head on blurred inputs, either with an extra π0.5 round (62.0) or just by feeding it blurred versions of the demo frames (60.0, no teacher calls), and it grasps ~60, 14-16 more than TurboVLA. Now change the blur to one neither saw in training (1 px, 30% darker): TurboVLA keeps 58.5 and every trained head ties it (60-61.5). So the 21M head becomes as robust as the 216M baseline on the degradation it trained for, and only level with it on others. The "privileged" ingredient that mattered in g181, pairing a degraded input with a clean label, is something plain augmentation already has.

![speed scope](../../figures/speed_scope.png)

*Spatial, DAgger 2 rounds vs. demo-only, both at E8; release belt, async d2, belt seeds 5000-8000, n = 200 per point, no exclusion; paired cluster bootstrap. still: g141 / g132; 5 and 15 cm/s: g166; 10 cm/s: g141 / g147. DAgger data was collected at 0, 5 and 10 cm/s only.*

**Example.** At 15 cm/s the bowl moves 0.75 cm per control step, 50% faster than in development. The demo-only head catches it 47 times in 100, the DAgger head 61 or 62. Nothing at that speed was in its training data. π0.5's labels taught it to *track* the bowl (tracking gain 0.16 → 0.32, π0.5 0.34), and tracking carries over to faster belts. The method was developed at 10 cm/s, where the gain happens to be the *smallest* of the three moving speeds, so the 10 cm/s headline understates it.

![plateau and joint head](../../figures/plateau_joint.png)

*(a) Spatial, 10 cm/s, release belt, no exclusion, n = 200 per arm, paired cluster bootstrap; each variant vs. its reference DAgger head (g144, g152, g151, g169, g168, g172). Grey band: ±3 points. (b) g170: one head trained on both suites' demos + DAgger rounds 1-2 vs. the per-suite heads (g141 / g162), white-on-dark = difference [95% CI].*

**Example.** The bigger head has 2048-wide layers and 6 blocks instead of 1024 and 4, about 6× the compute. It fits the training labels slightly better (validation L1 0.117 vs. 0.120) and succeeds no more often (60.5 vs. 61.0). Whatever caps the Spatial head at ~62%, it is not the head's size. The remaining suspects (the 7 × 7 × 64 perception interface, and what π0.5 can teach from the student's states) need new data to test. On the board, the extra compute would be wasted.

![execution interval](../../figures/exec_interval.png)

*(a) Spatial, release belt 10 cm/s, n = 200 per point, no exclusion. E = actions executed from each 16-step plan before replanning. dagger3: g144 / g154 / g160; si3v: g121 / g159; demo-only: g147 / g157; stitched labels: g161. (b) E5 − E8 with 95% paired cluster-bootstrap CIs: g157, g159, g154, g168, g156 (board, n = 100), g165 (Object).*

**Example.** The 5-step interval was the "new best" 13 hours ago (68.5). Six heads later it helps one head (round 3 on Spatial, +7.5), and no other: −2.0, 0.0, +0.5 and −5.5 for the others, +7.0 n.s. on the board. A single +7.5 among six contrasts with intervals of about ±5 is roughly what chance plus a little selection produces. It is now reported as a non-robust observation.

![dagger and gain](../../figures/dagger_gain.png)

*(a) Spatial, our small head, demos + DAgger rounds labelled by π0.5, at E8; release belt, async d2, belt seeds 5000-8000, 40 / 40, no exclusion, Wilson bars. Open markers: training seeds 1 and 2 (g145). (b) Tracking gain (g140), still scenes, T = 30. RMD heads (g153) reach the same 0.32-0.33: the gain saturates at π0.5's level.*

![where the gap is](../../figures/gap_phases.png)

*Spatial, release belt 10 cm/s, no exclusion, n = 200 per policy, all at E8 except π0.5 (its native E5). (a) Success by episode class. (b) How episodes end, from `--trace` runs: ours are exact replays (g147); π0.5's are the same cells with unseeded server noise (g148: 69.0 vs. 73.5).*

| Claim | Evidence (release belt 10 cm/s unless noted) | Verdict | Change since 03:37 |
|---|---|---|---|
| **DAgger with π0.5 labels beats demo-only** | Spatial: 3 training seeds **+8.5 [+5.2, +11.8]**. Object: 3 training seeds **+19.0 [+13.7, +24.5]**; new collection **+24.5 [+19.0, +30.5]**. **Goal +14.4 [+5.0, +24.4]** (g205) | **Confirmed: 3 suites; 2 × 3 seeds, 2 collections (rules)** | – |
| …at every belt speed (g166) | still +7.0; 5 cm/s **+15.5**; 10 cm/s +9.5; 15 cm/s (unseen) **+14.5 [+7.0, +22.0]** | **Holds (rule)**; the gain persists at an unseen speed | – |
| **…on the real Pi 5 + Hailo-8L** (g156, g167) | Object **+20.0 [+9.0, +32.0]** (83 vs. 63; rule ≥ +10, CI > 0); Spatial E8 +6.0 [−4.0, +16.0]; **Goal +20.8 [+11.7, +31.7]** (65.0 vs. 44.2, g210; rule ≥ +7, CI > 0) | **Holds on Object and Goal (rules)**; Spatial point passes only. *Clean simulated frames only* | ▲ Goal |
| **…under a degraded camera** (g173a) | 1.5 px blur + 2% noise: **+14.0 [+4.0, +24.0]** (26.0 vs. 12.0) | **Holds (rule)** | – |
| **No Pi-feasible baseline beats ours** (B1, B2, g183) | Object: TurboVLA CPU **+28.5**, NPU +14.5, zero latency **+12.0 [+5.5, +18.5]**; SmolVLA **+26.5**. Spatial: TurboVLA −1.5 / −1.0 / +3.5 (ties), MINERVA +8.5, SmolVLA +26.0. **Goal (g206):** TurboVLA CPU +7.5 [−0.6, +15.0], NPU +8.1 [−0.6, +18.1], zero latency +9.4 [+1.3, +16.9]; SmolVLA +25.0 | **Holds (rules)**: Object better under any deployment; Spatial tie; **Goal not supported (rule needs all CIs > 0), ahead by 7.5-9.4** | – |
| Object margin = teacher skill + latency (g183) | vs. free-inference TurboVLA +12.0; latency adds +16.5; demo-only head 61.5 < TurboVLA 73.0 | Decomposition (descriptive) | – |
| A realistic camera keeps the policy working (g179, g178 A) | motion blur 10 / 20 / 40 ms: −2.0 / −4.5 / −2.0, n.s.; noise 4% + 0.75 px −2.5 | **Yes** at 10 cm/s (lighting / lens not modelled) | – |
| Under a harsh camera (1.5 px), training on degraded inputs restores it (g176, g181, g203) | privileged round 62.0; plain feature augmentation 60.0: privileged − aug **+2.0 [−4.0, +8.0]**; aug clean 62.0 (no harm) | **Yes, but privileged adds nothing over augmentation (rule)**; camera method not a contribution | – |
| …beats TurboVLA under the same degraded camera (g197, g202, g203) | privileged seed 0 / 1: **+16.5 / +13.5**; augmentation **+14.5 [+8.5, +21.0]**; plain head −19.5 | **Yes (rules)** on the trained degradation; 2 seeds | – |
| …beats TurboVLA on a held-out degradation (g201, g204) | blur 1 px + 30% darker: privileged +1.5 [−4.0, +7.0], augmentation +3.0 [−3.0, +9.0]; plain −8.5 | **No (rules): tie** | – |
| …on unseen degradations (g178) | darker + 1 px +10.0 [+3.5, +17.0]; noisier + 0.75 px +1.0 (nothing lost) | Partial | – |
| No sim-to-board loss | Spatial / Object / Goal, demo: −1.0 / +3.0 / −5.0; DAgger: −6.0 / −5.0 / **−1.7 [−7.5, +4.2]** | **Small losses (0-6) for both kinds of head**; the DAgger-specific pattern did not replicate on Goal (descriptive) | ▼ g210 |
| LIBERO-Goal (3rd suite): the student reaches its teacher (g198, g199, g205) | π0.5 still 98.0 (gate ✓), 10 cm/s 66.2; DAgger head 97.5 / 65.0: − π0.5 at 10 cm/s **−1.2 [−8.1, +6.9]**; demo head 95.0 / 50.6 | **Yes (descriptive)**, as on Object | – |
| The head's flow-sample spread flags where π0.5 would act differently (P-H0, offline) | AUROC **0.922 [0.913, 0.931]** vs. time index 0.801, gripper 0.566; within successful episodes 0.933, first 20 steps 0.930; 4 samples 0.899 | **Yes (rule)**; not new as a signal (VLA Handover 2611.08987 uses sample entropy) | – |
| The uncertainty trigger beats VLA-ULAP's fixed schedule / random at equal budget (P-H1 (a), (b), g208) | q = 0.32: u 61.5 vs. fixed 62.0 **−0.5 [−6.5, +5.5]**, vs. random 62.0 **−0.5 [−5.5, +4.0]** | **No (rules)**; matches ULAP's own finding | – |
| Calling π0.5 at run time lifts the on-board head (P-H1 (c), g207, g209) | u-trigger **−2.0 [−6.5, +2.5]**; every decision: aligned −1.0, **arm held +3.5 [−3.0, +10.5]**, zero delay +2.5 [−4.0, +9.0] | **No (rules) → NO-GO (00:38).** Zero-delay arm runs π0.5 8 actions deep (π0.5 itself loses ~7 that way) | – |
| **Board or server: the on-board head vs. π0.5 on a server with a round trip** (g130, g129, g211) | ours − π0.5 at 100 / 200 ms: Spatial **−6.5** / −5.5; Object +3.0 / **+6.0 [+1.0, +11.0]**; Goal +0.0 / (running) | **Object: tie at 100 ms, board wins at 200 ms (rules). Goal: tie at 100 ms. Spatial: server wins at 100 ms** | ▲ g211 |
| Object: the student matches π0.5 | moving +5.0 [−0.5, +10.5]; still +4.5 [+1.5, +8.0] (simulation) | **Matches** in our harness | – |
| One head for both suites (g170) | Spatial −3.0 [−7.5, +1.0]; Object −0.5 [−5.0, +4.5] | **Passes (rule ≥ −3), at the boundary on Spatial** | – |
| Capacity limits the distilled head (g169) | 6× bigger head −0.5 [−4.0, +3.0] | **No**: 5th plateau explanation ruled out | – |
| Replanning every 5 steps helps the distilled head | dagger3 Spatial +7.5; **dagger2 Spatial 0.0 [−5.5, +5.5]** (g168); Object −5.5; board +7.0 n.s. | **Not robust: one head of six** | – |
| "Run the student on its teacher's clock" | Spatial cliff (g160 ✓); stitched labels ✗; Object ✗ | **Withdrawn** | – |
| DAgger head beats what we ship (si3v) | +10.5 [+5.0, +16.0], each at its best setting | **Holds** (reused seeds) | – |
| A second teacher lifts the plateau (M1, g192) | dagger2 + OFT round 64.0 vs. + π0.5 round 61.0: **+3.0 [−2.0, +8.0]**; vs. dagger2 +0.5; vs. TurboVLA 0 latency −1.0 | **No (rule; predicted)**: two teachers 16.5 apart give the same student | – |
| Perception interface limits the head (g194, g195) | 14 × 14 layer-3: demo 29.5 (−24.5); after one π0.5 round **63.0 vs. 59.5: +3.5 [−3.0, +10.5]**; DAgger-gain DiD +28.0 [+18.0, +39.0] (post-hoc rule, floor effect) | **Not supported (rule)**; confounded (different trunk); the student converges to the same ~63 | – |
| Interface resolution limits the head (g196, resolution only) | same rn50x4 weights, 14 × 14 vs. 7 × 7 demo heads: 10 cm/s **+2.5 [−5.0, +10.0]**; still −6.0 [−17.5, +5.5] | **Not supported (rule S1)**; tested on a degraded encoder (36%, see next row), demo heads only | – |
| The distilled Pi encoder beats its teacher encoder in closed loop (g196 vs. g132) | same demo head: 54.0 vs. 36.0, **−18.0 [−26.0, −10.5]**; still 92.0 vs. 68.0 | **Yes (descriptive)**; cause untested (compressed-video training frames?) | – |
| The Spatial ceiling is shared by Pi-sized students, not set by the task (episode classes) | 8 DAgger heads + TurboVLA: normal ~79-84%, collision ~12-21%; π0.5 90.2 / 31.6; 6.4 of π0.5's 10.8-point lead is in normal episodes | **Descriptive (my computation)**; argues against a task ceiling. Failed collision episodes are mostly simulator ejections (other session, 15:01, from traces) | – |
| More DAgger rounds; RMD; more data; self-imitation on top (g172) | −2.5 / −1.5 / +1.0 / **−1.0 [−5.0, +2.5]**, all n.s. | **No; plateau** | – |
| Teacher takeover / 3-head ensemble / failure up-weighting lift the head (g185, g186, g188) | Spatial +0.0 / −3.0 / +0.0; Object −3.5 / +1.0; none beats TurboVLA on Spatial | **No (rules)**; π0.5 rescues 19.7% of stuck episodes (g184) | – |
| **Ours beats the static-LIBERO leader OpenVLA-OFT on moving bowls** (g190) | OFT still 97.0 (gate G2 passes) → 10 cm/s 57.0 at zero latency; ours **+6.5 [+1.0, +12.0]**; OFT − π0.5 −16.5, − TurboVLA −8.0 | **Yes (reference, Spatial only; OFT not Pi-feasible)** | – |
| π0.5's labels on *failed* student episodes matter (g187) | success-only filtering: Spatial **−5.0 [−9.5, −0.5]**, Object **−7.5 [−12.5, −2.5]** | **Yes**: opposite of the LLM finding (2610.20989) | – |
| 2 flow steps suffice (35 ms) (g173b) | −3.5 [−9.0, +2.0] | **Not shown** (rule ≥ −3) | – |
| π0.5's labels transfer its tracking gain | demo 0.16, DAgger 0.32, π0.5 0.34 | **Yes; saturates** | – |
| Ours is less latency-sensitive than π0.5 | π0.5 cost − ours at 1.2 s +8.5 [+3, +14] | **Supported**; cause unknown | – |
| Latency (≤ 1.2 s) matters for our heads | 10 / 15 / 20 cm/s: +2.0 / +1.5 / +2.0, n.s. | **No** | – |
| Ours beats SmolVLA (450M) | +16.5 / +20.5; B1 vs. zero-latency SmolVLA +26.0 | **Holds** | – |

*Details of every test are in §3c.*

**Running now** (finished since 03:37: g210 Goal on the board, PASS; g211 Object both latencies and Goal 100 ms; /SSD cleanup 151 → 266 GB free):
- **g211, Goal at 200 ms:** 6 / 32 jobs (trend only).
- **g212, P-V0 oracle best-of-K headroom** (Spatial, dagger2, 10 cm/s): the head draws K plans and the one nearest π0.5's plan on the same frame is executed (π0.5 query free in simulated time, so an upper bound for a learned verifier). Rule (a): oracle-K4 − dagger2 CI > 0 → train a verifier; neither K passes → NO-GO for verifier selection. **Partial, trend only:** K = 4 64.4 vs. 65.6 on the same 90 episodes; K = 16 62.5 vs. 67.5 (n = 80). Flat to negative so far.

**Review of progress and of the project, with constructive criticism: §8d.**

---

## 0. Preliminaries

**Hardware.** Raspberry Pi 5 (4-core CPU, 8 GB RAM) plus a Hailo-8L NPU (int8, about 13 TOPS, too little on-chip memory for a ResNet-50).

**Policy, split across the two chips:**

```
camera frames (2 views) ──► NPU: CLIP ResNet image encoder ──► 7×7 grid × 64 features
                                                                  │
robot state + instruction ─────────────────────────────────────────┤
                                                                  ▼
                            CPU: small flow-matching head (NumPy) ──► 16 future actions
```

On the Pi this first took **60 ms** per decision (ResNet-50 on the NPU, 41 ms for two frames; CPU head about 19 ms). With the distilled student (appendix A) it is now **45 ms** at 4 flow steps. The arm executes 8 of the 16 actions, then switches to the next plan.

**Test: LIBERO-Spatial in simulation**, 10 tasks of the form "pick up the black bowl … and place it on the plate", with three changes:

| Change | Why |
|---|---|
| Time keeps running at 20 Hz while the policy thinks; a delay of *d* steps is *d* × 50 ms | A real robot doesn't pause for inference |
| The bowl slides at 0-10 cm/s and reverses direction at random times | A moving target makes latency matter; random reversals stop a slow policy from getting lucky with timing |
| A trial counts only when the bowl is lifted 3 cm | A bump or brush isn't a grasp |

**Two ways to handle the wait** (`a` = action from the old plan, `·` = arm holds still):

```
keep executing    plan ready ──►|  think (d steps)  |──► new plan ...
(async)           arm:  a a a a a a a a  (keeps executing the old plan)

stop and think    plan ready ──►|  think (d steps)  |──► new plan ...
(sync)            arm:  · · · · · · · ·  (holds still)
```

**Terms.** *Encoder*: the image network on the NPU (`rn50sp` = CLIP ResNet-50, deployed). *Self-imitation*: fine-tune the policy on its own successful episodes, one round of reinforcement learning with a 0/1 reward. *Seed*: random seed of a fine-tuning run.

**Reading the numbers.** Success % over 100 episodes on starting scenes never used in training (about ±10 points) unless noted. Learning results average 3 fine-tuning seeds.

---

## 1. Speed vs. size on the board: who wins, and why

![belt rule](../../figures/belt_rule.png)

*Ours − rival (last row: ours − ours without self-imitation). Grey: standard belt. Blue: release belt, 40 / 40 clusters, 95% cluster-bootstrap CI, no exclusion.*

![example episode](../../figures/example_episode.png)

Same scene, belt at 5 cm/s. Our policy (NPU encoder, CPU head, **60 ms** per decision) lifts the bowl at 4.7 s. SmolVLA (605M parameters, **30 s** per decision on the Pi) hasn't moved yet. Its first action, at about 32 s, is based on where the bowl was at t = 0.

| 5 cm/s | Ours (real Hailo-8L) | SmolVLA |
|---|---:|---:|
| at real Pi latency | **49-52** | **2-4** |
| if inference were instant | 46-48 | 40-48 |

**Final recipe vs. SmolVLA across belt speeds, both at their real Pi latency (g47):**

![speed vs smolvla](../../figures/speed_vs_smolvla.png)

SmolVLA holds the arm still while it thinks (the best mode for long delays, §3), yet it reaches only 44% on a still object and 14% at 2.5 cm/s. Our recipe stays at 86-98% up to 2.5 cm/s. (Ours at 0/5/10 cm/s: 3-seed simulation means. At 1 and 2.5 cm/s: n=50. SmolVLA: n=50.)

**Fair big-model baseline: SmolVLA with zero latency, replanning every step as designed (g67), 200 episodes per cell:**

| Success % | still | 5 cm/s back-and-forth | 10 cm/s random |
|---|---:|---:|---:|
| SmolVLA, instant inference | 74.4 | 44.4 | 31.6 |
| **our final recipe at the board's delay (3 seeds, simulation)** | **92** | **65** | **47** |

Even if SmolVLA's 30 s inference became free, our 9.9 ms-per-frame policy would still lead: +18.2 [+12.2, +24.6] still, +26.1 [+17.9, +33.7] at 5 cm/s, +24.3 [+13.2, +35.5] at 10 cm/s (paired over matched scenes, belt-collision episodes excluded). SmolVLA's 74% still matches the 77% measured in the cost study, so the setting is right. Fast inference isn't the only advantage: our small policy is also better at the task.

**Recent compact baselines, run in our own harness (Q30, same scenes, 3 seeds of ours, ours − baseline):**

| Baseline (size) | Delay | Still | 5 cm/s back-and-forth | 10 cm/s random |
|---|---|---:|---:|---:|
| MINERVA (0.54M) | board, 100 ms | +2.5 | **+21.9 [+14.2, +29.9]** | **+13.6 [+5.4, +21.7]** |
| MINERVA | zero (its paper's setting) | +1.5 | **+16.5** | **+15.9** |
| TurboVLA (216M) | board, 100 ms | +3.0 | −2.4 [−8.7, +4.2] | −5.2 [−15.2, +4.0] |
| TurboVLA | zero (its paper's setting) | +2.5 | −2.3 | −4.1 |

- **MINERVA** ties on still bowls but loses by 13-22 points on moving ones, even at zero latency: small enough for static LIBERO isn't enough for motion. **It replicates on fresh belt seeds (g94):** +17.4 [+8.5, +26.5] at 5 cm/s, +15.8 [+6.1, +25.5] at 10 cm/s. The same fresh-seed check for TurboVLA and SmolVLA (g96) follows.
- **TurboVLA ties with ours at equal latency** (every interval spans 0), with 10× the parameters. The difference is the board: on the Pi CPU it takes **1.18 s per decision** (measured, ONNX, 4 threads). Fairly deployed (vision on the Hailo, the rest 108 ms on the CPU) it would take ≈ 0.33-0.41 s; its vision encoder failed to compile for the Hailo after four attempts, so this stays a bracket (delay 7-8).

**How the TurboVLA margin shrank as the comparison got fairer** (ours − TurboVLA, stop-and-think, its better mode):

| Step | What changed | 5 cm/s | 10 cm/s |
|---|---|---:|---:|
| 1. TurboVLA CPU-only, 1.18 s (g90s) | as it runs today | +14.6 | **+39.9** |
| 2. ≈ 0.4 s, delay 8 (g92) | vision on NPU (estimated) | +15.2 | +17.7 |
| 3. ≈ 0.35 s, delay 7 (g95) | its best delay | +7.9 | +15.1 |
| 4. fresh belt seeds only (g102, C11 rule) | replication | +7.1 n.s. | **+2.7 n.s.** |
| 5. official normalisation stats, 8 seeds (g107, C28) | correct TurboVLA config | +7.7 [0.0, +15.9] | +11.7 [+2.9, +20.3] |
| 6. same, ours **without** self-imitation | one-sided training removed | −4.0 n.s. | −0.2 n.s. |
| 6'. 5 cm/s on the random belt (g103, d7) | no back-and-forth phase luck | +2.0 n.s. | – |
| **7. release belt (g117p, 40 / 40)** | belt no longer drags a gripped bowl | – | **−7.4 [−13.3, −1.8]** (no exclusion −5.8) |
| 8. Holm over the 7 headline comparisons (C27) | multiplicity | +7.7 → p 0.075 | −5.8 → p 0.075 |

**Example of the belt artefact.** On the standard belt the bowl keeps sliding until it is 3 cm in the air. TurboVLA stops-and-thinks for 0.35 s with the fingers on the rim, and the belt pulls the bowl out; ours, deciding every 45 ms, has usually lifted by then. With a belt that stops once the gripper closes, TurboVLA's pauses cost nothing, and it is ahead.

**Equal latency, equal chunk (C31, g111, both stop-and-think at 0.4 s, 10 cm/s random):**

| Actions executed per decision | Ours | TurboVLA | Ours − TurboVLA |
|---|---:|---:|---:|
| 8 (ours' default) | 26.5 | 41.0 | −14.6 [−25.7, −3.5] |
| 12 (TurboVLA's default) | 37.3 | 37.5 | **−0.2 [−12.5, +12.9]** |

At matched latency and chunk the two policies are equal, so "TurboVLA tolerates pausing better" was just fewer pauses. Whether a *fast* TurboVLA would beat ours is the open counterfactual (g109c, TurboVLA at d2 / d4).

**Standard-belt scoreboard (all baselines, for reference):**

![scoreboard](../../figures/scoreboard.png)

**Bottom line for §1:** on the standard belt the small policy wins against every VLA as it runs on the board, and against SmolVLA and MINERVA the fresh seeds replicate (SmolVLA +22.4 / +16.8, MINERVA +17.4 / +15.8). **On the release belt (g121, final) TurboVLA ties even at 1.18 s per decision, and MINERVA is beaten only at 5 cm/s (+12.0).** The latency advantage exists where a slow rival's pause lets the object escape, and the belt rule decides how often that happens. SmolVLA stays far behind on both belts.
- **SmolVLA with its vision on the NPU (Q29), for equal hardware:** its encoder at 224 px runs at 111 ms per frame on the Pi's Hailo-8L (its native 512 px doesn't compile), but its language/action part still takes 21.1 s on the CPU, so a decision still takes ≈ 21.3 s. The NPU can't rescue it.

**How much of our lead is the moving-belt training? (g91: our policy without self-imitation, same cells, board delay; base − other)**

| | still | 5 cm/s b&f | 10 cm/s random |
|---|---:|---:|---:|
| vs. ours with self-imitation | −5.5 | −10.1 | −11.0 |
| vs. MINERVA | −2.9 (tie) | **+11.8** | +2.6 (tie) |
| vs. TurboVLA, equal delay | −2.5 (tie) | **−12.6** | **−16.2** |
| vs. SmolVLA, zero delay | **+12.6** | **+20.9** | +12.6 |

Self-imitation on the moving belt is worth +5 / +10 / +11 points. Without it, TurboVLA (216M, pretrained, never trained on moving objects) beats our base policy by 13-16 points at equal delay. **The honest claim: against a strong compact VLA, our advantage is speed plus moving-belt training, not a better architecture.** Against SmolVLA the lead holds even without it.

### 1b. Is self-imitation a skill or a fit to the test belt? (C30: a skill; g125: survives the release belt) — and does it lift other policies? (C23: not shown)

Our self-imitation data came from the same belt the evaluation uses (random direction along y, 0-10 cm/s, same 10 tasks). The baselines never saw that motion. Test: evaluate with the belt along **x** (toward / away from the robot), a motion absent from all training.

```
            trained motion (y)          unseen motion (x)
 belt:      ← bowl →                    ↑ bowl ↓
            (sideways)                  (toward / away from the arm)
```

| 5 cm/s random belt | SI (3 seeds) | no SI | SI gain |
|---|---:|---:|---:|
| trained axis y (g103 / g110b, 40 clusters) | 79.7 | 77.0 | **+2.7 [−1.9, +7.5]** |
| unseen axis x (g110, 40 / 40 clusters) | – | – | **+8.4 [+3.7, +13.5]** |
| back-and-forth along y (g91, for reference) | – | – | +10.1 |

**Verdict (16:23 UTC, g110 complete): transfers.** The gain on the unseen axis is +8.4 with CI > 0, so self-imitation teaches a moving-object skill, not the test belt. The near-zero gain on the random-y cell is the outlier: both arms sit at ~75-80% there, close to the policy's still-bowl ceiling. *Caveat (from my last review): the rule compares against the y gain, which is ≈ 0, so it was easy to pass; the x gain standing on its own (CI > 0) is the stronger evidence.*

**Does the recipe lift TurboVLA too? (C23 / C32, final, g120 160 / 160, verdict 06:08 UTC).** TurboVLA fine-tuned on 399 of its own moving-belt successes + demos (one round) vs. a control fine-tuned on demos only, same steps; stop-and-think d7, 8 belt seeds, 40 clusters:

| Gain from one SI round | Per-arm exclusion | No exclusion |
|---|---|---|
| 5 cm/s back-and-forth | +4.0 [−1.6, +10.1] | +2.5 |
| 10 cm/s random | +5.1 [−2.9, +13.0] | +4.3 |

**Verdict: transfer not shown.** The rule needs CI > 0 and ≥ +5; both CIs include 0. The direction matches ours (our gain took three rounds; this was one). vs. the released checkpoint: +5.4 [+0.6, +10.7] / +5.6 [−4.0, +15.0]. A second TurboVLA round (~5 h) is a proposal only.

**Release-belt check (g125, verdict 12:31 UTC, 40 / 40 per cell, fresh seeds, no exclusion):** si3v seed 0 − no-SI base = **+7.0 [+2.0, +12.0] at 10 cm/s**, +8.5 [+2.5, +15.0] at 5 cm/s (no-SI: 51.0 / 59.0 vs. 58.0 / 67.5). The rule (CI > 0 at 10 cm/s) is met, so the self-imitation gain is not a belt artefact. *Single training seed on the release belt; the 3-seed standard-belt gain was +11 / +10.*

*Correction:* my 04:50 interim (145 / 160) read +9.2 [+0.8, +17.1] at 10 cm/s and called this "the cleanest positive result". The last 15 jobs moved it to +5.1. That was a verdict-shaped sentence on partial data, the very thing the partial-data rule warns against.

## 2. On the Hailo-8L, latency follows model bytes, not compute

![chip latency vs size](../../figures/chip_bytes.png)

The chip can't hold a ResNet-50's weights, so it reloads them for every frame.

| Encoder change | Compute | Weights | ms / frame |
|---|---:|---:|---:|
| `rn50sp` (deployed) | 5.4 GMAC | 23.5 M | 20.5 |
| input 224 → 160 px | **½** | same | 19.9, no gain |
| drop the last stage | ≈ same | **⅓** | **8.9** |
| CLIP ResNet-50x4 | 2.2× | 2.8× | **57.2** (predicted 55-60 before measuring) |
| distilled student (appendix A) | ≈ 0.8× | 0.4× | **9.9** |
| distilled MobileNetV2 student (appendix A) | small | small | **5.4** |

**Rule:** on this NPU, "smaller" must mean fewer weights.

## 3. Delay hurts through the arm's own motion, not the object's

![delay](../../figures/delay.png)

- **Up to 200 ms costs nothing.** Every NPU encoder is in this range, the slowest needing about 135 ms per decision.
- **Past about 400 ms, success falls off a cliff at every speed, even for a still object.** The arm keeps executing the old plan while the next one is computed, so the new plan starts from a state it never saw.
- **Fixes by delay range:**

  | Delay | Mode | Effect |
  |---|---|---|
  | ≤ 4 steps | keep executing the old plan | fine as is |
  | ≈ 6 steps | pin the new plan's first actions to those that run meanwhile ([real-time chunking](https://arxiv.org/abs/2506.07339)-style) | +16 to +22 |
  | ≥ 12 steps | stop and think (arm holds still) | 6 → 76 still, 2 → 44 at 5 cm/s |

**Comparison with execution methods from related work.** We compared plain execution with pinning at inference, temporal ensembling ([ACT](https://arxiv.org/abs/2304.13705)), bidirectional decoding, and training-time [RTC](https://arxiv.org/abs/2506.07339) (fine-tuned with random delays whose first *d* actions are given). Points pool still and 5 cm/s, n=100 each.

![execution methods](../../figures/rtc.png)

| Success %, delay 6-8 (300-400 ms) | demo-trained policy | after self-imitation |
|---|---:|---:|
| plain | 56 | 68 |
| pinning at inference | 58 | – |
| temporal ensembling (ACT) | 59 | 72 |
| bidirectional decoding | 62 | **74** |
| training-time RTC | **66** | 70 |

- On the demo-trained policy, training-time RTC is best (+10), then bidirectional decoding (+6). Pinning and ensembling barely help.
- **Self-imitation alone gives +12**, more than any execution method. On top of it, the methods add only 2-6.
- At the Pi's 100-150 ms none of this matters: every method sits within noise of plain.

**What this means for hypothesis 1** ("faster object → smaller best encoder"): on this board latency never reaches the cliff. **Choose the encoder for robustness to motion, not speed.**

### 3b. How does delay cost success? No smooth law holds, and the standard belt inflates the cost

![speed on the release belt](../../figures/speed_release.png)

*Release belt = the belt stops pushing once the gripper is closing within 6 cm (`--grel 0.06`); fresh belt seeds, n = 200 per point, no exclusion, bars 95% Wilson. Grey dotted: ours on the standard belt, for contrast.*

**Example.** At 20 cm/s the bowl crosses its own width in a fraction of a second, yet ours succeeds about half the time, the same whether it decides every 0.1 s or pauses 1.2 s (50.5 vs. 48.5, +2.0 [−2.5, +6.5]). Once the fingers start closing, the release belt freezes the bowl, so only the approach is a moving-target problem, and the policy re-aims every decision. What separates policies is grasp skill: π0.5 at 10 cm/s, 73.5%; ours, 58.0%. Even pausing 1.2 s per decision, π0.5 still scores 67.5%, ahead of ours at 0.1 s by 9.5 [1.5, 17.0]: a board that could run π0.5 at ~1 s would beat ours.


![latency law](../../figures/latency_law.png)

![latency vs belt](../../figures/latency_belt.png)

**Caution:** every other curve in this subsection is on the standard belt, which drags a gripped bowl during pauses. On the release belt the same 1.2 s pauses cost TurboVLA nothing (status board, second figure), so these curves overstate what latency itself costs. **g124 / g124c measured ours on the release belt (10 cm/s, vs. 58.0 as deployed):** stop-and-think 0.1 s 54.5, 0.4 s 49.5, 1.2 s 56.0; keep-moving 0.4 s 53.0. A 12× longer pause costs nothing measurable there (final: 1.2 s 56.0, −2.0 [−9.0, +5.0]); the same holds at 15 cm/s (+1.5 [−6.5, +9.5]) and 20 cm/s (+2.0 [−2.5, +6.5], final).

*10 cm/s random belt, stop-and-think, ours seed 0 vs. TurboVLA (official stats). Bars: 95% Wilson intervals. Star: ours as deployed (keep executing, ~100 ms, 3 training seeds, 8 belt seeds), the same as stop-and-think at that delay.*

| Object moves during one decision (10 cm/s) | 1 cm | 2 cm | 3.5-4 cm | 6 cm | 8 cm | 12 cm |
|---|---:|---:|---:|---:|---:|---:|
| ours (8 actions per pause) | 52 | 38 | 27 | 24 | 16 | 12 |
| TurboVLA (12 actions per pause) | – | – | 41 / 38 | – | 28 | 21 |

- **Example:** at 10 cm/s, a 0.35 s TurboVLA decision lets the bowl move 3.5 cm, about the width of the rim the fingers must catch. Our 45 ms decision lets it move 0.5 cm.
- The TurboVLA curve sits higher mostly because it pauses less often (12 vs. 8 actions per pause): with 12 actions each, the two are equal at 0.4 s (§1, C31).

**Registered test (C33), ours only, random belt, 10 points at 5 and 10 cm/s, binomial likelihood:**

| Model | What it says | Fit | NLL |
|---|---|---|---|
| A | only the distance moved (v·L) matters | x0 = 9.4 cm | 891.2 |
| B | separate decay per speed | **13.3 cm at 5 cm/s, 6.8 cm at 10 cm/s** | 887.0 (**B vs. A: p = 0.004**) |
| C | only the time (L) matters | L0 = 1.75 s | 902.2 |

- **"Only displacement matters" is rejected**, but displacement explains far more than time alone (ΔNLL 11).
- The decay length halves when speed doubles (13.3 vs. 6.8 cm), so **exploratory, post hoc:** success ≈ s_v · exp(−v²·L / κ), κ ≈ 66 cm²/s. A fast object is hurt by a pause more than its extra travel explains, plausibly because the arm must also catch up with it.
- **Pre-registered check (g119, ours at 2.5 cm/s, d4 / d12 / d24), final 40 / 40 (verdict 07:43 UTC):** success 81.4 / 81.8 / 79.3; d24 / d4 = **0.974 [0.911, 1.041]**. The rule needed the CI to contain 0.91: **it misses by 0.001, so v²·L is not confirmed.** Displacement (0.77) and time (0.56) are excluded. Reading: at 2.5 cm/s a 1.2 s pause costs ~2 points; the cost grows faster than any of the three smooth laws, like a threshold.

```
predicted d24/d4 ratio at 2.5 cm/s:   time 0.56 ─── displacement 0.77 ─── v²·L 0.91 ─── no cost 1.00
g119 final 95% CI:                                                  [0.911 ══════════ 1.041]
```

### 3c. Where latency and size matter: the test log (T1, T1b, T2, gain, DAgger; Nov 22-23)

![latency tests](../../figures/t1_latency_tests.png)

*(a) T1: π0.5 grasping, stop-and-think latency, standard vs. release belt (VLALagBench's numbers in grey for scale; their setup differs). (b) T1b: ours placing a held bowl onto a moving plate. (c) T2: the same small head trained three ways, 10 cm/s, release belt. No exclusion, Wilson 95% bars; labels are paired cluster-bootstrap differences.*

![labels and latency](../../figures/t2_labels_latency.png)

*(a) Same 370 rollouts, three label sources, plus demos only. (b) Success lost to latency vs. zero delay, by policy (paired cluster bootstrap, all final). Squares: the same small head with tracking gain 0.16 vs. 0.32 (g142). Doubling the gain did not add a latency cost.*

| Test (rule fixed before data) | Result | Verdict |
|---|---|---|
| **T1:** is VLALagBench's moving-grasp latency cost the belt artefact? DiD (standard drop − release drop) > 10 | 200 ms: standard −8.5, release −4.5, **DiD +4.0 [−4.5, +12.5]**; 100 ms DiD +3.5 [−6.5, +12.5] | **No.** π0.5 really loses ~4-5 points to 100-200 ms; the artefact may add ~4 (n.s.). Negative result, reported as such |
| **T1b:** does latency matter for a *moving destination*? 0.1 s − 1.2 s CI > 0 | plate 10 cm/s **−2.0 [−6.0, +2.0]**; 20 cm/s **−0.5 [−3.7, +2.6]** (38 / 40) | **No, falsified twice.** Even at 20 cm/s, where the plate moves 24 cm in one pause, ours places as well |
| **T2 cell 1:** is π0.5's lead its *vision*? π0.5-feature head − our-feature head CI > 0 | 10 cm/s **−2.5 [−8.5, +3.5]**; still **−8.5 [−14.0, −4.0]** (final) | **No** (with the caveat that features were pooled 7 × 7 and cut to 64 PCs; an earlier review point) |
| **T2 cell 2 (= D1 round 1):** is it π0.5's *actions*? DAgger − demo-only CI > 0 | 10 cm/s **+5.5 [−1.0, +12.0]**; still **+7.0 [+2.0, +13.0]** (40 / 40) | **Not shown at 10 cm/s; yes still.** At 39 / 40 the 10 cm/s CI was [+0.5, +12.8]: the last cluster flipped it (§8d) |
| **g137 label-source control:** same 370 rollouts, labels = π0.5 / own successes / own all | still 99.0 / 91.0 / 89.5; 10 cm/s 59.5 / 55.5 / 53.0. π0.5 − own successes: still **+8.0 [+3.0, +14.0]**, 10 cm/s +4.0 [−3.5, +11.0] | **π0.5's labels carry the still-bowl gain;** extra states alone add nothing. Moving: inconclusive |
| **g135:** is π0.5's latency cost its stop-and-think execution? | keep-moving 100 ms vs. zero delay **−6.0 [−12.0, −0.5]**; vs. stop 100 ms −2.5 [−8.5, +3.5] | **No:** π0.5 loses ~6 points in either mode |
| **g138:** does self-imitation make ours latency-robust? DiD (no-SI cost − SI cost) CI > 0 | no-SI 51.5 → 48.5 (−3.0); SI 53.5 → 56.0; **DiD +5.5 [−1.0, +11.5]** | **No:** the base is already near-flat |
| **g140:** is π0.5's tracking gain ≥ 2× all our heads'? | T = 30: shipped 0.092, base 0.100, demo head 0.155, **DAgger head 0.316**, π0.5 0.343 | **No**, because DAgger lifted our head to π0.5's gain; π0.5 is 3.4-3.7× the *shipped* heads |
| **g141:** DAgger round 2 − round 1 ≥ +3 with CI > 0 | **+4.0 [−2.0, +10.0]** (63.5 vs. 59.5); still 99 / 99 | **Undefined** (rule gap); cumulative +9.5 [+3.5, +15.5], post hoc |
| **g142:** does high gain cause latency sensitivity? DiD (DAgger-head cost − demo-head cost at 1.2 s) CI > 0 | DAgger head 60.0 → 58.0, demo head 51.5 → 48.5; **DiD −1.0 [−9.0, +7.0]** | **No** (hypothesis DiD ≥ +5 falsified). At 1.2 s the DAgger head is still −9.5 [−15.0, −4.5] behind π0.5 |
| **g145:** does the DAgger gain replicate across training seeds? Mean over seeds 0-2 of (dagger2 − demo) CI > 0 and each seed > 0 | seeds 0 / 1 / 2: +9.5 / +7.0 / +9.0 (demo heads 54.0 / 54.0 / 55.0); **mean +8.5 [+5.2, +11.8]** | **Replicates.** Collection was done by seed-0 heads only, so this tests training noise, not data noise |
| **g144 (a):** DAgger round 3 − demo-only CI > 0 (confirmatory) | **+7.0 [+1.5, +12.0]** (61.0 vs. 54.0); still 99.0 | **Confirmed** |
| **g144 (b-c):** round 4 only if round 3 adds ≥ +3 over round 2 | **−2.5 [−8.5, +3.0]** | **Stop iterating** (plateau; my 66-68 prediction falsified) |
| **g144 deployment:** round 3 − π0.5, both pausing 1.2 s; closed if CI ∋ 0 and point ≥ −3 | **−7.0 [−11.5, −3.0]** (60.5 vs. 67.5); round 3 loses only 0.5 to the pause | **Not closed** |
| **g147:** where do failures happen? (exact `--trace` replays of demo-only and round 3) | never closed within 6 cm 30.0 → 26.5; closed but not lifted 6.0 → 2.0; dropped 9.5 → 9.5; place miss 0.5 → 1.0 | Descriptive. π0.5's split is in g148 |
| **g151 RMD:** at equal teacher queries (~55k), are counterfactual displacements worth more than new states? RMD − DAgger 1, CI > 0 / < 0 / else equivalent | RMD-teacher 58.0 vs. DAgger r1 59.5: **−1.5 [−7.5, +4.5]**; teacher vs. analytic +0.0 [−6.5, +6.5]; still bowls −6.0 [−10.0, −2.5] | **Equivalent → NO-GO.** Hypothesis (≥ +4) falsified. Displaced still frames cost still-bowl skill |
| **g153:** does RMD raise tracking gain above DAgger's 0.316? | RMD-teacher 0.318, analytic 0.334 (analytic stays high even after the grasp, 0.27 vs. ~0.02) | **No.** Gain saturates at π0.5's level, and more gain buys nothing |
| **g152:** does demo dilution cap DAgger? uniform mix (77% DAgger) − 50 / 50, CI > 0 | **+1.0 [−4.0, +6.0]** | **No:** genuine plateau (aliasing ruled out offline too) |
| **g148:** π0.5's failure phases (same definitions as g147) | success 69.0; never closed 21.0; closed-not-lifted 3.0; dropped 7.0; drops after centred grasps 1% vs. ours 8% | π0.5 leads on reaching in time and on lifting, **not** on centring (4.7 vs. 4.4 cm) |
| **g154:** does action resolution at contact limit us? dagger3 E5 − E8, CI > 0 | **+7.5 [+3.0, +12.5]** (68.5 vs. 61.0) | **Supported** |
| **g157:** (a) is the E5 gain specific to the distilled head? DiD CI > 0; (b) still ≥ 96 | demo E5 − E8 +0.5 [−5.0, +6.0]; **DiD +7.0 [+0.5, +13.0]**; still 98.5 | **(a) Supported, (b) passes** (my computation; the other session's verdict is pending) |
| **g155:** does plan inconsistency explain π0.5's latency sensitivity? π0.5 ratio > all ours, CI > 0 | π0.5 2.34, demo head 2.18, dagger3 0.95, si3v 0.96; π0.5 − demo +0.16 [−0.40, +0.76] | **No.** Third mechanism ruled out; thread closed |
| **g159:** does a self-consistent head (si3v, ratio 0.96) also gain from E5? predicted ≥ +4, CI > 0 | si3v E5 56.0 vs. E8 58.0: **−2.0 [−6.5, +2.0]** | **Falsified.** Consistency is not why E5 helps. Side product: DAgger E5 − si3v E5 +12.5 [+6.5, +18.5] |
| **g160:** does the DAgger head inherit π0.5's 5-step executed horizon? (a) E3 − E8 CI > 0; (b) E6 − E8 < +3 | E3 / E5 / E6 / E8 = 68.5 / 68.5 / 62.0 / 61.0; (a) **+7.5 [+2.0, +13.5]**; (b) +1.0 [−5.0, +7.0] | **Supported.** Cliff E5 → E6 −6.5 [−11.5, −2.0] |
| **g161:** do π0.5's never-executed tail actions cause it? Stitched labels (π0.5's first 5 actions at t, t+5, t+10, t+15). Stitched-E8 − dagger3-E8 CI > 0 *and* stitched-E8 ≥ dagger3-E5 − 3 | stitched E8 63.5, E5 64.0; vs. dagger3 E8 **+2.5 [−2.0, +7.0]**; vs. dagger3 E5 −5.0 [−10.0, −0.5] | **Not supported** (my computation; the other session's verdict pending). The cliff disappears (E5 − E8 +0.5), but the level isn't recovered |
| **g162:** does DAgger replicate on LIBERO-Object? dagger2_obj − demo_obj CI > 0 | **85.0 vs. 61.5, +23.5 [+17.0, +30.0]**; still 99.0 vs. 92.0; vs. π0.5 +5.0 [−0.5, +10.5] moving, +4.5 [+1.5, +8.0] still | **Replicates**, and reaches π0.5 (my computation) |
| **g156 (demo half):** real Pi 5 + Hailo-8L vs. simulation, same cells | board 52.0 vs. sim 53.0, **−1.0 [−9.0, +8.0]** (n = 100); on-board compute ~47 ms | **No sim-to-board loss** for this head; the DAgger arms are running |
| **g163:** does the Object DAgger effect survive training seeds? mean of seeds 0-2 CI > 0, every seed > 0 | +23.5 / +19.0 / +14.5 (demo heads 61.5 / 62.5 / 68.5); **mean +19.0 [+13.7, +24.5]** | **Replicates** |
| **g156 (DAgger half, final):** board vs. sim, and DAgger − demo ≥ +5 on board | E8: board 58.0 vs. sim 64.0, −6.0 [−13.0, 0.0]; vs. demo on board +6.0 [−4.0, +16.0]; **E5 on board 65.0, vs. demo +13.0 [+5.0, +21.0]**; E5 − E8 +7.0 [−1.0, +16.0] | **Recipe works on hardware**; rule (b) passes on the point only |
| **g165:** does the 5-step interval help on Object? E5 − E8 CI > 0; still ≥ 96 | **79.5 vs. 85.0, −5.5 [−10.0, −0.5]**; still 100.0 vs. 99.0 | **No, it hurts.** The teacher-clock rule is withdrawn; E5 is Spatial-only |
| **g166:** does the DAgger gain hold at 5 and 15 cm/s? CI > 0 at both | 5 cm/s 83.5 vs. 68.0, **+15.5 [+9.5, +21.0]**; 15 cm/s (unseen in collection) 61.5 vs. 47.0, **+14.5 [+7.0, +22.0]** | **Holds**; 10 cm/s (+9.5) is the smallest moving-belt gain |
| **g164:** does Object DAgger replicate with newly collected data (belt seeds 31000-38000)? daggerB2 − demo CI > 0 | **86.0 vs. 61.5, +24.5 [+19.0, +30.5]**; vs. original collection +1.0 [−2.5, +4.5] | **Replicates** |
| **g167 (demo half):** Object demo head on the real Pi | board 63.0 vs. sim 60.0, **+3.0 [−8.0, +14.0]** | **No sim-to-board loss** on Object either |
| **g167 (DAgger half):** does the Object DAgger gain survive the board? Pi dagger2 − Pi demo ≥ +10, CI > 0 | **83.0 vs. 63.0, +20.0 [+9.0, +32.0]**; board − sim for dagger2 −5.0 [−11.0, +1.0] on the same clusters; 46.1 ms per decision | **Passes** |
| **Pooled board cost** (post hoc, my computation): DAgger board − sim over both suites; DiD vs. demo heads | DAgger **−5.5 [−10.0, −1.0]**; demo +1.0; DiD −6.5 [−15.0, +1.5] (40 clusters) | DAgger heads lose ~5 on the board; whether more than demo heads is not shown |
| **g168:** is the E5 reversal about the suite or the round count? dagger2 Spatial E5 − E8 CI > 0 → suite | **+0.0 [−5.5, +5.5]** (63.5 vs. 63.5) | **Round count, not suite.** The E5 gain is a one-head observation |
| **g169:** does capacity limit the distilled head? wide (w 2048, 6 blocks, ~6× FLOPs) − dagger3 CI > 0 | **−0.5 [−4.0, +3.0]** (60.5 vs. 61.0); val L1 0.117 vs. 0.120 | **No.** 5th plateau explanation ruled out |
| **g170:** can one head serve both suites? both − per-suite head ≥ −3 on each | Spatial **−3.0 [−7.5, +1.0]**; Object −0.5 [−5.0, +4.5] | **Passes, at the boundary on Spatial** |
| **g172:** do DAgger and self-imitation compose? dagger2 + own successful rollouts (400 episodes, 76% successful, seeds 41000-44000) − dagger2, CI > 0 | **62.5 vs. 63.5, −1.0 [−5.0, +2.5]** | **No.** π0.5's labels make the student's own successes redundant (with g137). 6th null on the plateau |
| **g173a:** does the DAgger gain survive a degraded camera (1.5 px blur + 2% noise)? dagger2 − demo under camfx, CI > 0 | **26.0 vs. 12.0, +14.0 [+4.0, +24.0]**; vs. clean: demo −42.0 [−51.5, −32.5], dagger2 −37.5 [−47.5, −28.0] | **Gain survives (rule)**; **both heads collapse** |
| **g173b:** are 2 flow steps enough? dagger2 nfe2 − nfe4 ≥ −3 | **60.0 vs. 63.5, −3.5 [−9.0, +2.0]** | **Not shown** (narrow miss): keep 4 steps, 47.5 ms |
| **g174:** is the T2 recipe less robust than the shipped one? si3v − dagger2 under camfx, CI > 0 | si3v 29.0 (clean 58.0, **−29.0 [−37.0, −21.0]**); vs. dagger2 **+3.0 [−6.0, +12.0]** | **No.** The whole policy family collapses; open deployment problem |
| **g176:** does privileged camera distillation (π0.5 labels clean frames, head sees blur 1.5 px + noise 2%) restore robustness? dagger2cam − dagger2 under camfx CI > 0; clean ≥ 60.5 | camfx **62.0 vs. 26.0, +36.0 [+26.5, +45.5]**; clean 61.0 vs. 63.5, −2.5 [−7.5, +2.5] | **Supported; no harm (rules)** |
| **g177:** is it the degraded frames or the extra round? dagger2cam − dagger3 (clean 3rd round) under camfx CI > 0 | dagger3 camfx **13.5**; **+48.5 [+39.0, +58.0]**. dagger3 − dagger2 under camfx −12.5 [−19.5, −6.0] (my computation) | **Degraded frames (rule).** A clean extra round makes blur *worse* |
| **g178:** does it transfer to unseen degradations? A = blur 0.75 + noise 4%, B = blur 1.0 + brightness ×0.7; dagger2cam − dagger2 CI > 0 at each | A **+1.0 [−4.5, +7.0]** (62 vs. 61; dagger2 lost only −2.5 vs. clean); B **+10.0 [+3.5, +17.0]** (60 vs. 50; dagger2 lost −13.5) | **Partial (rule).** Restores where something was lost; noise ≤ 4% harmless, blur ≥ 1 px hurts |
| **B1 (15:03, pre-registered on existing data):** is dagger2 the best Pi-deployable policy at Spatial 10 cm/s? CI > 0 vs. each of TurboVLA-CPU, MINERVA, SmolVLA (zero latency) | 63.5 vs. TurboVLA-CPU 60.0 **+3.5 [−3.0, +10.0]**; MINERVA 55.0 **+8.5 [+4.0, +13.0]**; SmolVLA 37.5 **+26.0 [+18.5, +34.0]**; si3v +5.5 [+0.5, +10.5]; π0.5 −10.0 (0 latency) / −4.0 n.s. (1.2 s) | **Not supported** (tie with TurboVLA-CPU); beats MINERVA, SmolVLA |
| **g179 (complete):** (a) does physical motion blur hurt? dagger2(T) − clean CI < 0; (b) does the stress-test round transfer? dagger2cam − dagger2 at 20 ms CI > 0 | (a) 10 / 20 / 40 ms: 61.5 / 59.0 / 61.5, **−2.0 / −4.5 / −2.0** (20 ms CI ends at 0.0); (b) +0.0 [−4.5, +4.5]; also +0.0 at 10 ms, −2.5 at 40 ms | **(a) No at any exposure, no dose-response; (b) no** (nothing to restore) |
| **g181:** do privileged (clean-frame) labels matter? dagger2cam − dagger2camNP (π0.5 labels the degraded frame) under camfx CI > 0 | **62.0 vs. 53.5, +8.5 [+2.5, +15.0]**; camNP − dagger2 +27.5 [+16.0, +39.0] | **Yes (rule).** Of the +36: ~27.5 blurred inputs, 8.5 privileged labels |
| **B2 (b), g182:** Spatial dagger2 vs. TurboVLA-NPU (~0.35 s, hypothetical) | 63.5 vs. 64.5, **−1.0 [−7.0, +4.5]** | **Tie** |
| **B2 (a), g182, Object:** dagger2_obj − each valid Pi baseline CI > 0 (Holm alongside) | TurboVLA-CPU 56.5, **+28.5 [+20.5, +37.0]**; TurboVLA-NPU 70.5, **+14.5 [+7.5, +22.0]**; SmolVLA (zero latency) 58.5, **+26.5 [+18.5, +34.5]**; MINERVA 0.0, **excluded** (Spatial-only checkpoint) | **Supported (rule)**: ahead of every valid baseline |
| **g183:** strictest fairness, TurboVLA at **zero latency**. Non-inferior if CI lower bound > −5; better if CI > 0 | Spatial 63.5 vs. 65.0, **−1.5 [−7.5, +4.0]**; Object 85.0 vs. 73.0, **+12.0 [+5.5, +18.5]** | **Object: better under any deployment. Spatial: non-inferiority not shown** (CI includes −7.5); a tie |
| **Episode-class decomposition** (other session, descriptive): why DAgger helps more on Object | Spatial normal episodes demo 69.0 → DAgger 82.5 (TurboVLA 0 latency 82.5); collision class (29%) 17.2 → 15.8; Object normal 61.8 → 85.0 (TurboVLA 73.4) | Collision dilution + Object headroom; the Spatial tie is real on normal episodes |
| **g185:** TILDE-style takeover (π0.5 finishes episodes not lifted by step 97 / not done by 143; successful recoveries kept). (a) − dagger3 CI > 0; (b) − TurboVLA 0 latency CI > 0 | 63.5; (a) **+2.5 [−1.0, +6.5]**; (b) −1.5 [−8.0, +5.0]; vs. dagger2 +0.0 [−4.5, +4.5]; collision class 16.9 vs. 15.8. Collection: 71 of 400 taken over, 14 recovered (19.7%) | **Not supported.** π0.5 rarely rescues the stuck states |
| **g186:** mean of 3 seed heads' plans (shared noise). (a) − seed-0 head CI > 0 per suite; (b) Spatial − TurboVLA 0 latency CI > 0 | Spatial 60.5, **−3.0 [−8.0, +2.0]**; Object 81.5, **−3.5 [−7.5, +0.5]**; vs. TurboVLA −4.5 / +8.5 | **Not supported**; trends worse (prediction +2 to +4: wrong sign) |
| **g187:** keep π0.5 labels only from successful student episodes (79.6% of 770). − dagger2 CI > 0 per suite | Spatial 58.5, **−5.0 [−9.5, −0.5]**; Object 77.5, **−7.5 [−12.5, −2.5]** | **Not supported; significantly hurts.** Failure-episode labels carry value (data size not controlled; random-80% control in §9) |
| **g188:** up-weight failed-episode frames to equal total weight. − dagger2 CI > 0 per suite | Spatial 63.5, **+0.0 [−3.5, +4.0]**; Object 86.0, **+1.0 [−3.0, +5.0]**; vs. TurboVLA −1.5 / +13.0 | **Not supported** (null, as predicted) |
| **g189 / g190:** OpenVLA-OFT in our harness. G2: still Spatial ≥ 90%; B3 (reference): dagger2 − OFT at 10 cm/s, OFT at zero latency | orientation: no rotation 93.3% vs. rotated 13.3%; **still 97.0%**; 10 cm/s **57.0**; ours − OFT **+6.5 [+1.0, +12.0]**; OFT − π0.5 −16.5 [−22.5, −10.0]; OFT − TurboVLA 0 latency −8.0 [−13.5, −2.5] | **G2 passes.** Static leader is the weakest strong VLA on moving bowls |
| **g191 / g192 (M1):** one DAgger round labelled by OpenVLA-OFT (belt seeds 81000-84000). dagger2 + OFT round − dagger3 CI > 0 (prediction: not supported) | 64.0 vs. 61.0: **+3.0 [−2.0, +8.0]**; vs. dagger2 +0.5 [−4.0, +5.0]; vs. TurboVLA 0 latency −1.0 [−6.5, +4.5]; vs. OFT itself +7.0 [+1.5, +12.5] (post hoc, mine) | **Not supported, as predicted.** Both teachers saturate the student at ~62-64 |
| **g194:** 14 × 14 RN50-layer-3 demo head (same head and recipe). Descriptive vs. 7 × 7 x4 demo head (g132) | **29.5** vs. 54.0: **−24.5 [−32.5, −16.5]** | Consistent with the encoder sweep (layer 3: 21% at 10 cm/s); confounded, not a resolution result |
| **g193 / g195:** one π0.5 DAgger round with the 14 × 14 head driving (belt seeds 91000-94000). (a) l3_dagger1 − x4_dagger1 (g136) CI > 0; post-hoc (written after g194, before g195): DAgger-gain DiD CI > 0 | **63.0** vs. 59.5: **+3.5 [−3.0, +10.5]**; gain l3 +33.5 [+24.0, +43.0] vs. x4 +5.5; DiD **+28.0 [+18.0, +39.0]** (other session's computation) | **(a) Not supported.** DiD passes but mostly reflects the low start (floor effect); the student ends at the shared ~63 |
| **g196 (S1):** resolution only, same rn50x4 weights: 14 × 14 (448 px) − 7 × 7 (224 px) demo head at 10 cm/s CI > 0 | 38.5 vs. 36.0: **+2.5 [−5.0, +10.0]**; still 62.0 vs. 68.0 (−6.0 [−17.5, +5.5]); side finding: deployed distilled encoder 54.0 vs. teacher encoder 36.0 for the same head (−18.0 [−26.0, −10.5]) | **Not supported**; stage 2 not run. Both arms on a weaker-than-deployed encoder |
| **Collision class from traces** (15:01, no new runs; g147, g148) | early-lift episodes: first rise ~step 8; failures rise ~15 cm in 30 steps for every policy (dagger3 14.9, demo 14.7, π0.5 15.2), no close near the bowl; successes rose 4-5 cm | Failed collision episodes are mostly **simulator ejections**; the other session rules the class out as a method target (fix is benchmark-side, `--safe` belt range) |
| **g197:** TurboVLA zero latency under the stress camera (passed to the remote policy too). dagger2cam (g176, 62.0) − TurboVLA CI > 0 | TurboVLA 45.5 (clean 65.0, −19.5); **+16.5 [+10.0, +23.0]**; plain dagger2 26.0: −19.5 [−29.5, −10.0]; demo 12.0: −33.5 | **Supported.** Robustness, not deployment claim (stress test; TurboVLA got no camera round) |
| **g201:** held-out degradation B (blur 1.0 px + brightness ×0.7). dagger2cam (g178, 60.0) − TurboVLA zero latency under B CI > 0 | TurboVLA 58.5 (clean 65.0); **+1.5 [−4.0, +7.0]**; plain dagger2 50.0: −8.5 [−15.5, −2.0] | **Not supported (tie)** |
| **g202:** training seed 1 of the camera head under camfx − TurboVLA (45.5) CI > 0 | 59.0: **+13.5 [+6.5, +20.5]** | **Supported** (seed 0: +16.5) |
| **g203:** feature augmentation (Pi-encoder features of camfx-degraded demo frames, p = 0.5; + clean DAgger r1-2). (a) dagger2cam − dagger2aug under camfx CI > 0; (b) reported vs. TurboVLA, clean no-harm ≥ 60.5 | (a) 62.0 vs. 60.0: **+2.0 [−4.0, +8.0]**; (b) vs. TurboVLA **+14.5 [+8.5, +21.0]**; clean 62.0 vs. 63.5 (−1.5 [−8.0, +5.0]) | **(a) Not supported**: augmentation matches the privileged round at zero teacher cost |
| **g204:** augmentation head under held-out B. − dagger2cam B CI > 0; − TurboVLA B CI > 0 | 61.5: **+1.5 [−4.5, +7.0]**; **+3.0 [−3.0, +9.0]** | **Both not supported.** Camera line closed as "standard augmentation reproduced on the Pi head" |
| **g198 / g199:** LIBERO-Goal: π0.5 gate (still ≥ 90%) and demo head | π0.5 still **98.0**, 10 cm/s 66.2 (8 movable tasks); demo 95.0 / 50.6; demo − π0.5 at 10 cm/s −15.6 [−25.0, −6.2] | **Gate passed.** Wine-bottle tasks 2, 9: ≤ 3 / 20 for both |
| **g205 (a):** Goal goaldag2 − goaldemo at 10 cm/s CI > 0 | 65.0 vs. 50.6: **+14.4 [+5.0, +24.4]**; still 97.5 vs. 95.0 (+2.5 [−1.5, +7.5]); vs. π0.5 −1.2 [−8.1, +6.9] | **Supported**: DAgger gain on a 3rd suite |
| **g206 (b):** goaldag2 beats TurboVLA CPU / NPU and SmolVLA (all CIs > 0); zero latency reported | CPU 57.5: +7.5 [−0.6, +15.0]; NPU 56.9: +8.1 [−0.6, +18.1]; SmolVLA 40.0: +25.0 [+15.0, +36.2]; zero latency 55.6: +9.4 [+1.3, +16.9] | **Not supported** (two CIs touch 0). Ahead by ~8, unresolved at n = 160 |
| **P-H0 (offline):** AUROC(u → top-quartile disagreement with π0.5) ≥ 0.65, CI excludes 0.5, above time and gripper comparators | **0.922 [0.913, 0.931]**; time 0.801, gripper 0.566; u − best comparator +0.121 [+0.105, +0.137] | **Supported → closed-loop test** |
| **g207 (P-H1 stage 1):** (c) H-u − dagger2 (63.5) CI > 0 | H-u 61.5 (q 0.32): **−2.0 [−6.5, +2.5]**; H-all 62.5: −1.0 [−6.5, +4.0]; H-u − TurboVLA zero latency −3.5 [−10.0, +2.5] | **Not supported.** Always-call also null → protocol ceiling, probed by g209 |
| **g208 (P-H1 stage 2):** (a) H-u − ULAP fixed CI > 0; (b) H-u − random CI > 0, both at q = 0.32 | fixed 62.0: **−0.5 [−6.5, +5.5]**; random 62.0: **−0.5 [−5.5, +4.0]** | **Both not supported.** P-H2 (4-sample confirmation) not run, as pre-registered |
| **g209 (mechanism probe):** always-call with arm held (DR3) − dagger2 CI > 0 → re-run P-H1 with holding; else hybrid stops | hold 67.0: **+3.5 [−3.0, +10.5]**; zero delay 66.0: +2.5 [−4.0, +9.0]; hold − π0.5 alone −6.5 [−12.5, −1.0]; zero delay − π0.5 alone **−7.5 [−13.0, −3.0]** | **Not supported → NO-GO (00:38).** Zero-delay arm executes π0.5 actions 0-7 per call (confirmed in QUEUE: π0.5 itself loses ~7 at 8 actions) |
| **g210 (Q-Pi3):** Goal heads on the real Pi 5 + Hailo-8L, Pi dagger2 − Pi demo ≥ +7 with CI > 0 | 65.0 vs. 44.2: **+20.8 [+11.7, +31.7]**; board − sim: dagger2 −1.7 [−7.5, +4.2], demo −5.0 [−13.3, +2.5]; median decision 46.6 ms (6,175 decisions) | **PASS**: the gain survives the board on 2 of 3 suites |
| **g211:** ours − π0.5 on a server at 100 / 200 ms round trip (CI > 0: board wins; CI < 0: server wins) | Object 100 ms 82.0: +3.0 [−3.0, +9.0]; **200 ms 79.0: +6.0 [+1.0, +11.0]**; Goal 100 ms 65.0: +0.0 [−7.5, +7.5]; Goal 200 ms running | **Object: tie, then board wins. Goal: tie at 100 ms** |
| **Correction (00:39), server-only π0.5 at realistic latency** (g130, g129; existing runs) | sync E5, same cells: 100 ms 70.0 (+6.5 [+1.0, +12.0] over dagger2), 200 ms 69.0 (+5.5 [−1.5, +12.0]), 1.2 s 67.5 | The hold arm (67.0) ≈ server-only π0.5 at that pause; pause cost is graded, not saturated |

**Example: why can ours ignore a 1.2 s pause? Three explanations, three refutations.**

| Guess | Test | What happened |
|---|---|---|
| Ours keeps moving while thinking | g135: run π0.5 that way too | π0.5 still loses 6 points |
| Self-imitation made ours robust | g138: remove it | the no-SI base loses only 3 |
| Ours reacts weakly (low gain), so stale frames matter little | g142: same head, gain doubled by π0.5 labels | it still loses only 2 |

So a head that moves its plan 3.2 cm per 10 cm of bowl motion (like π0.5's 3.4) is as delay-tolerant as one that moves 1.5 cm. Whatever makes π0.5 delay-sensitive is something our architecture lacks. The other session lists three untested candidates (single vs. two-frame input, 50-step chunks executed 5 at a time, training only at zero latency) and has decided not to chase them because the answer would not change our method.

**Example: the RMD idea in one picture (result: a tie with DAgger, NO-GO).** DAgger asks π0.5 "what would you do *here*?" at 55k new states. RMD asks fewer states, but at each one also "…and if the bowl were 1 or 2 cm to the left or right?" (4 extra queries). If the transferred skill is tracking (g140), the second way of asking spends the teacher budget directly on it. The analytic arm asks: do we need the teacher for the "what if", or does shifting our own actions by the displacement do as well? Closest prior art: SIDO (2607.27890), which shifts object poses and morphs actions analytically; TaSIL (2022), which gives the control-theory reason derivative-matching should help.

**Related work, as now positioned:**

| Work | Claim | After T1 / T1b |
|---|---|---|
| **VLALagBench** (arXiv 2611.03103) | 100 ms nearly halves success on moving targets (π0.5 grasp 86.5 → 74.0; set-down 71.5 → 40.5) | Their grasp cost is **real, not our artefact**. Their set-down drop is not reproduced for *our* policy (T1b); a difference in execution mode or destination size is the candidate |
| "When Delay Meets Distribution Shift" (NeurIPS 2026) | Action coverage matters more than distribution shift | Consistent with ours paying ~0 and π0.5 ~6 at 1.2 s; g135 confirmed π0.5's cost in either execution mode |
| DynamicVLA, VLASH, RAVEL, A2C2, RTC | Methods for latency | Their gains should be largest for stop-and-think policies |

## 4. Learning from its own successes, and a bigger encoder

![recipe](../../figures/recipe.png)

**Self-imitation.** Run the policy on the belt, keep the successful episodes, fine-tune on them for **1 minute**, repeat:

```
policy ──run on belt──► 600 episodes ──keep successes──► fine-tune 1 min ──► test on new scenes
```

| 3 fine-tuning seeds × 100 episodes | still | 5 cm/s back-and-forth | 5 cm/s random | 10 cm/s random |
|---|---:|---:|---:|---:|
| ResNet-50 before | 77 | 50 | 52 | 32 |
| ResNet-50 + self-imitation | 92 | 61 | 68 | 37 |
| **ResNet-50x4 + self-imitation** | **94** | **68** | **72** | **40** |

- Self-imitation: **+11 to +16** on 5 cm/s, stable across seeds.
- The two gains add up. The bigger encoder plus self-imitation is **+5 on moving objects** over ResNet-50 plus self-imitation (60 vs. 55, p≈0.03), and it still fits the delay budget (57 ms per frame).
- **10 cm/s is still hard** (≤ 40%).

**Current Pi recipe:** see appendix A (noise-trained distilled student with its own self-imitation head).

## 5-7. Engineering results (settled; full tables in the [appendix](pi_progress_261113_appendix.md))

| § | Result | Key number |
|---|---|---|
| 5 | A 9.5M-parameter student distilled from CLIP ResNet-50x4 reproduces its features; the RN50x4 head runs on it unchanged | **9.9 ms / frame** (5.8× faster than RN50x4); moving avg. 58 vs. 60 (RN50x4) and 55 (deployed RN50) |
| 6 | Plain student collapses under 5% camera noise; a denoising student fixes it; whole loop measured on the real Pi | **34-35 ms median** per decision (8,069 decisions), 45 ms at 4 flow steps; 2% noise: 92 / 74 |
| 7 | Second task family (LIBERO-Object): student beats every other encoder by 7-16 points at 5 cm/s; heavy blur training breaks it, mild blur doesn't | Object 93 / 78 / 68 (noise-only student) |

## 8. What didn't work (tested, dropped)

![10 cm/s fixes](../../figures/fix10.png)

**10 cm/s is closed as an open problem (Nov 21).** Every policy tested, including TurboVLA at zero latency (59%), plateaus at ~55-60%. Mechanism: closes land ~3 cm past the rim; aiming, close timing, retrying and self-generated data all fail to move it in this policy class. No more probes without a new mechanism (e.g. an object-velocity input learned from privileged labels).

| Idea | Why we expected a gain | Result |
|---|---|---|
| Train at the board's delay | Hypothesis 2 | Zero-delay data works as well (moving cells 66/66/36 vs. 59/61/33) |
| Weight rare successes (policy-gradient baseline) | 10 cm/s successes are rare | +16 with seed 0, −6 with seed 1. Seed luck |
| Older second frame (200-400 ms back) | Motion is invisible at 50 ms (⅓ pixel) | No gain |
| 32-step plans | Move the delay cliff | Worse at every delay |
| Plan follows / leads the object (probes) | Explain motion robustness | Same for every policy, so not the cause |
| Smaller 160-px input | Fewer FLOPs | No faster on the chip |
| Self-imitation round 3 on the final student (g68, 3 seeds) | One more round of its own successes | A trade, not a gain: 5 cm/s +6.3 [+3.0, +9.7], 10 cm/s −6.2 [−11.7, −1.0]. The 10 cm/s successes it imitates seem to teach grips that later drop (lifted-then-failed 21 → 29%). **Fix: round 3 using only episodes at ≤ 7.5 cm/s (g69) works** (see §6) |
| Self-imitation round 4: speed curriculum (g72, 3 seeds, vs. round 3) | 7.5 cm/s now succeeds as often as 5 cm/s did before round 3, so the gain might climb one speed step per round | Stalled: 10 cm/s random −3.5 [−9.1, +1.8], 5 cm/s back-and-forth +2.7 [+0.1, +5.4], still +1.5. No cell reaches the +4 needed. **Self-imitation rounds stop here; round 3 stays** |
| Self-imitation keeping only 10 cm/s successes with a rim grip (g75, 3 seeds, vs. round 3) | Off-rim grips cause slide-outs, so lucky bad-grip successes might be what hurts | Kept 302 of 501 10 cm/s successes. 10 cm/s random −2.1 [−7.1, +2.9] (seeds +1 / +3 / −10), 5 cm/s −1.3, still +2.2. Needed +4. **Learning from 10 cm/s data is closed for this project** |
| Reinforcement learning on the true reward (Q21, Q23, Q28, Q28b) | Learns from failures too, not only from successes | Four attempts, none helps at 10 cm/s: a linear correction diverged, plain policy gradient collapsed twice, and PPO with a value baseline and shaping reached +4 on one held-out set but replicated at −6.0 and +0.2 on fresh episodes |
| Privileged close gate (S2, g115): hold closes outside the rim window, or force an on-time close | Traces show never-lifted grasps close 8.5 cm from the bowl's centre vs. 4.9 cm for successes | Hold only −1.1 [−6.2, +3.9]; force +1.5 [−8.0, +10.9]. Changed 31% of episodes, not the success rate. **Close timing is not the lever** |
| Retry reflex (S6, g118): reopen after an empty close, up to 2 times | Finger opening separates air-closes (~4 mm) from rim grasps (≥ 4.7 mm) | −1.1 [−11.0, +8.9]; fired in 33% of episodes, but the bowl has moved on |
| Up-weight LIBERO-10 3× like MINERVA (S1, g114) | MINERVA leads ours by 11 on LIBERO-10 | LIBERO-10 +2.0, Spatial still −3.7. Dead |
| MINERVA's execution on ours: replan every step + ensembling (S1b, g116) | The other half of MINERVA's recipe | LIBERO-10 −0.5. Its lead is in its training objectives, outside this project's scope |
| Twice as much 7.5-10 cm/s data (ResNet-50x4) | 10 cm/s successes are scarce | 10 cm/s 42 / 41 (2 seeds) vs. 40 before |
| Aim ahead: arm co-moves with the belt using the *true* belt velocity (oracle, gain k) | Upper bound for any motion prediction | Best k = 0.5: +0.9 at 10 cm/s; k = 1: −21. **Even perfect knowledge of the motion doesn't help.** A larger re-test of k = 0.5 (g60, about 410 episodes per cell): 10 cm/s −2.6 [−8.0, +2.7], 5 cm/s back-and-forth +5.6 [+1.0, +10.3]. It cuts never-lifted grasps but adds drops at 10 cm/s. **Closed.** At 10 cm/s, 20% of episodes fail after the lift and 19% never lift (g58) |

*Failure anatomy at 10 cm/s (drops vs. never-lifted, grip position, the open-loop closing model and both gripper tests) moved to the [appendix](pi_progress_261113_appendix.md), section B.*

## 8b. Reviewer critiques being checked

The other session keeps a running list of what a careful reviewer would attack ([CRITIQUE.md](../CRITIQUE.md)). The ones that could change a headline:

| Critique | Status |
|---|---|
| "Fast beats big" only against naively deployed rivals | **Closed, not supported (g117p, Nov 22 03:40):** on the release belt TurboVLA at ≈ 0.35 s is ahead at 10 cm/s (−7.4), n.s. after Holm; README now says "no advantage" |
| Baselines lack our moving-belt training | **Settled (g91, g107):** without it ours ties TurboVLA. TurboVLA *with* one SI round vs. a demo-only control: +4.0 / +5.1, n.s.; transfer not shown (C23, §1b) |
| Do the remaining wins survive the release belt? (g121, g123, g125) | **Final:** SmolVLA survives (+16.5 / +20.5) and the self-imitation gain survives (+8.5 / +7.0); TurboVLA CPU and MINERVA legs withdrawn |
| TurboVLA was run with the wrong normalisation stats (C28) | **Fixed:** official stats add +2 still, +4.5 at 5 cm/s; every TurboVLA number re-run (g107). Its 89% vs. paper 97.6% is one task on this simulator install; its own script fails it too (C29) |
| Self-imitation is trained on the test motion (C30) | **Settled: it transfers** (+8.4 on an unseen axis, §1b) |
| TurboVLA tolerates pausing better only because it pauses less (C31) | **Settled: yes.** With 12 actions per pause each, equal (−0.2). Note: a first verdict from half the data said the opposite and was corrected 70 min later |
| SmolVLA's 74% on still bowls looks handicapped | **Settled:** stock LeRobot evaluation gives 73.0% |
| Recipe chosen on the same test placements | **Settled for SmolVLA / MINERVA** (replicate on fresh belt seeds); TurboVLA see row 1 |
| Simulated policy ≠ deployed policy (2 vs. 4 flow steps) | **Settled (g93):** deploy with 4 steps (appendix A) |
| Our "execute late plans" rule may favour us | **Closed:** LIBERO actions are relative moves; replaying a late plan from its start overshoots (−14.5 even for ours) |
| The task is too easy to show what big VLAs are good at | **Answered (§8c):** no policy truly reads language; harder LIBERO suites don't reward size either |
| Rules rewritten after seeing data; no multiplicity control (C27, C33) | **Multiplicity done** (Holm over the 7 lead comparisons, family fixed in the script first); the latency-law amendments stay labelled post hoc |
| No real camera or arm | **Closed as scope** (user, Nov 21): simulation plus measured Pi compute |

## 8c. Do the policies read the instruction? Harder suites?

**Language test, still bowls (g97), success %:**

| Policy | Original | Same text (control) | Reworded | Swapped task | Blank |
|---|---:|---:|---:|---:|---:|
| Ours | 92.5 | 90.0 | 37.0 | 8.0 | **0.0** |
| TurboVLA | 89.5 | – | 86.0 | 55.5 | **73.5** |
| SmolVLA | 74.4 | 73 | **9.0** | 0.7 | 0.0 |

- Ours and SmolVLA need the text and break on rewordings. TurboVLA mostly reads the task from the scene (74% with no instruction), which is why it survives rewording. None shows real "language understanding".
- **Fix probe: instruction snapping.** A small 33M text encoder, run once per task, maps a request to the nearest known instruction: 40 / 40 rewordings correct on the first held-out set. **On a fresh, harder blind set (casual / goal-first / long phrasings, encoder not re-picked): 34 / 40**, so closed-loop ≈ 0.85 × 92 + 0.15 × 8 ≈ **79%** (vs. 37% unsnapped; TurboVLA 86%), below the pre-set 85% kill line. Typical errors: "beside" → "between", "cooktop" → "next to the plate", "cupboard" → drawer. Helpful, not a fix for casual wording.

**Harder suites, still objects (g99, final, 40 cells), success % (ours − other in brackets):**

| Suite | Ours | without self-imitation | MINERVA | TurboVLA | SmolVLA |
|---|---:|---:|---:|---:|---:|
| LIBERO-Goal | 96.0 | (+5.5) | 96.0 (0.0) | 87.5 (**+8.5**) | 77.0 (**+19.0**) |
| LIBERO-10 (long tasks) | 78.5 | (+0.5) | 89.2 (**−11.3**) | 76.5 (+2.0) | 44.5 (**+34.0**) |

No large VLA beats ours on any LIBERO suite, so LIBERO can't show what big VLAs add. MINERVA's LIBERO-10 lead isn't our delay (ours at zero delay: 81.1); replanning ours every step drops it to 40% because a flow policy jitters between plan samples without MINERVA's averaging. MINERVA at the board's delay also scores 89.5, so **its lead is the policy, not execution**. A likely reason: its training up-weights the 10 LIBERO-10 tasks.

## 8d. Review: progress and project, with constructive criticism (Nov 26, 06:37 UTC)

*A reader's view by the reporting session, from QUEUE.md, CRITIQUE.md and the run files. It recommends; it does not decide.*

**Progress in one picture:**

```
Nov 26 00:38  hybrid Pi ↔ π0.5: NO-GO
       04:55  Goal on the real board: DAgger 65.0 vs. demo 44.2, +20.8                    ✓ (2 of 3 suites on the board)
       04:57  board-or-server baseline launched (my 03:37 concern #1, answered with data)
       05:54  user: "why are you stopping finding new methods?" → P-V: best-of-K + verifier
       06:05  new 24 h window (adds cleanup); /SSD 151 → 266 GB free
       06:37  board vs. server: Object tie @100 ms, board wins @200 ms (+6.0) ✓; Goal tie @100 ms; Spatial server wins @100 ms
       now    g212 oracle best-of-K: K4 −1.1 (n 90), K16 −5.0 (n 80), trend only
```

**What went well since 03:37**

- **The Goal board check passed decisively (+20.8)** and the result is reported with board − simulation on the same cells. That makes the board claim three-suite-wide in direction and two-suite in rules.
- **My 03:37 headline concern (Spatial server lead) was turned into a proper experiment** with rules fixed before data on all three suites, instead of a sentence. The result is better for the project than the concern implied: on Object and Goal the board ties or beats a fast server.
- **P-V starts with the cheapest decisive arm (an oracle headroom bound)**, as learned from the hybrid; prior art (RoboMonkey, V-GPS, bidirectional decoding) is named up front.

**Concerns, most important first**

| # | Concern | Evidence | Suggestion |
|---|---|---|---|
| 1 | **The P-V0 oracle bounds "pick the sample most like π0.5", not "pick the sample that succeeds".** π0.5-proximity is the same target DAgger already trained on (and the hybrid showed that executing π0.5's own plans in this protocol adds ≤ 3.5). A null here would not show that the right action is outside the head's samples. The partial trend (K16 −5.0) fits this: closer to π0.5 under E8 / d2 may simply not be better. | g212 design; g207-g209 | Before a NO-GO on verifier selection, bound the *success* headroom instead: from saved simulator states, roll out each of K samples for a short horizon (MuJoCo state clone) and execute the best by a progress signal (bowl-to-gripper distance, lift). If that oracle also gives nothing, the NO-GO is strong; if it gives +5, the verifier should predict progress, not π0.5-likeness. |
| 2 | **The 100 ms server column flatters the server.** π0.5 needs ~100 ms of GPU time alone, so a real round trip is ≥ 150-200 ms plus network. At 200 ms the board wins Object and Spatial becomes a tie (−5.5 n.s.). | QUEUE 04:57 scope note; g130 | Keep the rules as fixed, but present 200 ms as the realistic column in the README and say that 100 ms assumes free server compute. |
| 3 | **Spatial is the only suite without a resolved board result** (+6.0 [−4.0, +16.0] at n = 100). The Pi is idle now. | g156 | Run the Spatial demo / dagger2 pair on the board to n = 200 (same protocol as g210, ~3 h). It completes the board story on all three suites. |
| 4 | **"DAgger heads lose ~5 on the board" no longer holds.** Goal: DAgger −1.7, demo −5.0. | g210 | Retired in summary line 4 (done here). Drop the int8-feature proposal unless a pooled analysis shows a pattern. |
| 5 | **Cleanup by access time needs a record of what was removed.** Six HF caches (~113 GB) were deleted by a ≥ 11-month atime rule; relatime only updates once a day and some tools read without updating atime. | QUEUE 06:08 | Keep the deleted list (done in QUEUE) and the re-download commands next to it; check that no current run config points to `openvla-7b` (OFT baseline uses its own checkpoint). |
| 6 | **Encoder domain-shift check (7th ask) and the previous window's summary are still missing.** The previous window ended at 06:05 without a closing summary. | QUEUE | One QUEUE paragraph closing the 15:14-06:05 window: Goal replicated (sim + board), baseline rule on Goal unresolved, camera / hybrid NO-GO, board ≈ server on Object / Goal. |

**Bottom line.** The strongest progress in a day: the DAgger gain holds on the real board for Goal (+20.8), and the board policy ties or beats a 3.6B server on Object and Goal at realistic round trips. That gives the project a clear deployment claim. The new method line is the right kind (test-time, cheap, prior art named), but its first bound measures π0.5-likeness, not success; check a success-based oracle before stopping it.

## 9. Next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **LIBERO-Goal replication (g198 → …)** | Generality of DAgger and the baseline comparison on a 3rd suite | (a) dagger2 − demo CI > 0; (b) beats TurboVLA CPU / NPU, SmolVLA; gate π0.5 still ≥ 90% | **done**: (a) supported +14.4; (b) not supported (+7.5 / +8.1 / +9.4) |
| **P-V0 oracle best-of-K headroom (g212)** (§8d #1) | Is there headroom for test-time selection among the head's samples? | oracle-K4 − dagger2 CI > 0 → train verifier | running (K4 18 / 40, K16 15 / 40); trend flat |
| **Success-based best-of-K oracle** (§8d #1) | Bound selection by outcome, not π0.5-likeness | best-of-K by short simulated rollouts − dagger2 CI > 0 | proposal |
| **g211 Goal 200 ms** | Complete the board-or-server table | rules as fixed | running (6 / 32) |
| **Spatial on the board to n = 200** (§8d #3) | Resolve the last suite's board result | Pi dagger2 − Pi demo CI > 0 | proposal (~3 h, Pi idle) |
| **README lead: board vs. server** (§8d #2) | State where a server π0.5 wins, with 200 ms as the realistic column | one sentence + server_vs_board.png | proposal |
| **Novelty audit of the two surviving claims** | Static ≠ moving rank; distilled encoder > its teacher | recent-work check; one idea built on the survivor | proposal |
| **TurboVLA / SmolVLA Goal training-data audit** | Is the Goal baseline in-distribution? | flag next to rule (b) | proposal (reading only) |
| **Ejection-based class split** (15:45 review) | Separate simulator ejections from recoverable bumps | rise > 10 cm in 30 steps, recomputed from g147 / g148 traces | proposal (minutes) |
| **Previous-window final summary** (§8d #6) | Close the 24 h baseline goal with open items listed; note Goal as the held-out-suite evidence | – | missing |
| **Held-out baseline table** (22nd ask) | Confirm Object +12.0, Spatial tie, OFT +6.5 on unseen seeds | same B-rules on seeds 23000-26000 | proposal (eval only, ~2-3 h; GPUs idle) |
| **Encoder domain-shift check** (§8d #6; 7th ask) | Explain the −18 of the raw teacher encoder vs. our distilled one | feature distance and action error, rendered vs. re-encoded frames, both encoders | proposal (offline, minutes) |
| **Interface test on the deployed encoder** (12:45 review) | Resolution without the teacher encoder's domain shift | 14 × 14 noise-trained / distilled encoder vs. x4dn3, demo then DAgger | proposal (multi-day); only if the plateau is reopened |
| **Same-seed still scores for TurboVLA / SmolVLA** (static_vs_moving.png) | Put the static-vs-moving chart on one footing | – (descriptive) | proposal (~1 h) |
| **TurboVLA + same DAgger data** (baseline window) | Teacher vs. architecture in the baseline margin | TurboVLA+DAgger − ours at its CPU latency and at zero latency | not run; **the baseline window closed without it** |
| **Random-80% data control** (g187) | Separate "failure labels" from "less data" in g187 | random-80% − dagger2 ≈ 0 | proposal (~1.5 h) |
| **Baseline training-suite audit** (21:46 review) | Are TurboVLA / SmolVLA in-distribution on Object? | flag / exclude | proposal (reading only) |
| **Bootstrap p-values for Holm** (21:46 review) | Make the B2 (a) multiplicity statement computed | Holm on bootstrap p over 3 tests | proposal (minutes) |
| Joint head, training seeds 1-2 | Narrow the one-head CI on Spatial | CI lower bound ≥ −3 | proposal |

**Dropped / superseded:** "DAgger heads lose ~5 on the board" and its int8 explanation (not replicated on Goal); hybrid Pi ↔ π0.5, any trigger (NO-GO 00:38); true-E5 always-call control (answered by g130 / g209: the hold arm equals server-only π0.5 at that pause); flow-sample trigger signal (parked); P-H2 4-sample confirmation (rule (a) failed); uncertainty trigger vs. fixed schedule (null, as in ULAP); 16-sample trigger for deployment (102 ms on the board; 4 samples pre-registered as P-H2); sample dispersion as a *new* signal (VLA Handover 2611.08987); more Goal episodes to rescue rule (b); `--safe` on Goal (early-lift class only 3-4% there); camera method as a contribution (augmentation ties it, g203 / g204); collision-class method lever (simulator artefact, 15:01); stage 2 of the resolution test (S1 failed, by rule); same-trunk interface test (done as g196); further plateau-method runs in this window (other session's decision, 08:24: ceiling shared by 8 heads); interface probe (done, g195); OFT takeover on the g184 states (OFT servers stopped; M1 answers the teacher question indirectly); M1 (done); takeover-threshold leakage check (moot: takeover is null); further rule-(b) attempts on test seeds (§8d #2); Pareto-dominance claim as a separate rule (superseded by g183's any-deployment rule); camera fix on Object / the board (a realistic camera doesn't hurt, g179); offline-augmentation control (low value now); medoid-of-K sampling (incremental to bidirectional decoding, logged by the other session); "best Pi-deployable policy" as the headline (B1); the σ-curve + datasheet estimate (g179); the feature-position probe (g176); the blur × noise 2 × 2 (g178); self-imitation on top of DAgger (g172); nfe 2 (g173b); E5 as a recipe component (g168); the teacher-clock rule; plateau work; RMD v1 / v2; round 4; π0.5 latency-sensitivity mechanisms; claim C as a novelty.

**Closed (details in §8):** g210 Goal on the board (+20.8, PASS), g211 board vs. server Object 100 / 200 ms (tie / board wins) and Goal 100 ms (tie), g209 always-call hold / zero delay (+3.5 / +2.5 n.s.; hybrid stops by rule), g208 fixed / random at q = 0.32 (−0.5 / −0.5), g207 hybrid stage 1 (u −2.0, always-call −1.0; not supported), P-H0 offline trigger probe (AUROC 0.922, supported), Pi trigger timing (16 samples 102 ms, 4 samples 71 ms), g206 Goal baselines (rule (b) not supported), g205 / g200 Goal DAgger (+14.4, supported), g204 aug on held-out (ties), g203 augmentation baseline (ties privileged), g202 camera seed 1 (+13.5), g201 held-out degradation (tie), g199 Goal demo head (95.0 / 50.6), g198 π0.5 Goal gate (98.0, passed), g197 camera vs. TurboVLA (+16.5, supported), collision-class trace check (ejections), g196 resolution-only interface test (+2.5 n.s.; side: distilled encoder +18 over its teacher), g195 / g193 l3 DAgger round (63.0, +3.5 n.s.; converges), g194 l3 demo head (29.5, −24.5; confounded), g192 / g191 M1 OFT-labelled round (+3.0 n.s., not supported as predicted), g190 OFT gate G2 (97.0%) + reference B3 (ours +6.5), g188 class balance (null), g187 success-only labels (hurts −5.0 / −7.5), g186 3-head ensemble (−3.0 / −3.5), g185 TILDE takeover (+2.5 n.s.; π0.5 rescues 19.7%), g184 takeover collection, g189 OFT orientation (no rotation), g183 TurboVLA at zero latency (Object +12.0 better under any deployment; Spatial −1.5 tie), g182 B2 Object (supported: +28.5 / +14.5 / +26.5), g181 privileged labels (+8.5), g180 non-privileged collection, B2 Spatial TurboVLA-NPU (tie), B1 Spatial baselines (tie with TurboVLA-CPU), g179 physical blur (no harm at 10-40 ms; no transfer), g178 unseen degradations (partial: B +10.0, A +1.0), g177 clean-round control (+48.5), g176 privileged camera round (+36.0; clean −2.5), g175 privileged collection, g174 si3v under camfx (29.0, collapses too), g173 camera (gain +14.0 survives; heads collapse) / nfe 2 (−3.5, not shown), g172 self-imitation on DAgger (−1.0), g170 joint head (passes at the boundary), g169 capacity (no), g168 dagger2 E5 (0.0), g167 Object on board (+20.0; demo +3.0 vs. sim), g166 speeds (holds; +15.5 / +14.5), g165 Object E5 (−5.5), g164 Object new collection (+24.5), g156 Spatial board (E5 +13.0 over demo, not attributable to E5; E8 +6.0), g163 Object training seeds (+19.0), g162 Object DAgger (+23.5), g161 stitched labels (not supported), g160 horizon (Spatial dagger3 only), g159 si3v E5 (falsified), g158 Object round-2 collection, g150b π0.5 Object (80.0; still gate 94.5 passes), g157 E5 interaction / still, g155 plan consistency (no), g154 E5 (+7.5), g153 RMD gain (saturates), g152 uniform mix (no), g151 RMD (NO-GO), g148 π0.5 traces, g144 round 3 (confirmed vs. demo-only +7.0; plateau; deployment gap −7.0 not closed), g145 training seeds (+8.5), g147 failure traces, g146 RMD collection, g150a Object demo-only (61.5 / 92.0), g142 gain → latency (DiD −1.0, refuted), g143 round-3 collection, g141 DAgger round 2 (63.5), g140 tracking gain (DAgger head ≈ π0.5), g138 SI × latency (DiD +5.5 n.s.), T2 cell 2 g136, g137 label-source control, g135 π0.5 keep-moving, T1 g130, T1b g131 / g133, T2 cell 1 g132, g129 π0.5 at 1.2 s, g127 π0.5 (beats ours), g128 latency at 15 / 20 cm/s (no effect), g124c, g123 SmolVLA, g125 self-imitation, g121 legs (TurboVLA CPU, MINERVA), g119 v²·L law (not confirmed), g122 fresh-observation probe (confounded), C23 TurboVLA + one SI round, grasp reward, RL ×4, faster gripper ×2, co-motion, close gate, retry reflex, MINERVA weighting / execution, fair hardware for SmolVLA, recent baselines (Q30), release-belt speed curve (Q27).

Code: `rt_gate/` (simulator harness `rt_eval.py`, `selfimit.py`, `track_gain.py`; analysis in `rt_gate/analysis/`, e.g. `compare.py`, `multiplicity.py`, `latency_law.py`) and `enc_sweep/`. Figures: `figures/fig_*.py`. Detailed tables: [PART2_LEARNING.md](../PART2_LEARNING.md), [PART1_HARDWARE.md](../PART1_HARDWARE.md).
