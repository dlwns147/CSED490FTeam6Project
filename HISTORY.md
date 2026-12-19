# project — history

Updated 2026-12-19 13:40 by `scripts/history.py` from the records (no model call). Current state: [RESEARCH.md](RESEARCH.md). Engine-era history (before session mode): [archive/engine/HISTORY.md](archive/engine/HISTORY.md).

Experiments 55 · closed 29 (abandoned 4, done 8, hold 10, infeasible 1, kill 3, promote 3) · running jobs 8 · measured GPU-h 144.9 · claims 59 · graveyard 17 · open decisions 9

## Decisions (newest first)

| Date | Experiment | Outcome | Computed / auditor | Note |
|---|---|---|---|---|
| 2026-12-19T04:15 | [E-0043](experiments/E-0043/) | **hold** | hold (OPE… / OPEN | Moving plate, sim with board-measured delays, 150 paired units: ours 113 vs released TurboVLA 112; rate 1.37x [0.81, 2.47], success +0.7 pp [-16.7, +18.7]; wit… |
| 2026-12-18T12:45 | [E-0042](experiments/E-0042/) | **hold** | hold (ana… / OPEN / BO… | View swap, LIBERO-10 head, sim, 45 cells x 2. Background + Sensor: clean minus perturbed +11.7 pp [-3.3,+26.7], near +7.5 [-1.7,+16.7], far +4.2 [-5.0,+13.3]. … |
| 2026-12-18T11:11 | [E-0041](experiments/E-0041/) | **done** |  /  | Feasibility build, gates g1, g2, g3c, g4 pass; g3 failed twice before Revision 1. Moving receptacle only; the bowl is still until grasped. |
| 2026-12-18T11:08 | [E-0040](experiments/E-0040/) | **promote** | promote (… / HOLDS | Moving targets until touched, 5 tasks, 97 units: success on the Pi 5 + Hailo-8L 88/97 vs sim 89/97, -1.0 pp [-5.2,+3.1] (margin 10); first grasp +2.1 [-3.1,+7.… |
| 2026-12-18T09:40 | [E-0039](experiments/E-0039/) | **kill** | kill (ana… / KILL | Sim, M2 (bowl moves 10 cm/s until touched), tasks 0,1,2,6,8, 150 units: a 24-step hold against a 1-step hold. Motion-specific cost of the pause on first grasps… |
| 2026-12-18T08:40 | [E-0038](experiments/E-0038/) | **hold** | hold (ana… / INCONCLUS… | M2 only (target moves until touched), 97 units, 5 tasks: D +6.7 pp [-28.0,+41.5]; R_move 2.71 [0.98,7.68] vs R_static 3.17 [2.69,3.74]; moving success OURS 89,… |
| 2026-12-18T06:00 | [E-0035](experiments/E-0035/) | **abandoned** |  /  | superseded by E-0038: base arm incomplete (14/30), code and results not in git (login2 only), F3 panel stops after release (G-10) |
| 2026-12-14T01:00 | [E-0055](experiments/E-0055/) | **done** |  /  | Exposure: 61/61 native successes on 105 Plus L10 cells have an executed gripper sign change under an independent redraw; 10/10 tasks; identity bit-exact -> all… |
| 2026-12-14T01:00 | [E-0056](experiments/E-0056/) | **infeasible** |  /  | Joint vs product arm-gripper law (frozen t2_l10_dagger3bcall, E8, NFE4, Plus L10). Parity exact (pre-divergence state bit-equal 116/116). Dev P3 116 pairs over… |
| 2026-12-13T12:55 | [E-0054](experiments/E-0054/) | **done** |  /  | C on 105 Plus L10 cells reproduced 63/105 exactly. Strict rule f=8 in 3 tasks, optimistic LB +0.00 -> row 1 (stop, parked). Direct-contact-only rule (not regis… |
| 2026-12-13T11:50 | [E-0053](experiments/E-0053/) | **abandoned** |  /  | review_1 blocking (0 pp gap; off-support units; precision) -> p3 showed off-support eligible units 3.5% of episodes from 4 of 10 tasks and necessity ~1/7: no r… |
| 2026-12-13T11:50 | [E-0052](experiments/E-0052/) | **done** |  /  | p3 (200 dev episodes): 117 first lifted releases, 23 eligible (11.5%), off-support 7 (3.5%, tasks 1,5,8,9 only); Nat and S reproduce 23/23; S-C discordance off… |
| 2026-12-13T11:30 | [E-0052](experiments/E-0052/) | **done** |  /  | p0: N sees 2 frames of state and images (velocity available), no prefix input. p1: 65/119 first lifted releases within 10 ticks after a reversal, 35 from post-… |
| 2026-12-13T10:55 | [E-0051](experiments/E-0051/) | **kill** | kill / kill | +3.0 pp [-2.0,+8.5]; eligible 121/200; teacher 37/121 vs restored N 31/121; per task net -10..+20 pp, task 6 +20 carries 4 of 6 (without it +1.1 pp); 3 tasks l… |
| 2026-12-13T10:55 | [E-0049](experiments/E-0049/) | **kill** | kill / kill | V_hat -0.0139 [-0.0326,+0.00002]; no family or task has V_hat > 0.04 (Robot +0.007 the only positive); repeated disagreements 3/210 all reversed (Camera, Langu… |
| 2026-12-13T09:30 | [E-0050](experiments/E-0050/) | **done** |  /  | Feasibility for C-0056 (40 dev F3 cells): eligible N failures 12/40 (CP upper 46.5%); restored replay agrees 16/17 in success, diverges at the independent-reru… |
| 2026-12-13T08:30 | [E-0035](experiments/E-0035/) | **hold** | inconclus… / hold | Student-state pi0.5 DAgger fine-tune N vs base on F3 v10 (200 cells): +7.0 pp [-2,+16] (N 61.5, base 54.5; pi0.5 68, TurboVLA 62 from E-0034); static +1 [0,+3]… |
| 2026-12-13T07:50 | [E-0048](experiments/E-0048/) | **done** |  /  | Feasibility (PARK check) for C-0055: float encoder x4dn3_raw.onnx runs on the Pi in the deployed loop; HEF-vs-float replay median 0.018 action std; dev 30 cell… |
| 2026-12-13T05:25 | [E-0037](experiments/E-0037/) | **done** |  /  | F3 failure anatomy: first lifted release within 0.5 s after reversal in 38/49 of our failures; lands 10-16 cm off; receptacle then static ~1000 steps; 48/49 re… |
| 2026-12-13T05:15 | [E-0036](experiments/E-0036/) | **abandoned** |  /  | prereg dropped before lock: probe p1 (40 dev cells) shows releases are not postponed (16-18 releases/episode in both arms, ~1/3 within 8 cm); RC 0.475 vs E8 0.… |
| 2026-12-13T04:55 | [E-0032](experiments/E-0032/) | **hold** | inconclus… / hold | sim 105 Plus L10 cells: base 58.1, C 60.0, R 58.1; R-C -1.9 [-10.7,+7.1]; recovery yield 48/119 accepted, 10375 frames, 14.5% of R draws; post-hoc R-C +12.5 on… |
| 2026-12-13T01:20 | [E-0034](experiments/E-0034/) | **hold** | inconclus… /  | sim stage S: throughput OURS/TurboVLA F2 1.23 [0.82,1.76], F3 0.83 [0.48,1.49]; real TurboVLA finishes in 16-18 s median (not 30-40 s like our head in stop-and… |
| 2026-12-13T00:35 | [E-0033](experiments/E-0033/) | **hold** | none /  | project track screen: without a deadline stop-and-think 1.2 s matches or beats our 50 ms on F2/F3 (F2 d8t L0-SAT -22 [-36,-8]); with a 20 s deadline ours leads… |
| 2026-12-12T21:00 | [E-0031](experiments/E-0031/) | **done** | none /  | infra: board chain 97.8 -> 10.9 s/episode (8.9x: 8 parallel sim clients + lazy render + threaded Pi server); seeded Pi noise; A1 sim determinism 20/20 max diff… |
| 2026-12-12T19:20 | [E-0025](experiments/E-0025/) | **hold** | none / hold | three fresh Pi repeats: Language-minus-Robot-init 0/+1/+4, mean +1.67 [-3.50,+6.84]; reversal Language 3-10%, Robot-init 10-17%; audit_2 sim finding withdrawn … |
| 2026-12-12T11:55 | [E-0029](experiments/E-0029/) | **promote** | improved / promote | board: paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; p95 latency 88 vs 123 … |
| 2026-12-12T11:30 | [E-0027](experiments/E-0027/) | **hold** | none / hold | pi0.5 fails 3/8 of BCall's board Robot-init failures (37.5% [25,50]); nominal failure 11/28 = 39.3% [14,58] (13/30 if 431/432 included); 5 teacher-only success… |
| 2026-12-12T09:20 | [E-0020](experiments/E-0020/) | **hold** | none / hold | sim name-switch score (one action) reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; paired decrease CIs exclude 0 in both layouts; Ex… |
| 2026-12-12T08:53 | [E-0021](experiments/E-0021/) | **promote** | none / promote | pi0.5 named first lift +17 [+4,+33], placement +10 [+2,+19] vs BCall (paired, task bootstrap); TurboVLA -5 [-15,0]; BCall's 5/100 all from one task; 5 tasks 0 … |
| 2026-12-12T08:10 | [E-0024](experiments/E-0024/) | **hold** | none / hold | sim pose penalty 0.00 pp [-10.26, +8.70] on 28 Robot-init cells, 8 vs 8 discordances; no row qualifies; mechanism counts unqualified (one-task bound); shared d… |
| 2026-12-12T06:16 | [E-0028](experiments/E-0028/) | **abandoned** |  /  | open-loop first-chunk heading has no target-independent reference: geometric target voids on curved approaches (smoke teacher nominal 0.31 rad); own-endpoint r… |

## Theses (process/theses.md)

- T-1 · Name grounding in a distilled tiny policy · proposed · opened 2026-12-07
- T-2 · Paraphrase robustness without a large language model · proposed · opened 2026-12-07
- T-3 · Board-vs-sim deployment gap and repeatability · proposed · opened 2026-12-07

## Experiments in flight

| ID | Title | Estimand | Code | Review | Lock | Report | Verdict (computed) | Audit | Jobs |
|---|---|---|---|---|---|---|---|---|---|
| [E-0059](experiments/E-0059/) | Fresh paired LIBERO-Plus Spatial comparison on Raspberry Pi 5 + Hailo… | The deployed-head minus deployed adapted-TurboVLA differenc… | new. Extend the common p4-v2 harness with live artifact and reset attestation, pre-auto-reset logging and the locked analyzer. Reuse both native policy servers. | – | – | probing | – | – | 132 |
| [E-0058](experiments/E-0058/) |  |  |  | – | – | probed | – | – | 47 |
| [E-0057](experiments/E-0057/) | E-0057 — Paired-view and incumbent LIBERO-10 checkpoints at board-mea… | Candidate minus incumbent in mean environment episode succe… | small. Adapt the p4 runner to native perturbed and nominal observations, disable forced replans, guard units against the locked manifest, extend logging, and add the registered analyzer. | – | – | failed | – | – | 3 |
| [E-0030](experiments/E-0030/) | Preregistration — Blinded human text-only command recovery | (question) On held-out paraphrases, can blinded human reade… |  | – | ✓ | – | – | – | 0 |
| [E-0026](experiments/E-0026/) | Preregistration — Image-assisted reader panel on ambiguous subset (E-… | (metrics) delta_U_image_minus_U_fresh_text, fraction_resolv… |  | – | ✓ | – | – | – | 0 |
| [E-0023](experiments/E-0023/) | Preregistration — Reconstruct historical selector scores | (question) Did a traceable mismatch in the source command, … |  | – | ✓ | – | – | ? | 9 |
| [E-0022](experiments/E-0022/) | Preregistration — Does student steering weaken away from expert examp… | (question) At matched approach geometry and history, does s… |  | – | ✓ | – | – | ? | 0 |
| [E-0019](experiments/E-0019/) | Preregistration — E-0019: policy-side paraphrase training on Spatial … |  |  | – | ✓ | – | – | – | 4 |
| [E-0018](experiments/E-0018/) | Preregistration — E-0018: which off-board instruction canonicalizer i… |  |  | – | ✓ | – | – | – | 3 |
| [E-0017](experiments/E-0017/) | Preregistration — E-0017: does a canonical / retrieved instruction re… | (question) BCall's Language family on the fresh panel is 22… |  | – | ✓ | – | – | – | 1 |
| [E-0016](experiments/E-0016/) | Preregistration — E-0016: crossed-bowl Spatial training (relational t… |  |  | – | ✓ | – | – | – | 1 |
| [E-0015](experiments/E-0015/) | Preregistration — E-0015: does π0.5 follow counterfactual relational … |  |  | – | ✓ | – | – | – | 2 |
| [E-0014](experiments/E-0014/) | Preregistration — E-0014: auxiliary privileged named-target predictio… | (question) does supervising the FiLM-conditioned shared hid… |  | – | ✓ | – | – | – | 1 |
| [E-0013](experiments/E-0013/) | Preregistration — E-0013: matched-frame Hailo-8L replay of E-0010's r… | (question) does the reset-level name response of the E-0010… |  | – | ✓ | – | – | – | 2 |
| [E-0012](experiments/E-0012/) | Preregistration — E-0012: zero-fit invalidator of C-0019 (privileged … | (question) if a controller had a perfect name-directed plan… |  | – | ✓ | – | – | – | 1 |
| [E-0011](experiments/E-0011/) | Preregistration — E-0011 (P-REDIRECT): do later replans read the inst… | (question) when the student's instruction is switched to th… |  | – | ✓ | – | – | – | 1 |
| [E-0010](experiments/E-0010/) | Preregistration — E-0010: P-MIX with episode-correct history (--hist_… | (question) once the decision frame's history is correct, do… |  | – | ✓ | – | – | – | 0 |
| [E-0009](experiments/E-0009/) | Preregistration — E-0009: does the DAgger history-boundary bug change… | (question) with each DAgger row's history taken from its ow… |  | – | ✓ | – | – | ? | 3 |
| [E-0008](experiments/E-0008/) | Preregistration — E-0008: P-REACH: zero-rollout early-plan identity p… |  |  | – | ✓ | – | – | pass | 0 |
| [E-0007](experiments/E-0007/) | Preregistration — E-0007: P-CONF-2: expert-only fine-tuning at exact … |  |  | – | ✓ | – | – | pass | 0 |
| [E-0006](experiments/E-0006/) | Preregistration — E-0006: Q-Pi40: BC-adapted TurboVLA on the Pi CPU v… |  |  | – | ✓ | – | – | – | 0 |
| [E-0005](experiments/E-0005/) | Preregistration — E-0005: P-PHASE: phase-partitioned sources (plan + … |  |  | – | ✓ | – | – | ? | 0 |
| [E-0004](experiments/E-0004/) | Preregistration — E-0004: P-MIX: BCall mixture + 25% factorial expert… |  |  | – | ✓ | – | – | pass | 0 |
| [E-0003](experiments/E-0003/) | Preregistration — E-0003: P-DOSE: decorrelation x decision-frame dose… |  |  | – | ✓ | – | – | pass | 0 |
| [E-0002](experiments/E-0002/) | Preregistration — E-0002: P-NCON: within-scene name pairs vs one-name… |  |  | – | ✓ | – | – | pass | 0 |
| [E-0001](experiments/E-0001/) | Preregistration — E-0001: Q-Pi39: board BCall Spatial on 210 fresh LI… |  |  | – | ✓ | – | – | pass | 0 |

## Idea board: earlier ideas not tested yet (taking one up = a candidate for the value gate)

| Claim | Kind | Status | Gate class | Title |
|---|---|---|---|---|
| C-0059 | hypothesis | open | not gated | Joint arm-gripper dependence of the 4-step flow head is worth >=15 pp on Plus L10 |
| C-0058 | hypothesis | open | not gated | Appearance of a completed first placement derails the 12M student beyond collisions on Plus L10 |
| C-0057 | hypothesis | open | not gated | Truthful post-reversal imagery causes premature off-support release |
| C-0054 | hypothesis | hypothesized | not gated | Teacher recovery segments close part of the LIBERO-10 gap |
| C-0052 | hypothesis | hypothesized | not gated | Deployed inference changes consequential commands |
| C-0051 | hypothesis | hypothesized | not gated | Execution timing changes Spatial outcomes |
| C-0050 | hypothesis | hypothesized | not gated | Run variation explains Spatial disagreements |
| C-0049 | hypothesis | hypothesized | not gated | Success-detector false negative on valid placement |
| C-0048 | hypothesis | hypothesized | not gated | Wrong-object lift miscounted as post-lift failure |
| C-0047 | hypothesis | hypothesized | not gated | Premature release outside valid region |
| C-0046 | hypothesis | hypothesized | not gated | Grasp slip during carry |
| C-0045 | hypothesis | hypothesized | not gated | Destination-directed transport stall after lift |
| C-0044 | hypothesis | hypothesized | not gated | 12M capacity or int8 precision limit |
| C-0042 | hypothesis | hypothesized | not gated | Single-run family-ranking variance |
| C-0041 | hypothesis | hypothesized | not gated | Episode-horizon exhaustion (eval artifact) |
| C-0039 | hypothesis | hypothesized | not gated | Training-init coverage gap (OOD start) |
| C-0038 | hypothesis | hypothesized | not gated | Arm-posture kinematic execution limit |
| C-0037 | hypothesis | hypothesized | not gated | Opening-command error from unfamiliar start |
| C-0036 | hypothesis | hypothesized | not gated | Record mismatches inflate command-selection errors |
| C-0035 | hypothesis | hypothesized | not gated | Paraphrases omit a distinguishing scene detail |
| C-0034 | hypothesis | hypothesized | not gated | Selectors confuse spatial relational roles |
| C-0033 | hypothesis | hypothesized | not gated | Equivalent object descriptions disrupt command selection |
| C-0032 | hypothesis | hypothesized | not gated | Similarity scoring misses encoded command distinctions |
| C-0031 | hypothesis | hypothesized | not gated | Scene facts resolve ambiguous references |
| C-0030 | question | open | not gated | Why the 2-step belt delay costs 9-11 points |
| C-0029 | problem | observed | not gated | Is the paraphrase command identifiable from text alone |
| C-0028 | question | open | not gated | Do board and sim disagree reproducibly per cell |
| C-0027 | problem | observed | not gated | Robot-init is the weakest observed board family |
| C-0024 | problem | observed | not gated | Reset-plan gate can pass with closed-loop failure |
| C-0023 | solution | hypothesized | not gated | Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the dec… |
| C-0022 | question | open | not gated | At fixed reset mass and total expert share, how does redistributing later pre-close weights change motor targ… |
| C-0021 | solution | hypothesized | not gated | A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated … |
| C-0020 | question | open | not gated | On common held-out pre-close states, does the decorrelated donor supply prompt-directed heading changes, and … |
| C-0019 | solution | hypothesized | not gated | Factorize each pre-close reach: supervise its planar heading (target choice) from the decorrelated (rho=0) ex… |
| C-0002 | problem | observed | not gated | The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed … |

Graveyard entries with a revive condition (check whether it is now met): G-0001 (a timing-matched decomposition shows the delivery benefit exceeds the solver co…); G-0002 (a pre-dispatch signal predicts deadline crossings (AUC > 0.6) on held-out tasks); G-0003 (an undiluted dose on a task where target displacement during the delay dominate…); G-0004 (a decoder with >= 95% per-layout identity accuracy on deployed features); G-0005 (a motor-retaining recipe makes the same contrast interpretable); G-0006 (—); G-0007 (—); G-0008 (—); G-0009 (—); G-0010 (—); G-0011 (—); G-0012 (—); G-0013 (PI reopens it); G-0014 (a target-conditioned architecture whose action path demonstrably reads the supe…); G-0017 (a family-level or recalibrated HEF shows repeated same-sign disagreements on a …); G-0018 (a selective trigger that identifies teacher-only cells prospectively, or a sett…); G-0015 (a policy that tracks the newest observation, or a target that keeps moving thro…)

## Claims

**supported** (4): C-0001 On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on …; C-0003 At the reset frame, name-directed plans need BOTH a training distribu…; C-0005 Mixing a 25% decorrelated expert stream into BCall training retains n…; C-0009 Plans of fine-tuned heads trained with one name per scene are name-bl…

**refuted** (4): C-0004 Within-scene name pairs (same start, both names) add a material (>= 1…; C-0007 Expert-only fine-tuning of the BCall Object head at exact rho retains…; C-0055 Int8 Hailo encoder redistributes which scenes succeed despite aggrega…; C-0056 pi0.5 takeover after the first missed release rescues >= 10 pp of F3

**hypothesized** (34): C-0021 A specified slot-position penalty may improve behavioral prompt-direc…; C-0023 Collect one DAgger round of student trajectories and relabel the firs…; C-0031 Scene facts resolve ambiguous references; C-0032 Similarity scoring misses encoded command distinctions; C-0033 Equivalent object descriptions disrupt command selection; C-0034 Selectors confuse spatial relational roles; C-0035 Paraphrases omit a distinguishing scene detail; C-0036 Record mismatches inflate command-selection errors; C-0037 Opening-command error from unfamiliar start; C-0038 Arm-posture kinematic execution limit; C-0039 Training-init coverage gap (OOD start); C-0040 Shared base-task difficulty confound; C-0041 Episode-horizon exhaustion (eval artifact); C-0042 Single-run family-ranking variance; C-0043 Teacher-inherited behaviour under init shift; C-0044 12M capacity or int8 precision limit; C-0045 Destination-directed transport stall after lift; C-0046 Grasp slip during carry; C-0047 Premature release outside valid region; C-0048 Wrong-object lift miscounted as post-lift failure; C-0049 Success-detector false negative on valid placement; C-0050 Run variation explains Spatial disagreements; C-0051 Execution timing changes Spatial outcomes; C-0052 Deployed inference changes consequential commands; C-0054 Teacher recovery segments close part of the LIBERO-10 gap

**observed** (8): C-0002 The deployed Object heads do not follow the object name when names an…; C-0010 Harness bug (fixed 2026-12-02): SAME_STEP auto-reset advanced LiberoE…; C-0018 With episode-correct history, the motor-retaining mixture (25% decorr…; C-0024 Reset-plan gate can pass with closed-loop failure; C-0026 Teacher and 216M baseline on crossed cells unmeasured; C-0027 Robot-init is the weakest observed board family; C-0029 Is the paraphrase command identifiable from text alone; C-0053 Paraphrase-trained head improves board success without family losses

**open** (9): C-0008 Does BC-adapted TurboVLA (216M, Pi CPU, deployment timing) beat or ma…; C-0020 On common held-out pre-close states, does the decorrelated donor supp…; C-0022 At fixed reset mass and total expert share, how does redistributing l…; C-0025 Does the name still steer after motion starts; C-0028 Do board and sim disagree reproducibly per cell; C-0030 Why the 2-step belt delay costs 9-11 points; C-0057 Truthful post-reversal imagery causes premature off-support release; C-0058 Appearance of a completed first placement derails the 12M student bey…; C-0059 Joint arm-gripper dependence of the 4-step flow head is worth >=15 pp…

## Scout batches and the value gate

| Batch (seats) | Codex | Claude | Gate (PASS / MERGE / PARK / REJECT) | Classes | Adopted |
|---|---|---|---|---|---|
| frontier-261218 | – | – | – | – | 0 |
| frontier-261213b | [0 gaps](scouts/frontier-261213b/codex.md) | [0 gaps](scouts/frontier-261213b/claude.md) | – | – | 0 |
| frontier-261213 | [0 gaps](scouts/frontier-261213/codex.md) | [0 gaps](scouts/frontier-261213/claude.md) | – | – | 0 |
| frontier-261212 | [0 gaps](scouts/frontier-261212/codex.md) | [0 gaps](scouts/frontier-261212/claude.md) | – | – | 0 |
| 261213-1255-D1b18 (claude=literature codex=observations | areas: grasp, placement, precision, object pose, initial state, contact
Request: D1 (a head that runs well on the Pi + Hailo on a harder benchmark than clean LIBERO-Spatial; board-measured success above the incumbent) with G-9 (Pi-class frontier, process/frontier.md "Goal P"). Theses T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim gap.
Measured baseline records:
- LIBERO-10 head t2_l10_dagger3bcall (sim, E-0032 audited hold, 105 Plus L10 cells): base 58.1, C (student-state pi0.5 labels) 60.0, R (labels + teacher recovery segments) 58.1; R-C -1.9 [-10.7,+7.1]; R-C +12.5 on tasks 2,3,7,8 vs -10.8 on the rest; recovery was 14.5% of R's draws.
- Spatial incumbent t2_ours_para_t: LIBERO-Plus Spatial board 187/210 vs prior 172/210 (E-0029, paraphrase training); remaining failures 23: Robot-init 9, Language 1, others 13 across 5 families.
- E-0027: pi0.5 solves 5 of 8 of BCall's board Robot-init failures (student-side gap). E-0021: crossed Object, pi0.5 vs BCall named first lift +17 pp.
- Pi decision 27-32 ms (HEF encoder ~8.8 ms/frame, head ~26.6 ms at NFE 4).
Do not re-propose: recovery DAgger mixes (E-0032), paraphrase training (E-0029, done), Hailo calibration recipes (batch 12), candidate selection at the head (batch 14 K1), arm-gripper factorization (batch 14 K2), more seeds or larger runs of earlier tests.
- E-0042 p0 (code reading): the head's inputs are only 2 time frames (request tick and the tick before) of 2-camera image features and 8-d state, plus the instruction; no longer history, no progress / stage signal, no action-prefix input.
- Batch 15 (not adopted): teacher-value targets for on-policy distillation (over the 12 GPU-h cap); information-acquisition behaviour (decision-free).
- E-0044 p1 (census, not audited): on the 105 Plus L10 cells the E-0032 C head scores 63/105 (reproduced exactly). Of 42 failures, 26 never reach a stable completed placement (the first sub-goal is not done or is not a placement), 16 complete one, 14 keep it; only 8 are contact-free afterwards (tasks 3, 4, 7). Per task C ok/cells: t0 6/11, t1 10/13, t2 11/14, t3 0/7 (two moka pots on the stove), t4 5/8, t5 8/9, t6 9/10, t7 3/7, t8 5/12, t9 6/14. pi0.5 sim on the same L10 cells: 81.0 vs our head 62.9 on the board.
Do not re-propose also: teacher-value distillation targets (batch 15 K1), information-acquisition behaviour (batch 15 K2), completed-subgoal appearance (batch 17 K1, parked: C-0058), action-history heads (batch 17 K2), dynamic-task release mechanisms (batches 9, 10, 13, 16).
Wanted: a mechanism for why the L10 head fails before or at its first sub-goal on specific tasks (task 3 0/7, tasks 8 and 9 ~40%) where pi0.5 succeeds, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h).) | [1 gaps](scouts/261213-1255-D1b18/codex.md) (bridge 1) | [1 gaps](scouts/261213-1255-D1b18/claude.md) (bridge 1) | [claude](scouts/261213-1255-D1b18/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261213-1255-D1b18/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, superficial 1; codex: ; split 0 | 0 |
| 261213-1150-D1b17 (codex=literature claude=observations | areas: memory, history, subgoal, progress, stage, long-horizon, action head, flow matching
Request: D1 (a head that runs well on the Pi + Hailo on a harder benchmark than clean LIBERO-Spatial; board-measured success above the incumbent) with G-9 (Pi-class frontier, process/frontier.md "Goal P"). Theses T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim gap.
Measured baseline records:
- LIBERO-10 head t2_l10_dagger3bcall (sim, E-0032 audited hold, 105 Plus L10 cells): base 58.1, C (student-state pi0.5 labels) 60.0, R (labels + teacher recovery segments) 58.1; R-C -1.9 [-10.7,+7.1]; R-C +12.5 on tasks 2,3,7,8 vs -10.8 on the rest; recovery was 14.5% of R's draws.
- Spatial incumbent t2_ours_para_t: LIBERO-Plus Spatial board 187/210 vs prior 172/210 (E-0029, paraphrase training); remaining failures 23: Robot-init 9, Language 1, others 13 across 5 families.
- E-0027: pi0.5 solves 5 of 8 of BCall's board Robot-init failures (student-side gap). E-0021: crossed Object, pi0.5 vs BCall named first lift +17 pp.
- Pi decision 27-32 ms (HEF encoder ~8.8 ms/frame, head ~26.6 ms at NFE 4).
Do not re-propose: recovery DAgger mixes (E-0032), paraphrase training (E-0029, done), Hailo calibration recipes (batch 12), candidate selection at the head (batch 14 K1), arm-gripper factorization (batch 14 K2), more seeds or larger runs of earlier tests.
- E-0042 p0 (code reading): the head's inputs are only 2 time frames (request tick and the tick before) of 2-camera image features and 8-d state, plus the instruction; no longer history, no progress / stage signal, no action-prefix input.
- Batch 15 (not adopted): teacher-value targets for on-policy distillation (over the 12 GPU-h cap); information-acquisition behaviour (decision-free).
Do not re-propose also: teacher-value distillation targets (batch 15 K1), information-acquisition behaviour (batch 15 K2), dynamic-task release mechanisms (batches 9, 10, 13, 16).
Wanted: a mechanism for a measured deficit on a harder benchmark (LIBERO-10 / Plus L10 / PRO), a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h).) | [1 gaps](scouts/261213-1150-D1b17/codex.md) (bridge 1) | [1 gaps](scouts/261213-1150-D1b17/claude.md) (bridge 1) | [claude](scouts/261213-1150-D1b17/gate_claude.md): 0 / 0 / 1 / 1<br>[codex](scouts/261213-1150-D1b17/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | 0 |
| 261213-1100-G7b16 (claude=literature codex=observations | areas: moving target, conveyor, intercept, timing, prediction, handover, dynamic
Request: G-7 / D2 (dynamic tasks where on-board speed matters; board head-to-head vs pi0.5 and TurboVLA at deployment timing), after E-0041. Read process/frontier.md (Goal P and the dynamic-task rows). Deliverable D2; D3 welcome.
Measured records (sim, deployment timing, LIBERO-Spatial tasks 0-9, F3 v10 = receptacle moving at 10 cm/s with random reversals; the receptacle stops for good at the first lifted release):
- E-0034/E-0037: F3 pi0.5 68/100, TurboVLA 62/100, ours 50/100. 38 of our 49 failures make the first lifted release within 0.5 s after a receptacle reversal (pi0.5 18/32, TurboVLA 17/34); object lands where released (<= 5 mm), first-release offset 10-16 cm in failures vs 4.5-8 cm in successes; no speed-proportional lag.
- E-0035 (audited hold): student-state pi0.5 DAgger fine-tune N 61.5% vs base 54.5% (+7.0 pp [-2,+16]); failures stay in transport/place.
- E-0041 (scored KILL, audit pending): 200 cells, 121 where N's first release missed; from a restored snapshot just after that release, pi0.5 at its deployment delay (2-3 steps) finishes 37/121, N 31/121 (+3.0 pp [-2.0, +8.5]); 18 teacher-only vs 12 N-only rescues; failing arms re-grasp 20-50 times. After a missed first release nobody re-places reliably on the now-static receptacle, so the outcome is mostly decided at or before the first release.
- E-0036 probe: 16-18 releases per episode; executing chunks through a predicted release leaves success unchanged.
- Our loop: async E8 at 50 ms, 27-32 ms per decision on Pi 5 + Hailo-8L; 9.5M int8 encoder + 12M flow head.
Do not re-propose: release commitment / split-clock release (batch 9), velocity-input or foresight heads (batch 10), recovery DAgger mixes (E-0032), more DAgger data / larger budget for N (E-0035), teacher takeover after a missed release (E-0041), position-anchoring priors (batch 13 K2), receptacle-tracking auxiliary losses (knowledge/graveyard.jsonl).
Wanted: a mechanism for why the first lifted release happens right after a reversal and off target (what the head sees and does in the 0.5 s before it), a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h). Several candidates welcome.) | [1 gaps](scouts/261213-1100-G7b16/codex.md) (bridge 1) | [1 gaps](scouts/261213-1100-G7b16/claude.md) (bridge 1) | [claude](scouts/261213-1100-G7b16/gate_claude.md): 0 / 0 / 2 / 0<br>[codex](scouts/261213-1100-G7b16/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 2; codex: ; split 0 | 0 |
| 261213-0952-D1b15 (codex=literature claude=observations | areas: long-horizon, LIBERO-10, generalization, robustness, distillation, small policy
Request: D1 (a head that runs well on the Pi + Hailo on a harder benchmark than clean LIBERO-Spatial; board-measured success above the incumbent) with G-9 (Pi-class frontier, process/frontier.md "Goal P"). Theses T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim gap.
Measured baseline records:
- LIBERO-10 head t2_l10_dagger3bcall (sim, E-0032 audited hold, 105 Plus L10 cells): base 58.1, C (student-state pi0.5 labels) 60.0, R (labels + teacher recovery segments) 58.1; R-C -1.9 [-10.7,+7.1]; R-C +12.5 on tasks 2,3,7,8 vs -10.8 on the rest; recovery was 14.5% of R's draws.
- Spatial incumbent t2_ours_para_t: LIBERO-Plus Spatial board 187/210 vs prior 172/210 (E-0029, paraphrase training); remaining failures 23: Robot-init 9, Language 1, others 13 across 5 families.
- E-0027: pi0.5 solves 5 of 8 of BCall's board Robot-init failures (student-side gap). E-0021: crossed Object, pi0.5 vs BCall named first lift +17 pp.
- Pi decision 27-32 ms (HEF encoder ~8.8 ms/frame, head ~26.6 ms at NFE 4).
Do not re-propose: recovery DAgger mixes (E-0032), paraphrase training (E-0029, done), Hailo calibration recipes (batch 12), candidate selection at the head (batch 14 K1), arm-gripper factorization (batch 14 K2), more seeds or larger runs of earlier tests.
Wanted: a mechanism for a measured deficit on a harder benchmark (LIBERO-10 / Plus L10 / PRO), a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h).
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0952-D1b15/observations.md)) | [1 gaps](scouts/261213-0952-D1b15/codex.md) (bridge 1) | [1 gaps](scouts/261213-0952-D1b15/claude.md) (bridge 1) | [claude](scouts/261213-0952-D1b15/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261213-0952-D1b15/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | 0 |
| 261213-0930-G9b14 (claude=literature codex=observations | areas: quantization, int4, low-bit, latency, energy, NPU, flow matching, few-step, edge
Request: G-9 research track, second batch on Goal P gaps not yet covered (batch 12 covered G-P2: int8 encoder; C-0055 / E-0039 running). Read process/frontier.md "Goal P". Deliverables D1 / D3.
Gaps to start from (name the frontier row behind the one you pick):
- G-P3: no same-board result for a low-bit flow head (W8A8 vs W4A4 / mixed) on closed-loop success; VLAQuantBench reports W4A4 head collapse (7.0% / 70.5% vs 99.0%) on GPU emulation.
- G-P4: no tail latency (p95) / thermal repeatability / energy per decision or per success on Pi + NPU.
- G-P5: compute split between the NPU encoder and the CPU flow head (action expert = 67% of time in edge VLAs); our head runs NFE 4 on the Pi CPU (head ~27 ms of the 27-32 ms decision).
Measured baseline records (ours):
- Decision 27-32 ms on Pi 5 + Hailo-8L: HEF encoder ~8.8 ms per frame (4 frames per decision, previous frames re-encoded), head ~26.6 ms (E-0038 p1, Pi-busy 1.0 s per episode).
- Board LIBERO-Plus Spatial: t2_ours_para_t 187/210 (E-0029). Float encoder on Pi CPU 105 ms per frame; HEF vs float first-chunk action error median 0.018 action std (E-0038).
- Same-seed reruns flip 3-10% of outcomes (E-0025, E-0038).
Do not re-propose: Hailo calibration recipes (batch 12 K1, rejected), scene-level HEF-vs-float variance (C-0055, running), more seeds of earlier tests.
Wanted: a mechanism for a measured Pi-class gap, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim or <= 4 board-h, readable within 4 h).
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0930-G9b14/observations.md)) | [3 gaps](scouts/261213-0930-G9b14/codex.md) (bridge 1) | [1 gaps](scouts/261213-0930-G9b14/claude.md) (bridge 1) | [claude](scouts/261213-0930-G9b14/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261213-0930-G9b14/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, superficial 1; codex: ; split 0 | 0 |
| 261213-0830-G7b13 (codex=literature claude=observations | areas: dynamic, moving target, real-time, asynchronous, action chunking, closed-loop, reactive
Request: G-7 / D2 (dynamic tasks where on-board speed matters; board head-to-head vs pi0.5 and TurboVLA at deployment timing). Resumed after E-0035 (decision D-PI-261213-3). Read process/frontier.md (Goal P and the dynamic-task rows). Deliverable D2; D3 welcome.
Measured baseline records (sim, deployment timing, LIBERO-Spatial tasks 0-9):
- E-0035 (audited hold): F3 v10 (receptacle 10 cm/s, random reversals) 200 cells: our head base 54.5%, student-state pi0.5 DAgger fine-tune N 61.5% (+7.0 pp [-2,+16]); gains on 6/10 tasks, losses on 3; failures in transport/place in both arms; release offset and holds unchanged. F2 d8t (target teleported 8 cm): N 51 vs base 53, per-task swings +-50-60 pp that cancel, most failures in approach.
- E-0034/E-0037: F3 pi0.5 68/100, TurboVLA 62/100, ours 50/100. 38 of our 49 failures make the first lifted release within 0.5 s after a receptacle reversal (pi0.5 18/32, TurboVLA 17/34); object lands where released (<= 5 mm), 10-16 cm off; the receptacle then stops for good; 48/49 failures re-grasp but never place on the static receptacle. No speed-proportional lag.
- E-0036 probe: 16-18 releases per episode; about 1/3 land within 8 cm.
- Our loop: async E8 at 50 ms, 27-32 ms per decision on Pi 5 + Hailo-8L; 9.5M int8 encoder + 12M flow head.
Do not re-propose: release commitment / split-clock release (batch 9), velocity-input or foresight heads (batch 10), recovery DAgger mixes (E-0032), more DAgger data / larger budget for N (E-0035; that is more units), receptacle-tracking auxiliary losses already in the graveyard (check knowledge/graveyard.jsonl).
Wanted: a mechanism for the measured failure (premature release after reversal; failed re-place on a static receptacle), a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h). Several candidates welcome.
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0830-G7b13/observations.md)) | [1 gaps](scouts/261213-0830-G7b13/codex.md) (bridge 1) | [1 gaps](scouts/261213-0830-G7b13/claude.md) (bridge 1) | [claude](scouts/261213-0830-G7b13/gate_claude.md): 0 / 0 / 1 / 1<br>[codex](scouts/261213-0830-G7b13/gate_codex.md): 0 / 0 / 1 / 1 | claude: moderate 1, incremental 1; codex: moderate 2; split 1 | 0 |
| 261213-0640-G9b12 (claude=literature codex=observations | areas: edge, Raspberry Pi, NPU, quantization, int8, distillation, on-device, small policy, energy, latency
Request: R: G-9 (user 2026-12-13: first establish the newest, best work for Pi-class deployment and its gaps, then propose). Read process/frontier.md section "Goal P" (Pi-class leaders: IMPACT/vla.simd, MINERVA, NanoVLA, Ash, RTPolicy, Pi 5 + Hailo-8L depth student arXiv:2611.32718, VLAQuantBench, ActQuant, NPU-offload papers) and its stated gaps. Deliverables D1 (better board head on a harder benchmark) and D3 (one principled idea the board confirms).
Goal P gaps to start from (pick one, name the frontier row behind it):
- G-P1 no Pi-class result on held-out robustness families (Plus/PRO, noun swaps, paraphrases) with task-cluster intervals at matched Pi cost.
- G-P2 no sim-to-board gap analysis of pi0.5 -> NPU-CNN distillation (what the int8 NPU encoder loses, per family).
- G-P3 no same-board W8A8 vs low-bit flow-head success; INT4 heads collapse in VLAQuantBench (7.0% / 70.5% vs 99.0%).
- G-P4 no tail latency (p95) / thermal repeatability or energy per decision / per success on Pi + NPU.
- G-P5 compute allocation between NPU encoder and CPU head (action expert = 67% of time in edge VLAs).
Measured baseline records (ours, board unless noted):
- Method in use t2_ours_para_t: LIBERO-Plus Spatial board 187/210 vs prior 172/210 (E-0029); BCall Plus Spatial board 84.8%.
- 9.5M int8 CNN encoder on Hailo-8L + 12M flow head on Pi 5 CPU, async loop E8 at 50 ms, 27-32 ms per decision.
- LIBERO-10 (sim, E-0032): base 58.1, C 60.0, R 58.1 (105 Plus cells); recovery DAgger did not help on average (R-C +12.5 on tasks 2,3,7,8, -10.8 on the rest).
- Dynamic F3 (sim, E-0037): ours 50/100, pi0.5 68/100, TurboVLA 62/100; failures in the place phase.
Do not re-propose: release commitment / split-clock release (batch 9), velocity-input or foresight heads (batch 10), recovery DAgger mixes (E-0032), paraphrase training (E-0029, done).
Wanted: a mechanism for a measured Pi-class gap, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h), and a board confirmation step. Several candidates welcome.
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0640-G9b12/observations.md)) | [1 gaps](scouts/261213-0640-G9b12/codex.md) (bridge 1) | [1 gaps](scouts/261213-0640-G9b12/claude.md) (lit-lit 1) | [claude](scouts/261213-0640-G9b12/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261213-0640-G9b12/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | 0 |
| 261213-0540-G8b11c (codex=literature claude=observations | areas: moving, dynamic, event, release, recovery, regrasp, on-policy distillation, chunk, asynchronous
Request: R: G-8 (user 2026-12-13: propose gaps and hypotheses from the newest, best research relevant to us). Frontier refreshed 2026-12-13 (process/frontier.md). New input: E-0037 F3 failure anatomy (process/observations.md, 2026-12-13). Do not re-propose: release commitment / split-clock release (batch 9), velocity-input or foresight heads for pursuit lag (batch 10: E-0037 shows no speed-proportional lag). Deliverables D2 (board dynamic head-to-head), D3 (one principled idea).
Wanted: a mechanism for the measured failure, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, and a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h). Several candidates welcome.

Measured baseline record (E-0037 from E-0034 traces, F3 v10, LIBERO-Spatial tasks 0-9 x 10 inits, 60 s cap; measurement, not audited; experiments/E-0037/results/anatomy.md):
- Success at 60 s: ours 50/100, pi0.5 68/100, TurboVLA 62/100.
- The receptacle stops for good at the first lifted release (environment rule).
- Our failures: 38 of 49 make the first lifted release within 0.5 s after a receptacle reversal (pi0.5 18/32, TurboVLA 17/34). The object lands where released (<= 5 mm). First-release object-receptacle offset: median 0.095-0.159 m in failures vs 0.045-0.083 m in successes.
- No speed-proportional lag (slope -0.14 s, |r| <= 0.1); across-belt offset as large as along-belt.
- After the off-target release the receptacle is static for ~1000 steps; 48 of 49 failing episodes re-grasp but never place. Successes after an earlier release (recovery): ours 16/50, pi0.5 27/68, TurboVLA 13/62.
- Being tested: E-0035 (DAgger on pi0.5 labels at our own F2/F3 states, includes post-drop states). E-0036 (execute through predicted release) dropped: no effect (probe p1).

Area 1 — release decision at target-motion events. Frontier rows: event-triggered pi0.5 (arXiv:2609.22587: displaced plate 85% vs best fixed gap 60%), reactivity study (arXiv:2611.15491), VLALagBench schedule selection (arXiv:2611.03103), KPE-AC / GRACE-VLA / IGAC adaptive execution (arXiv:2612.10401, 2612.06802, 2612.16123). Open point: why a fast small head releases right after a reversal, and what makes the release decision robust to a sudden change in target motion.
Area 2 — recovery after an off-target drop (now a static re-grasp-and-place task from an unusual object pose). Frontier rows: on-policy distillation (FastOPD arXiv:2610.02832, multi-teacher velocity OPD arXiv:2610.21522), TILDE recovery states, CoTinyVLA, LIBERO-Plus / PRO robustness (Robot-init family hardest for small students). Open point: a small distilled head re-grasps but never places from post-drop states that pi0.5 recovers from more often; which property of the student (state coverage, single-frame ambiguity, task-phase confusion after a release) causes it.
Codex co-proposal (kit 463b2d9 CODEX_ONLY) on batch 11's areas: in batch 11 the Codex seat returned no candidate under the old stage 2.
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0540-G8b11c/observations.md)) | [1 gaps](scouts/261213-0540-G8b11c/codex.md) (bridge 1) | [0 gaps](scouts/261213-0540-G8b11c/claude.md) | [codex](scouts/261213-0540-G8b11c/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261213-0525-G8b11 (claude=literature codex=observations | areas: moving, dynamic, event, release, recovery, regrasp, on-policy distillation, chunk, asynchronous
Request: R: G-8 (user 2026-12-13: propose gaps and hypotheses from the newest, best research relevant to us). Frontier refreshed 2026-12-13 (process/frontier.md). New input: E-0037 F3 failure anatomy (process/observations.md, 2026-12-13). Do not re-propose: release commitment / split-clock release (batch 9), velocity-input or foresight heads for pursuit lag (batch 10: E-0037 shows no speed-proportional lag). Deliverables D2 (board dynamic head-to-head), D3 (one principled idea).
Wanted: a mechanism for the measured failure, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, and a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h). Several candidates welcome.

Measured baseline record (E-0037 from E-0034 traces, F3 v10, LIBERO-Spatial tasks 0-9 x 10 inits, 60 s cap; measurement, not audited; experiments/E-0037/results/anatomy.md):
- Success at 60 s: ours 50/100, pi0.5 68/100, TurboVLA 62/100.
- The receptacle stops for good at the first lifted release (environment rule).
- Our failures: 38 of 49 make the first lifted release within 0.5 s after a receptacle reversal (pi0.5 18/32, TurboVLA 17/34). The object lands where released (<= 5 mm). First-release object-receptacle offset: median 0.095-0.159 m in failures vs 0.045-0.083 m in successes.
- No speed-proportional lag (slope -0.14 s, |r| <= 0.1); across-belt offset as large as along-belt.
- After the off-target release the receptacle is static for ~1000 steps; 48 of 49 failing episodes re-grasp but never place. Successes after an earlier release (recovery): ours 16/50, pi0.5 27/68, TurboVLA 13/62.
- Being tested: E-0035 (DAgger on pi0.5 labels at our own F2/F3 states, includes post-drop states). E-0036 (execute through predicted release) dropped: no effect (probe p1).

Area 1 — release decision at target-motion events. Frontier rows: event-triggered pi0.5 (arXiv:2609.22587: displaced plate 85% vs best fixed gap 60%), reactivity study (arXiv:2611.15491), VLALagBench schedule selection (arXiv:2611.03103), KPE-AC / GRACE-VLA / IGAC adaptive execution (arXiv:2612.10401, 2612.06802, 2612.16123). Open point: why a fast small head releases right after a reversal, and what makes the release decision robust to a sudden change in target motion.
Area 2 — recovery after an off-target drop (now a static re-grasp-and-place task from an unusual object pose). Frontier rows: on-policy distillation (FastOPD arXiv:2610.02832, multi-teacher velocity OPD arXiv:2610.21522), TILDE recovery states, CoTinyVLA, LIBERO-Plus / PRO robustness (Robot-init family hardest for small students). Open point: a small distilled head re-grasps but never places from post-drop states that pi0.5 recovers from more often; which property of the student (state coverage, single-frame ambiguity, task-phase confusion after a release) causes it.
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0525-G8b11/observations.md)) | [0 gaps](scouts/261213-0525-G8b11/codex.md) | [1 gaps](scouts/261213-0525-G8b11/claude.md) (bridge 1) | [codex](scouts/261213-0525-G8b11/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261213-0505-G8b10 (codex=literature claude=observations | areas: moving, dynamic, conveyor, latency, asynchronous, delay, chunk, world model, event, on-policy distillation
Request: R: G-8 (user 2026-12-13: "follow the process: bring the newest, best research relevant to us, and propose gaps and hypotheses from it"). Frontier refreshed 2026-12-13 (process/frontier.md, two blind readers merged). Batch 9 (release postponement) adopted nothing: do not re-propose release commitment / split-clock release (scouts/261213-0450-G7b9/dispositions.md). Deliverable components: D2 (dynamic head-to-head on the board), D3 (one principled idea), D1 (harder benchmark on the board).
Wanted: gaps that start from what the best current methods cannot do (their stated limits), each with a mechanism, a rival account with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, and a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h; board only for deployment quantities). Several candidates per area are welcome.

Area 1 — Goal C / D2, rows WM4VLA (arXiv:2612.17132), event-triggered pi0.5 (arXiv:2609.22587), ABPolicy / reactivity study (arXiv:2611.15491), LIBERO-Dynamic (arXiv:2610.24579), ForeTime-VLA, AHEAD.
Open point (from the rows): WM4VLA names "weak explicit velocity perception of independently moving objects from a single frame"; the reactivity study finds execution timing worth as much as training; no method reports dynamic success for a <=20M on-device policy.
Measured baseline record (ours, sim, E-0034 stage S, LIBERO-Spatial tasks 0-9 x 10 inits, 60 s cap, one env clock; HOLD, not audited): F3 v10 (receptacle 10 cm/s, random reversal) ours 50%, pi0.5 at 120.7 ms 68% (1.61 successes/min), throughput ratio ours/TurboVLA 0.83 [0.48, 1.49]; 34 of 54 of our F3 failures are in the place phase and run to the cap; F2 d8t (target teleported 8 cm) ratio 1.23 [0.82, 1.76]. E-0033: our successes finish < 14 s. E-0036 smoke: in a failing F3 cell both E8 and execute-through-release made 28-35 release attempts. Being tested (do not re-propose): E-0035 DAgger on pi0.5 labels at our F2/F3 states; E-0036 VREgo execute-through-release transfer. Damaged units: experiments/E-0034/results/per_unit.jsonl (F3 place-phase failures).

Area 2 — Goal C / T-3, rows LIBERO-Dynamic limitation ("does not yet cover deployment-time latency fluctuations"), VLALagBench (arXiv:2611.03103: schedule choice depends on task, speed and delay; predictor misses the fastest-target crossover), CauSyncVLA (arXiv:2611.25667), async energy (arXiv:2612.12567).
Open point: no method handles or measures variable deployment delay on a target board; attribution of board-vs-sim flips to observed latency variation is missing.
Measured baseline record (ours, board): E-0031 single-client chain one-step delay share 0.70 vs 0.93-0.98 with 8 parallel clients; Pi head 32 -> 27 ms between chains (cause unexplained); E-0025 (HOLD, audited): across three board repeats on frozen cells, Robot-init cells flipped 10-17% vs Language 3-10%; board - sim within +-6 pp on static tasks (CHARTER 3). Damaged units: experiments/E-0025/results, experiments/E-0031/report.md round 2.

Area 3 — Goal A2 / D1, rows FastOPD (arXiv:2610.02832), multi-teacher velocity OPD (arXiv:2610.21522), KPE-AC (arXiv:2612.10401), GRACE-VLA (arXiv:2612.06802).
Open point: no study separates how much closed-loop gain comes from student-visited-state correction, velocity supervision and execution timing at a <=20M board cost; whether a pi0.5-distilled student inherits robustness by perturbation family.
Measured baseline record (ours, sim, audited): E-0032 (HOLD) LIBERO-Plus LIBERO-10 105 cells: base 58.1%, pi0.5-label fine-tune 60.0%, + teacher recovery segments 58.1%; recovery replays 48 of 119 accepted; per-task R - C from -23 to +29 pp. E-0029 (PROMOTE, board): paraphrase-trained head 187/210 vs 172/210 on Plus Spatial; failures moved post-lift 33 -> 15, pre-lift 5 -> 8; Robot-init hardest family. Damaged units: experiments/E-0032/results/analysis, experiments/E-0029/results.
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0505-G8b10/observations.md)) | [0 gaps](scouts/261213-0505-G8b10/codex.md) | [1 gaps](scouts/261213-0505-G8b10/claude.md) (bridge 1) | [codex](scouts/261213-0505-G8b10/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261213-0450-G7b9 (claude=literature codex=observations | areas: moving, dynamic, delay, latency, asynchronous, chunk, on-policy distillation
Request: G-7 (user 2026-12-12: focus on hard tasks where the on-board policy's advantage matters) -> deliverable components D2 (board head-to-head on dynamic tasks vs TurboVLA / pi0.5 at deployment timing) and D3 (one principled idea, research track). New input since batch 8: E-0033 and E-0034 results (process/observations.md, 2026-12-13 lines) and E-0031 round 2 (fast board chain).
Frontier rows: Goal C row 2 (delay methods: A2C2 / VLASH / RTC, LIBERO-Dynamic arXiv:2610.24579) and row 3 (VLALagBench arXiv:2611.03103: +100 ms -> 71.5 -> 40.5 on a moving task); Goal A2 row 1 (on-policy distillation).
Open point: on moving-receptacle placing (F3) and mid-task target displacement (F2), what limits a 12M flow head that already decides every 50 ms, and what principled change lets a small on-board policy beat a slower but more accurate policy (TurboVLA 12-action chunks at 1.2 s; pi0.5 at 120.7 ms) on success and throughput under one environment clock.
Measured baseline record (our units, sim, E-0034 stage S, LIBERO-Spatial tasks 0-9 x 10 inits, 60 s cap, one env clock): F3 v10 (receptacle 10 cm/s, random reversal): ours 50%, throughput ratio ours/TurboVLA 0.83 [0.48, 1.49], pi0.5 68% (best, 1.61 successes/min); 34 of 54 of our F3 failures are in the place phase and run to the cap. F2 d8t (target teleported 8 cm at tick 26): ratio 1.23 [0.82, 1.76]. Results: experiments/E-0034/results/stageS.md, pi_rescore/throughput.md. E-0033: our successes all finish < 14 s; stop-and-think policies need 30-40 s. Being tested now (do not re-propose): E-0035, DAgger fine-tuning of the head on pi0.5 labels at its own F2/F3 states (known method, project track).
Deployment: Pi 5 CPU flow head (~27-32 ms) + Hailo-8L int8 encoder; async E8 loop at 50 ms; no off-board model at inference. Fast board chain 2.2-10.9 s/episode (E-0031). First test <= 12 GPU-h sim, readable within 4 h.
Wanted: a mechanism (why the head fails to place on a moving receptacle or re-approach after displacement) and a fix that removes that cause, with a rival account and a decisive cheap first test; not tuning, not more data of the same kind.
WARN: observations.md copied unordered (the PI did not prepare scouts/261213-0450-G7b9/observations.md)) | [1 gaps](scouts/261213-0450-G7b9/codex.md) | [1 gaps](scouts/261213-0450-G7b9/claude.md) (bridge 1) | [codex](scouts/261213-0450-G7b9/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261212-1930-G4b8 (codex=literature claude=observations | areas: LIBERO-10, long-horizon, moving, dynamic, perturbation, LIBERO-PRO, chunk
Request: R: G-4, batch 8 (user 2026-12-12; D-013..17; gs09 0-7 and Slurm 4 idle). Batches 1-7 adopted nothing (PROCESS "three dry batches": seats move to an authorized area not tried yet). Do not re-propose anything in scouts/261212-*/dispositions.md.
Area this batch (CHARTER 1.2, untried by batches 1-7): harder benchmarks — long-horizon LIBERO-10 and moving / perturbed-dynamics tasks — for the deployed policy (method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder, E-0029).
Working mode (D-017, user 12-12): simulation-primary. Decisive comparisons run in simulation with many clusters; the board confirms effects >= 15 pp or deployment quantities (latency, timing). Wanted effects are large: target gaps where the student trails pi0.5 by >= 15 pp, not +-5 pp tuning.
Known facts: student-vs-teacher name grounding gap +17 pp [+4,+33] on crossed Object cells (E-0021, audited); board LIBERO-10 paired contrasts between near-equal heads are 28-35% discordant with 10 task clusters (process/observations.md, G4b5 screen); board ~87 s/episode median; seeds now being keyed end to end (E-0031).
Wanted: principled methods with a mechanism (why the student fails on long horizons or moving targets, and why the fix removes that cause), beating the strongest eligible recipe at matched deployment cost (Pi 5 CPU head + Hailo-8L encoder, no off-board model at inference), first test on idle GPUs (<= 12 GPU-h).) | [0 gaps](scouts/261212-1930-G4b8/codex.md) | [0 gaps](scouts/261212-1930-G4b8/claude.md) | – | – | 0 |
| 261212-1745-G4b7 (claude=literature codex=observations | areas: paraphrase, language robustness, text encoder, LIBERO-Para
Request: R: G-4, batch 7 (user 2026-12-12; resume approved D-013..15; gs09 0-7 and Slurm 4 idle). Batches 1-6 adopted nothing (PROCESS "three dry batches": seats move to an authorized area not tried yet). Do not re-propose anything in scouts/261212-*/dispositions.md.
Area this batch (CHARTER 1.2, untried by batches 1-6): T-2 language robustness WITHOUT an off-board language model, building on the method in use.
Baseline record (measured, audited): E-0029 PROMOTE 12-12: paraphrase-trained head t2_ours_para_t on the Pi board 187/210 LIBERO-Plus Spatial cells vs BCall 172/210 (+7.14 [+2.86,+11.90]); Language family 29/30 vs 22/30 (contemporaneous g378: 29 vs 23); cost: same 12M head, same 9.5M int8 encoder, p95 decision latency 88 vs 123 ms; residual damage: board sentence embeddings are computed off-board (a new instruction needs the text encoder, docs/PI_RESULTS.md Q-Pi28), LIBERO-Plus Language on Goal/LIBERO-10 rewordings 65.0 board vs pi0.5 90.0 (Q-Pi28), LIBERO-Para object-synonym failures are the largest published loss (frontier B row 1), and the paraphrase head's gain is resolved only on Spatial Language.
Feasibility fact (scouts/261212-1440-G4b5/screen_k1/result.md, scouts/261212-1535-G4b6/screen_k1/result.md): board contrasts between near-equal heads cannot resolve +-7 pp in 12 board-h; a decisive small-effect comparison runs in simulation with many clusters (LIBERO-Plus / Para variants), the board confirms effects >= 15 pp or deployment quantities (Q-005 default).
Wanted: principled methods with a mechanism that beat the strongest eligible recipe at matched cost (on-board text path, no LM at inference), first test on idle GPUs (<=12 GPU-h).
WARN: only 6 papers in the slice (< 10): consider a literature reader first) | [0 gaps](scouts/261212-1745-G4b7/codex.md) | [1 gaps](scouts/261212-1745-G4b7/claude.md) (bridge 1) | [codex](scouts/261212-1745-G4b7/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261212-1535-G4b6 (codex=literature claude=observations | areas: grounding, LIBERO-PRO, board timing, distill
Request: R: G-4, batch 6 (user 2026-12-12 gap analysis; resume approved D-013..15; gs09 0-7 and Slurm 4 idle). Batches 1-5 adopted nothing; do not re-propose: stage-cue vs DAgger; grasp tied to training slot; Robot-init controller feasibility; board-distribution delay training; filtered teacher counterfactuals (ECT replay dominates); PAD vs velocity OPD vs BC recipe contests on board L10 (precision-infeasible); Robot-init onset/boundary label allocation (RoG-DAgger transplant).
Binding feasibility fact (read-only screen 12-12, scouts/261212-1440-G4b5/screen_k1/result.md): on the board, near-equal heads differ on 28-35% of paired cells, ~87 s/episode, ~10 task clusters per suite: a +-7 pp task-clustered interval is unreachable within 12 board-h. PI default (Q-005): the decisive comparison of a small-effect recipe runs in simulation with many clusters (e.g. LIBERO-Plus variants, PRO cells); the board confirms only effects >= 15 pp or measures deployment quantities (timing, energy, board-sim gap) that simulation cannot.
Rows: A (harder benchmarks on the board: LIBERO-PRO / Plus, Robot-init), B (instruction grounding without an LM at inference: crossed positions, object synonyms), C (board-vs-sim gap, timing), D (distillation into a <=20M int8-NPU student).
Audited inputs (2026-12-12): E-0029 PROMOTE (paraphrase head 187/210 vs 172/210; only Language resolved; post-lift failures 33->15, pre-lift 5->8; p95 latency 88 vs 123 ms); E-0021 PROMOTE (pi0.5 beats BCall on crossed-Object named first lift +17 pp: student-side grounding gap); E-0027 HOLD (pi0.5 solves 5/8 of BCall's board Robot-init failures from reset); E-0020 HOLD (name influence decays after motion starts); E-0024 HOLD (sim Robot-init pose penalty 0.00).
Wanted: principled methods with a mechanism and a large expected effect or a deployment quantity only the board can measure; first test on idle GPUs (<=12 GPU-h).) | [0 gaps](scouts/261212-1535-G4b6/codex.md) | [1 gaps](scouts/261212-1535-G4b6/claude.md) (bridge 1) | [claude](scouts/261212-1535-G4b6/gate_claude.md): 0 / 0 / 0 / 1<br>[codex](scouts/261212-1535-G4b6/gate_codex.md): 0 / 0 / 0 / 0 | claude: incremental 1; codex: ; split 0 | 0 |
| 261212-1440-G4b5 | – | – | [codex](scouts/261212-1440-G4b5/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261212-1320-G4b4 (claude=literature codex=observations | areas: distill, on-policy, LIBERO-PRO, Robot-init
Request: R: G-4, batch 4 (user 2026-12-12 gap analysis; resume approved D-013..15; gs09 0-7 and Slurm 4 idle, waiting for gated work). Batches 1-3 adopted nothing; do not re-propose: batch 1 K1 stage-cue vs DAgger, K2 grasp tied to training slot; batch 2 Robot-init controller feasibility; batch 3 K1 board-distribution delay training (rejected: a generic overrun-trained checkpoint can tie it), K2 filtered teacher counterfactuals (ECT transformed replay dominates).
Rows (rotated toward the distillation row and harder benchmarks, which batches 1-3 left uncovered):
- D · Distillation row (process/frontier.md section 2: FastOPD / MT-OPD on-policy distillation with teacher velocity; VLA-AD; teacher-rollout BC) · open: whether a distilled <=20M student inherits the teacher's per-family Plus / PRO robustness profile; distillation that targets an int8 NPU encoder.
- H · Harder benchmarks (LIBERO-PRO; RageVLA PRO 0.72 at 0.21B; Ash-Libero 58.1 on Jetson) · open: no LIBERO-PRO / Plus success measured on a CPU/NPU board with energy; PRO Position+Task cells near zero for pi0.5.
Audited inputs (2026-12-12):
1. E-0029 PROMOTE: paraphrase-trained head (method in use) on board 187/210 vs BCall 172/210 (+7.14 [+2.86,+11.90]); only Language resolved; failures moved from post-lift (33->15) to pre-lift (5->8); Robot-init hardest for both heads (21 vs 20 /30).
2. E-0027 HOLD: pi0.5 solves 5 of BCall's 8 board Robot-init failures (student-side distillation gap on those scenes), shares 3; teacher nominal failure 39% [14,58].
3. E-0021 PROMOTE: pi0.5 beats BCall on crossed-Object named first lift +17 pp [+4,+33]; student-side grounding gap.
4. E-0020 HOLD: name influence on the student's command decays after motion starts; the expert reference also fails on moving states.
Wanted: principled methods (not heuristics) with a mechanism, testable first on the idle GPUs (training / sim screen, <=12 GPU-h per question), board as the decisive step; beat the strongest eligible recipe at matched cost.) | [0 gaps](scouts/261212-1320-G4b4/codex.md) | [1 gaps](scouts/261212-1320-G4b4/claude.md) (bridge 1) | [codex](scouts/261212-1320-G4b4/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261212-1210-G4b3 (codex=literature claude=observations | areas: instruction grounding, distill, Robot-init, delay
Request: R: G-4, batch 3 (user 2026-12-12 gap analysis; resume approved D-013..15; idle GPUs: gs09 0-7 and Slurm 4 wait for gated work). Batches 1-2 adopted nothing (see scouts/261212-0410-G4/dispositions.md and scouts/261212-0600-G4b2/dispositions.md; do not re-propose K1/K2 of batch 1 or the Robot-init controller-feasibility K1 of batch 2).
Rows:
- B · Goal B, rows 1-3 (LIBERO-Para arXiv:2603.28301; RageVLA pose shuffle; Anchor-Align) · open: object-name and crossed-position grounding in a <=0.3B on-device policy without an LM at inference.
- C · Goal C, rows 1-2 (our board-sim per-cell flips; A2C2 / LIBERO-Dynamic) · open: paired sim-vs-hardware gap under real, jittered delay.
- A (Robot-init only) · our board Robot-init is the hardest family for every head.
New audited inputs since batch 2 (all 2026-12-12; numbers from the reports):
1. E-0029 PROMOTE: paraphrase-trained head on board 187/210 vs BCall 172/210 (+7.14 [+2.86,+11.90]); only Language resolved (+7 cells); post-lift failures 33->15 but pre-lift 5->8; p95 latency 88 vs 123 ms. This head is now the method in use and the baseline to beat.
2. E-0021 PROMOTE: on crossed Object layouts pi0.5 beats BCall in named first lift +17 pp [+4,+33] and placement +10 [+2,+19]; TurboVLA does not (-5). Name grounding is a student-side distillation gap, not inherited from the teacher. Method idea on file: C-0026 (process/methods.md) distill the teacher's crossed-layout behaviour.
3. E-0027 HOLD: on Robot-init, pi0.5 solves 5 of BCall's 8 board failures (312, 407, 411, 417, 556) and shares 3; teacher nominal failure 39% [14,58].
4. E-0020 HOLD: the student's name-switch score falls from reset (.75/.70) to the first moving replan (.285/.155) and the last pre-close decision (.105/.03), concentrated in a few tasks; the expert reference also fails to switch on those moving states.
5. E-0024 HOLD: sim Robot-init pose penalty 0.00 pp [-10.26,+8.70]; shared difficulty in the top-drawer task.
Wanted: principled (not heuristic) methods that move a thesis on the board, testable first on the idle GPUs (training / sim screen), with the board as the decisive step.) | [0 gaps](scouts/261212-1210-G4b3/codex.md) | [2 gaps](scouts/261212-1210-G4b3/claude.md) (bridge 2) | [codex](scouts/261212-1210-G4b3/gate_codex.md): 0 / 0 / 0 / 0 | codex:  | 0 |
| 261212-0600-G4b2 (claude=literature codex=observations | areas: LIBERO-Plus, LIBERO-PRO, robust, init, synonym, ground, paraphrase, delay, latency, jitter, edge
Request: R: G-4, batch 2 (user 2026-12-12 gap analysis; resume approved D-013). Batch 1 (scouts/261212-0410-G4) adopted nothing: K1 stage-cue vs DAgger and K2 grasp tied to the training slot were rejected after two repairs (see its dispositions.md; do not re-propose them). This batch covers the rows batch 1 left uncovered:
- A · Goal A, rows 1-2 (our BCall; RageVLA arXiv:2611.23517) · open: no LIBERO-Plus / PRO success measured on CPU / NPU boards; Robot-initial-state robustness <= ~62 for every model, perturbed training included.
- B · Goal B, rows 1-3 (LIBERO-Para arXiv:2603.28301; RageVLA pose shuffle; Anchor-Align) · open: object-synonym and counterfactual / crossed-position grounding in a <=0.3B on-device policy without an LM at inference.
- C · Goal C, rows 1-2 (our board-sim per-cell flips; A2C2 / LIBERO-Dynamic) · open: paired sim-vs-hardware gap under real, variable (jittered) delay; delay methods assume a fixed integer delay.
New inputs since batch 1: (1) Codex scout lead from batch 1: fork after a verified pickup and add delay only during transport (a phase-conditioned delay probe). (2) The measurable share of LIBERO-10 failures that occur after a satisfied sub-goal predicate is an open measurement, not a result.) | [0 gaps](scouts/261212-0600-G4b2/codex.md) | [1 gaps](scouts/261212-0600-G4b2/claude.md) (lit-lit 1) | – | – | 0 |
| 261212-0410-G4 (codex=literature claude=observations | areas: LIBERO-Plus, LIBERO-PRO, distill, paraphrase, ground, latency, delay, edge, Pi 5, chunk, robust
Request: R: G-4 (user 2026-12-12: find the gaps from the project and the latest work, with Codex, and propose what to do). Areas from process/frontier.md open points:
- A1 · Goal A, row 1-2 (our BCall; RageVLA arXiv:2611.23517) · open: no LIBERO-Plus / PRO success measured on CPU / NPU boards; Robot-initial-state robustness ≤ ~62 for every model, perturbed training included.
- A2 · Goal A2, row 1 (FastOPD arXiv:2610.02832 / velocity OPD arXiv:2610.21522) · open: on-policy correction on the student's own robot states for a ≤20M int8-NPU student; whether a distilled student inherits the teacher's per-family robustness.
- B · Goal B, rows 1-3 (LIBERO-Para arXiv:2603.28301; RageVLA pose shuffle; Anchor-Align) · open: object-synonym and counterfactual / crossed-position grounding in a ≤0.3B on-device policy without an LM at inference.
- C · Goal C, rows 1-2 (our board−sim per-cell flips; A2C2 / LIBERO-Dynamic) · open: paired sim-vs-hardware gap under real, variable (jittered) delay; delay methods assume a fixed integer delay.) | [0 gaps](scouts/261212-0410-G4/codex.md) | [2 gaps](scouts/261212-0410-G4/claude.md) (bridge 2) | [claude](scouts/261212-0410-G4/gate_claude.md): 0 / 0 / 0 / 1<br>[codex](scouts/261212-0410-G4/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1; codex: ; split 0 | 0 |

Last 30 batches: 18 gate verdicts, 0 PASS, 1 candidates the two gates split on, 0 adopted.

## All experiments

| ID | Title | Outcome | Verdict | Audit | GPU-h |
|---|---|---|---|---|---|
| [E-0059](experiments/E-0059/) | Fresh paired LIBERO-Plus Spatial comparison on Raspberry Pi 5 + Hailo-8L | – | – | – | 10.80 |
| [E-0058](experiments/E-0058/) |  | – | – | – | 3.57 |
| [E-0057](experiments/E-0057/) | E-0057 — Paired-view and incumbent LIBERO-10 checkpoints at board-measured delay | – | – | – | 2.53 |
| [E-0056](experiments/E-0056/) | E-0046 — Does preserving the arm–gripper joint distribution matter for closed-l… | infeasible | – | – | 6.25 |
| [E-0055](experiments/E-0055/) | Preregistration — E-0045: feasibility of the arm-gripper dependence contrast (C… | done | – | – | 1.69 |
| [E-0054](experiments/E-0054/) | Preregistration — E-0044: feasibility of the completed-placement appearance con… | done | – | – | 2.24 |
| [E-0053](experiments/E-0053/) | Preregistration — E-0043: is the image of the turned receptacle necessary for N… | abandoned | – | – | 0.00 |
| [E-0052](experiments/E-0052/) | Preregistration — E-0042: feasibility of the controlled post-reversal imagery c… | done | – | – | 0.08 |
| [E-0051](experiments/E-0051/) | Preregistration — E-0041: does pi0.5 taking over after N's first missed release… | kill | hold | pass (kill) | 3.51 |
| [E-0050](experiments/E-0050/) | Preregistration — E-0040: feasibility of the post-miss teacher-takeover contras… | done | – | – | 2.40 |
| [E-0049](experiments/E-0049/) | Preregistration — E-0039: does the int8 Hailo encoder redistribute which scenes… | kill | none | pass (kill) | 4.21 |
| [E-0048](experiments/E-0048/) | Preregistration — E-0038: feasibility of the scene-level HEF-vs-float effect te… | done | – | – | 0.91 |
| [E-0043](experiments/E-0043/) | E-0043 — Our on-board head against TurboVLA at Pi timing, placing on a plate th… | hold | hold | pass (hold) | 6.93 |
| [E-0042](experiments/E-0042/) | E-0042 — Why does the LIBERO-10 head place and grasp off target when the scene … | hold | – | ? | 10.04 |
| [E-0041](experiments/E-0041/) | E-0041 — A moving-target task whose motion continues until the success check (f… | done | – | – | 1.07 |
| [E-0040](experiments/E-0040/) | E-0040 — Moving targets with the real Pi 5 + Hailo-8L in the loop: does the sim… | promote | – | ? | 1.51 |
| [E-0039](experiments/E-0039/) | E-0039 — Does the decision pause itself cost grasps on a moving target? Timing … | kill | – | ? | 4.68 |
| [E-0038](experiments/E-0038/) | E-0038 — Continuous-motion dynamic benchmark: on-board head vs TurboVLA and pi0… | hold | hold | ? | 2.88 |
| [E-0037](experiments/E-0037/) | E-0037 — Anatomy of F3 place failures (measurement, no verdict) | done | – | – | 0.00 |
| [E-0036](experiments/E-0036/) | E-0036 — Execute through a predicted release on moving-receptacle placing (VREg… | abandoned | – | – | 0.06 |
| [E-0035](experiments/E-0035/) | E-0035 — Teach the on-board head dynamic placement: pi0.5 labels on moving-rece… | abandoned | none | pass (hold) | 7.90 |
| [E-0034](experiments/E-0034/) | E-0034 — Deadline matchup on dynamic tasks: our on-board head vs TurboVLA and p… | hold | – | – | 2.95 |
| [E-0033](experiments/E-0033/) | E-0033 — Which hard tasks make on-board speed count? (dynamic-task screen; proj… | hold | – | – | 3.28 |
| [E-0032](experiments/E-0032/) | E-0032 — LIBERO-10: on-policy distillation with teacher recovery for the 12M Pi… | hold | none | pass (hold) | 31.67 |
| [E-0031](experiments/E-0031/) | E-0031 — Board throughput and seed determinism (infrastructure; user directives… | done | – | – | 0.00 |
| [E-0030](experiments/E-0030/) | Preregistration — Blinded human text-only command recovery | – | – | – | 0.00 |
| [E-0029](experiments/E-0029/) | Preregistration — E-0029: does the paraphrase-trained head (E-0019) keep its ga… | promote | – | pass (promote) | 0.01 |
| [E-0028](experiments/E-0028/) | Preregistration — E-0046: Open-loop first-chunk command comparison on matched R… | abandoned | – | – | 0.00 |
| [E-0027](experiments/E-0027/) | Preregistration — E-0045: Teacher behavioral overlap and nominal-start paired r… | hold | – | pass (hold) | 5.47 |
| [E-0026](experiments/E-0026/) | Preregistration — Image-assisted reader panel on ambiguous subset (E-0026) | – | – | – | 0.00 |
| [E-0025](experiments/E-0025/) | Preregistration — Repeat Robot-init and Language on the Pi | hold | none | pass (hold) | 0.00 |
| [E-0024](experiments/E-0024/) | Preregistration — Paired nominal and perturbed starts | hold | none | pass (hold) | 6.73 |
| [E-0023](experiments/E-0023/) | Preregistration — Reconstruct historical selector scores | – | – | ? | 0.00 |
| [E-0022](experiments/E-0022/) | Preregistration — Does student steering weaken away from expert examples? | – | – | ? | 0.00 |
| [E-0021](experiments/E-0021/) | Preregistration — Which policies lift and place the named object? | promote | – | pass (promote) | 2.27 |
| [E-0020](experiments/E-0020/) | Preregistration — Does the object name steer the first moving command? | hold | none | pass (hold) | 0.00 |
| [E-0019](experiments/E-0019/) | Preregistration — E-0019: policy-side paraphrase training on Spatial (Codex rou… | – | – | – | 3.06 |
| [E-0018](experiments/E-0018/) | Preregistration — E-0018: which off-board instruction canonicalizer is accurate… | – | – | – | 0.02 |
| [E-0017](experiments/E-0017/) | Preregistration — E-0017: does a canonical / retrieved instruction rescue the b… | – | – | – | 1.51 |
| [E-0016](experiments/E-0016/) | Preregistration — E-0016: crossed-bowl Spatial training (relational target deco… | – | – | – | 1.54 |
| [E-0015](experiments/E-0015/) | Preregistration — E-0015: does π0.5 follow counterfactual relational instructio… | – | – | – | 1.51 |
| [E-0014](experiments/E-0014/) | Preregistration — E-0014: auxiliary privileged named-target prediction (LUPI-st… | – | – | – | 2.81 |
| [E-0013](experiments/E-0013/) | Preregistration — E-0013: matched-frame Hailo-8L replay of E-0010's reset decis… | – | – | – | 6.92 |
| [E-0012](experiments/E-0012/) | Preregistration — E-0012: zero-fit invalidator of C-0019 (privileged factorized… | – | – | – | 0.84 |
| [E-0011](experiments/E-0011/) | Preregistration — E-0011 (P-REDIRECT): do later replans read the instruction? | – | – | – | 1.01 |
| [E-0010](experiments/E-0010/) | Preregistration — E-0010: P-MIX with episode-correct history (--hist_fix 1) | – | – | – | 0.00 |
| [E-0009](experiments/E-0009/) | Preregistration — E-0009: does the DAgger history-boundary bug change the P-DOS… | – | – | ? | 0.04 |
| [E-0008](experiments/E-0008/) | Preregistration — E-0008: P-REACH: zero-rollout early-plan identity probe | – | – | pass | 0.00 |
| [E-0007](experiments/E-0007/) | Preregistration — E-0007: P-CONF-2: expert-only fine-tuning at exact rho (close… | – | – | pass | 0.00 |
| [E-0006](experiments/E-0006/) | Preregistration — E-0006: Q-Pi40: BC-adapted TurboVLA on the Pi CPU vs board BC… | – | – | – | 0.00 |
| [E-0005](experiments/E-0005/) | Preregistration — E-0005: P-PHASE: phase-partitioned sources (plan + closed loo… | – | – | ? | 0.00 |
| [E-0004](experiments/E-0004/) | Preregistration — E-0004: P-MIX: BCall mixture + 25% factorial expert stream (p… | – | – | pass | 0.00 |
| [E-0003](experiments/E-0003/) | Preregistration — E-0003: P-DOSE: decorrelation x decision-frame dose, 3 seeds … | – | – | pass | 0.00 |
| [E-0002](experiments/E-0002/) | Preregistration — E-0002: P-NCON: within-scene name pairs vs one-name-per-scene… | – | – | pass | 0.00 |
| [E-0001](experiments/E-0001/) | Preregistration — E-0001: Q-Pi39: board BCall Spatial on 210 fresh LIBERO-Plus … | – | – | pass | 0.00 |

## Graveyard (newest first)

- G-0015 E-0039: the 1.2 s stop-and-think pause is what makes policies miss the first grasp of a moving targ… — removing the pause did not restore first grasps in either policy (OURS -13.3 pp [-24.0,-2.7], TV -6.0 [-16.0,+3.3]; nee…
- G-0018 E-0051 unconditional pi0.5 takeover after N's first missed lifted release on F3 v10 — +3.0 pp [-2.0, +8.5] < +10 on 200 cells (121 eligible); teacher-only 18 vs N-only 12; task 6 carries 4 of 6 net; both a…
- G-0017 E-0049 int8 Hailo HEF vs float encoder scene-level redistribution (centered cross-pair variance V) — V_hat -0.014, stratified 95% [-0.033, +0.00002] < 0.04; 3/210 scenes with both pairs nonzero, all opposite sign; zero s…
- G-0014 E-0014 auxiliary privileged named-target position loss on the shared hidden state (LUPI-style) — D_0 = +0.02 [-0.03, +0.08] closed-loop switch increment; readout name-dependent but behaviour unchanged; same motor los…
- G-0013 Pi <-> server hybrid execution — closed by the PI
- G-0012 P-SEL / P-ID: identity selection / identity given location at 7x7 — sim gate failed / nothing usable at 7x7
- G-0011 P-DEST-FF: destination feed-forward — prerequisite failed (leave-task-out R^2 < 0)
- G-0010 P-REF: style-matched privileged expert as reference teacher — failed named-B fidelity (16/50 no-lift)
- G-0009 P-TANGENT-R: tangent-response probe — student response power 4-7.5% of pi0.5
- G-0008 P-DID / P-DID-CARRY / P-DID-LONG: destination-intervention probes — not supported / non-informative
- G-0007 P-JAC: int8 Jacobian gate — failed; DiD -13 [-28, +1]
- G-0006 P-CAMF: known-yaw camera-frame gauge — rejected in sim
- G-0005 P-CONF-2: expert-only fine-tuning of BCall at exact rho — motor competence collapsed (nominal 0.32 / 0.16 vs 1.00)
- G-0004 P-USE: instruction-directed use of exchanged candidate features (HEF) — board qualification failed (lower bounds 0.57 / 0.61 < 0.75): non-informative
- G-0003 P-DCAD: delay-compensated labels (pi0.5 at o_{t+2}) — no advance: Delta_2 = -4 [-14, +5] at ~13% dose; belt moves 1 cm in 2 steps vs 5.7 cm close error; failures post-pickup
- G-0002 P-DEADLINE: per-decision solver depth by deadline value — stage A: crossings come from unpredictable CPU head-time jitter (lag-1 autocorrelation -0.01); nothing to condition on
- G-0001 P-NFE / Q-1STEP: adaptive or 1-step flow solving for speed — board stage 1: NFE1 - NFE4 -8.6 [-18.1, +1.0] on LIBERO-10 (keep NFE4); adaptive NFE withdrawn
