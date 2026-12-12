No gaps were adopted, because this stage only proposes. I'm committing three. All three take their starting point from the observations file. None has been run or checked by the gate.

```first_pass
first_pass:
- {question: "When a student is distilled only from teacher rollouts on standard layouts, is it unable in principle to pick up the teacher's use of object names? On those layouts each name always sits in the same slot, so the teacher's actions can be predicted from slot position alone. Or does the student fail because a 12M head on an int8 encoder cannot hold the name-to-object link?",
   source: "E-0021 (audited, PROMOTE). On crossed Object layouts, named first lift: pi0.5 22/100, BCall 5/100 (all in one task). Usual-slot first lifts: pi0.5 55/100, TurboVLA 90/100. E-0004/E-0010: the first window points at the named object in 32-82% of cases, but named lifts are far lower, and 0/162 slotward starts recover. Frontier A2 open point: does a distilled ≤20M student inherit the teacher's robustness profile per family? Goal B row 3: where noun-to-object binding comes from has not been isolated.",
   rival: "The strongest published account is capacity / lexical coverage: a small or frozen text encoder plus a small head cannot bind names to objects (Goal B rival; LIBERO-Para arXiv:2603.28301 finds object synonyms cost 19.8-51 pp even at 0.6B). It predicts that teacher labels on layouts where name and slot are decorrelated leave named lifts near 5/100, and that a probe on student features cannot decode where the named object is. The identifiability account (consistent with arXiv:2602.24143 'Robust Skills, Brittle Grounding', which shows skills generalize while grounding stays brittle) makes two predictions. Named lifts rise in proportion to the share of decorrelated teacher-labelled states, with the teacher's own 22/100 as the ceiling. They rise on held-out object pairings too, not only on pairings seen in training. A third reading, memorization of pairings, predicts gains on seen pairings only.",
   test: "GPU screen, under 12 GPU-h. Train the same 12M head on equal-size teacher-rollout sets: (a) standard layouts only (BCall-like); (b) half the episodes from crossed layouts that use only pairings in a training split. Evaluate on crossed LIBERO-Object pairings that are never used in training, 100 episodes per arm, scoring named first lift and placement with paired cluster bootstrap. Score (b) against the strongest recipe, the paraphrase-trained head (E-0029, the current method in use), with on-board cost matched and the board as the decisive step. Outcomes: rise on held-out pairs means identifiability, so C-0026-style decorrelated distillation is the route, capped by the teacher. Rise on seen pairs only means memorization, so the route is not distillation. No rise means capacity, so the route is the encoder or text path. The cap at the teacher's 22/100 is a separate point: if (b) reaches it, the teacher becomes the next limit for name grounding."}
- {question: "Our board head's deadline crossings are independent from one decision to the next, so the real delay varies randomly per chunk. Is the post-pickup loss on the moving belt caused by a stale observation (mean delay), by discontinuities at chunk boundaries, or by delay variance? Each cause calls for a different method: A2C2/VLASH, RTC, or one aware of variance.",
   source: "Observations: 'two-step delay costs post-pickup success unexplained by latency alone'. G-0002: lag-1 autocorrelation of head time is −0.01. The A2C2/VLASH/RTC comparison (arXiv:2605.08168) says 'treats d as a fixed integer' and leaves jitter as a limitation. VLASH's training delay range trades low-delay against high-delay accuracy (about 10 pts on Kinetix).",
   rival: "Under the published account (arXiv:2605.08168, LIBERO-Dynamic arXiv:2610.24579), the cost comes from the stale observation and grows with mean delay × target speed. So it should vanish at zero belt speed, and A2C2/VLASH should recover it. The chunk-boundary account predicts the cost stays at zero belt speed, grows with the action delta at switches while an object is held, and is removed by RTC inpainting. The variance account predicts that at equal mean delay, i.i.d. {1,3} costs more than a fixed 2. It also predicts that every method trained on a fixed d or a uniform d loses there, and that a policy conditioned on the realized delay does not.",
   test: "Sim screen on the moving-belt task with our head. Use a 2×3 design: belt speed (0 vs deployed) × delay process (fixed 2, i.i.d. {1,3} with the same mean, the board's measured head-time distribution replayed). Run naive async, RTC, A2C2 and VLASH at matched FLOPs and latency. Endpoint: post-pickup success, plus action delta at chunk switches. The method that wins under the replayed board distribution goes to the board against the deployed head. This is the first test of jittered delay; it answers the open Goal C row."}
- {question: "In closing the student's Robot-init deficit, does on-policy distillation work because the teacher labels the student's own robot states (DAgger), or because it matches velocities along the student's denoising path? FastOPD and MT-OPD use the latter, and it is 'on-policy' only in denoising.",
   source: "E-0027 (HOLD): pi0.5 solves 5 of BCall's 8 board Robot-init failures (312, 407, 411, 417, 556). E-0024 (audited): sim pose penalty is 0.00 pp [−10.26, +8.70], with shared difficulty in the top-drawer task, so the loss depends on the scene rather than on pose alone. Frontier A2: the rival account is 'on-policy correction on the student's own robot states explains the gains, not velocity matching'. FastOPD's 'on-policy = denoising state'.",
   rival: "The FastOPD / MT-OPD (arXiv:2610.02832, 2610.21522) account says velocity supervision along the student's flow path is the active ingredient. It predicts gains even when robot states come from teacher rollouts. The DAgger account (FA-OPD arXiv:2605.27095 uses action labels at states the student visits) predicts that gains appear only when labels sit at robot states the student visits, and that they concentrate on the cells the student alone fails.",
   test: "Fix the number of teacher queries. Arm (i): extra teacher-rollout BC (off-policy). Arm (ii): teacher action-chunk labels at student-visited states from Robot-init starts. Arm (iii): velocity-path OPD on teacher-rollout robot states. Endpoint: sim Robot-init success, paired on the 210-cell Spatial set and split into failures only the student has vs failures it shares with the teacher. Board run for the winner against the paraphrase head at equal latency. Outcomes: (ii) > (iii) ≈ (i) means robot-state correction is the mechanism. (iii) > (ii) means velocity matching. No difference means the remaining loss is shared scene difficulty, so distillation cannot close it."}
```

```searches
searches:
- {query: "on-policy distillation VLA student robot states DAgger teacher labels vs velocity matching flow policy 2026", where: "web/arXiv", hits: ["arXiv:2603.26666 VLA-OPD", "arXiv:2610.21522 Multi-Teacher On-Policy Distillation for Flow-Based VLA", "arXiv:2611.12286 VLA-MOPD", "arXiv:2605.27095 FA-OPD", "arXiv:2610.02832 FastOPD", "arXiv:2610.33650 TAD"], open: "no comparison of robot-state on-policy labels vs denoising-path velocity at matched teacher queries; no robustness benchmark"}
- {query: "action chunking variable stochastic inference delay jitter real-time chunking training-time delay distribution 2026", where: "web/arXiv", hits: ["arXiv:2506.07339 Real-Time Execution of Action Chunking Flow Policies", "arXiv:2605.25537 Soft RTC", "arXiv:2605.08168 A2C2/VLASH/RTC comparison"], open: "no method trained or evaluated under jittered / variable delay"}
- {query: "VLA position shortcut object identity swapped layout language grounding distillation small policy counterfactual data 2026", where: "web/arXiv", hits: ["arXiv:2602.24143 Robust Skills, Brittle Grounding", "arXiv:2602.17659 When Vision Overrides Language", "arXiv:2604.18000 BeTTER", "arXiv:2605.30117 VLA-Trace"], open: "no test of whether distillation transfers name grounding; held-out pairing test missing"}
- {query: "LIBERO-Plus robot initial state perturbation failure cause small VLA proprioception overfitting 2026", where: "web/arXiv", hits: ["arXiv:2510.13626 LIBERO-Plus", "arXiv:2604.24921 Libra-VLA", "arXiv:2611.01011 Leap-VLA"], open: "the cause of Robot-init failure (pose vs scene) is asserted, not tested"}
- {query: "VLA intends correct object but grasps wrong one: intention vs execution gap 2026", where: "web/arXiv/ACL", hits: ["arXiv:2606.02277 RoboSemanticBench", "arXiv:2607.02466 Learning to Move Before Learning to Do", "arXiv:2610.17746 Human–VLA Communication Gap", "arXiv:2506.09930 From Intention to Execution"], open: "why an aim in the first window that names the right object fails to become a named lift; nothing on ≤0.3B policies"}
refs:
- {id: "arXiv:2602.24143", title: "Robust Skills, Brittle Grounding: Diagnosing Restricted Generalization in ...", url: "https://arxiv.org/abs/2602.24143", checked: "2026-12-12"}
- {id: "arXiv:2605.08168", title: "(comparison of IT-RTC, TT-RTC, VLASH, A2C2 under inference delay)", url: "https://arxiv.org/html/2605.08168", checked: "2026-12-12"}
- {id: "arXiv:2605.25537", title: "Soft RTC", url: "https://arxiv.org/abs/2605.25537", checked: "2026-12-12"}
- {id: "arXiv:2605.27095", title: "FA-OPD", url: "https://arxiv.org/html/2605.27095v1", checked: "2026-12-12"}
- {id: "arXiv:2611.12286", title: "VLA-MOPD: On-Policy Distillation for Multi-Task VLA Policy Consolidation", url: "https://arxiv.org/pdf/2611.12286", checked: "2026-12-12"}
- {id: "arXiv:2610.33650", title: "TAD: Distilling Vision-Language-Action Policies from Teacher Trajectories Alone", url: "https://arxiv.org/pdf/2610.33650", checked: "2026-12-12"}
- {id: "arXiv:2606.02277", title: "RoboSemanticBench", url: "https://arxiv.org/html/2606.02277", checked: "2026-12-12"}
- {id: "arXiv:2607.02466", title: "Learning to Move Before Learning to Do: Task-Agnostic pretraining for VLAs", url: "https://arxiv.org/pdf/2607.02466", checked: "2026-12-12"}
papers:
- {id: "arXiv:2602.24143", title: "Robust Skills, Brittle Grounding", result: "SmolVLA and π0.5: primitive execution stays reliable while instruction-conditioned success collapses on held-out object-location pairings (numbers not in abstract)", assumption: "object-location correlation in training data drives apparent grounding", endpoint: "multi-object picking success, decomposed into primitive vs instruction-conditioned", open: "mechanism untested; no distillation; no small policy", contradicts: ""}
- {id: "arXiv:2605.08168", title: "Comparison of IT-RTC / TT-RTC / VLASH / A2C2", result: "LIBERO SmolVLA d=20: A2C2 ~58, VLASH dmax16 ~56, TT-RTC ~25-33, IT-RTC ~20, naive ~10-12; VLASH with a wide dmax costs ~10 pts at low delay on Kinetix", assumption: "fixed integer delay; VLASH given ground-truth future state on LIBERO", endpoint: "sim success vs delay d", open: "jitter / variable delay, physical robots", contradicts: ""}
- {id: "arXiv:2606.02277", title: "RoboSemanticBench", result: "policies grasp some candidate but the correct one at near-random rates once grasp success is controlled for", assumption: "", endpoint: "correct-object grasp vs any grasp", open: "cause; small policies", contradicts: ""}
- {id: "arXiv:2605.27095", title: "FA-OPD", result: "flow teacher → Gaussian MLP student via RL reward + DAgger-like MSE at student states (numbers not read)", assumption: "", endpoint: "", open: "no comparison against velocity-path OPD", contradicts: "arXiv:2610.02832 (on-policy meaning)"}
```

**leads:** none outside these four areas.

On the first gap: since the teacher itself makes only 22/100 named lifts on crossed layouts and picks the usual slot 55/100, distilling its crossed-layout behaviour (C-0026) can't get past that rate. The gap's 2×2 test tells us whether that route is worth taking at all.

Sources:
- [arXiv:2603.26666](https://arxiv.org/html/2603.26666)
- [arXiv:2610.21522](https://arxiv.org/pdf/2610.21522)
- [arXiv:2611.12286](https://arxiv.org/pdf/2611.12286)
- [arXiv:2605.27095](https://arxiv.org/html/2605.27095v1)
- [arXiv:2610.02832](https://arxiv.org/pdf/2610.02832)
- [arXiv:2610.33650](https://arxiv.org/pdf/2610.33650)
- [arXiv:2506.07339](https://arxiv.org/abs/2506.07339)
- [arXiv:2605.25537](https://arxiv.org/abs/2605.25537)
- [arXiv:2605.08168](https://arxiv.org/html/2605.08168)
- [arXiv:2602.24143](https://arxiv.org/abs/2602.24143)
- [arXiv:2602.17659](https://arxiv.org/html/2602.17659)
- [arXiv:2604.18000](https://arxiv.org/html/2604.18000v1)
- [arXiv:2605.30117](https://arxiv.org/html/2605.30117)
- [arXiv:2510.13626](https://arxiv.org/html/2510.13626v3)
- [arXiv:2604.24921](https://arxiv.org/pdf/2604.24921)
- [arXiv:2611.01011](https://arxiv.org/pdf/2611.01011)
- [arXiv:2606.02277](https://arxiv.org/html/2606.02277)
- [arXiv:2607.02466](https://arxiv.org/pdf/2607.02466)
- [arXiv:2610.17746](https://arxiv.org/pdf/2610.17746)
- [arXiv:2506.09930](https://arxiv.org/html/2506.09930v1)
