---
title: "A Robot Brain on a $140 Board — Pi 5 + Hailo-8L"
subtitle: "Final presentation — slide draft (CSED490F, Team 6)"
format: one slide per `---` block; works with Marp / reveal.js / copy-paste into PowerPoint
---

<!--
How to use this draft
- Each block = one slide. "Visual" says what to draw; "Say" is the speaker note; "Example" / "Demo" are optional.
- Figures marked (reuse) already exist in docs/proposal/. Figures marked (TODO) must be made.
- Every number comes from docs/PI_RESULTS.md, RESEARCH.md or experiments/E-00xx/report.md; the source is in [brackets].
- Check before the talk: fig_arch.png shows the 2.2M / width-512 head; the method in use is the 12M head on the
  9.5M x4dn3 encoder (RESEARCH.md). Redraw the box labels or say "the width-512 variant".
-->

# 1. Title

**Can a $140 board run a robot policy distilled from a 3.6B model?**

- Raspberry Pi 5 + Hailo-8L NPU · 12M-parameter policy distilled from π0.5
- Team 6 · CSED490F final project

**Visual:** a photo of the Pi 5 with the Hailo-8L hat next to a picture of a robot arm in the LIBERO simulator (TODO: take the photo).

**Say:** "Large robot models are smart but need a big GPU. We asked whether a small, cheap board can do the same job, and when it can't, why not."

---

# 2. The problem in one picture

| | π0.5 (teacher) | Our policy (student) |
|---|---|---|
| Size | 3.6B parameters | 9.5M encoder + 12M head |
| Hardware | GPU server (RTX 3090) | Pi 5 + Hailo-8L (~$130-150) |
| Time per decision | 120.7 ms on one RTX 3090 [E-0033] | 32-47 ms on the Pi [PI_RESULTS §1] |
| Fits on the Pi? | No | Yes, fully on board |

**Visual:** two boxes, "big brain in a server room" vs "small brain on the robot", with arrows showing where the camera image goes. (TODO, simple drawing)

**Say:** "A robot that must call a server is slow and depends on the network. If the brain fits on the robot, it reacts faster and works offline. But a 300x smaller model usually loses accuracy. Our project is about closing that gap."

---

# 3. Key idea: learn from the teacher (distillation)

1. The teacher π0.5 performs tasks in simulation → we record what it does.
2. The student learns to copy it (behaviour cloning).
3. **DAgger:** the student drives, it makes its own mistakes, and the teacher tells it what to do *from those states*. The student learns to recover.

**Visual:** three-step comic strip:
teacher shows → student copies → student makes a mistake, teacher corrects it.

**Example (plain words):** "Like learning to drive: watching an instructor is not enough. You need the instructor in the passenger seat telling you what to do when *you* drift off the lane."

**Say:** DAgger is the single most effective step we found (next slide's numbers).

---

# 4. What runs on the board

**Visual (reuse):** `docs/proposal/fig_arch.png`. One decision: 2 cameras x 2 frames → CNN encoder on the Hailo NPU (int8) → small flow-matching head on the Pi CPU → 16 x 7 action chunk → the arm executes 8 actions, then replans.

- Encoder on the NPU: ~15.8 ms
- Head on the CPU: 4 flow steps
- Instruction: encoded once per episode
- Whole decision fits within one 50 ms control step

**Say:** "We split the model so each part runs on the chip that suits it best: convolutions on the NPU, the small MLP on the CPU. We also tried putting the head on the NPU too. It was slower (about 25 ms vs 16.6 ms) because of the CPU pre-processing, so we rejected it." [PI_RESULTS §1]

---

# 5. How we test fairly: "hardware in the loop"

```mermaid
flowchart LR
  S[LIBERO simulator<br/>on the GPU server] -- camera frames --> P[Pi 5 + Hailo-8L<br/>computes the action]
  P -- action + measured compute time --> S
```

- The robot world is simulated, but **every decision is computed on the real Pi**, and the real compute time sets the delay in the simulation.
- Benchmarks get harder step by step: LIBERO (4 suites) → LIBERO-Plus (7 perturbation types: camera, light, background, noise, layout, robot start pose, language) → LIBERO-PRO → moving / jumping targets.
- Statistics: same cells (task x start state x seed) for every model; 95% bootstrap intervals; rules written **before** the data came in (pre-registration).

**Visual:** the diagram above + 4 thumbnails of LIBERO tasks (TODO: screenshots from the simulator: "put the bowl on the plate", "pick the can into the basket").

**Say:** "We report the Pi numbers, not simulator-only numbers, and we fix the comparison rule before running."

---

# 6. Result 1 — It runs on the board, fast and stable

| Measured on the Pi | Value |
|---|---|
| Decision time (width-512 head) | **32.4 ms** median, p99 42.6 ms |
| Decision time (width-1024 head) | 46-48 ms median |
| 30-minute sustained load | 41.9 → 41.7 ms, SoC ≤ 63.7 °C, no throttling |
| Energy per decision (SoC) | **0.42 J** (width 512) |

[PI_RESULTS §1]

**Visual:** a horizontal bar "50 ms control step" with our decision (32 ms) fitting inside it, compared with TurboVLA on the Pi CPU (~1.2 s = 25 steps) as a long bar going off the slide.

**Say:** "Fast enough to react within every 50 ms control step, and stays that fast for 30 minutes."

---

# 7. Result 2 — Distillation survives the real board

Success on the Pi, objects moving on a belt at 10 cm/s:

| Suite | DAgger head | Demo-only head | Gain [95% CI] |
|---|---|---|---|
| Spatial | 61.5 | 52.0 | +9.5 [+3.5, +16.0] |
| Object | 83.0 | 63.0 | +20.0 [+9.0, +32.0] |
| Goal | 65.0 | 44.2 | +20.8 [+11.7, +31.7] |
| LIBERO-10 (long) | 69.0 | 52.0 | +17.0 [+3.0, +30.0] |

[PI_RESULTS §2]. Board vs simulation stays within 8 points for every head.

**Visual:** grouped bar chart (2 bars per suite, interval whiskers).

**Say:** "Learning from your own mistakes (DAgger) adds 10-20 points on every suite, on the real board."

---

# 8. Result 3 — Harder benchmark: perturbations (LIBERO-Plus)

One head trained with the teacher's demonstrations under all 7 perturbation types ("BCall"):

| Spatial, 210 cells | Success | Where it runs |
|---|---|---|
| π0.5 (teacher) | 89.5 | GPU, simulation |
| **Ours (12M)** | **84.8** | **on the Pi** |
| TurboVLA (official) | 57.1 | — |

- Difference to the 3.6B teacher: −4.8 [−10.5, +1.0], not significant.
- Against TurboVLA (216M) retrained on the same data, both on the Pi, fresh 210 cells: **81.9 vs 79.0** (+2.9 [−2.9, +8.6]). TurboVLA needs ~1.25 s per decision, ours 79 ms round trip. [PI_RESULTS §2, Q-Pi36 / Q-Pi40]

**Visual:** bar chart with the 3 bars + a small "decision time" label under each bar (120 ms GPU / 79 ms Pi / 1.25 s Pi).

**Say:** "Under perturbations we stay within about 5 points of a model 170x bigger, and as accurate as a 216M model that is 15x slower on the same board."

---

# 9. Example — the language problem, and how we fixed it

**Example on screen:**
- Training instruction: *"pick up the black bowl between the plate and the ramekin and place it on the plate"*
- Test paraphrase (LIBERO-Plus Language): same task, reworded. (TODO: paste one real paraphrase from the Language panel)

| Experiment (on the Pi) | Result |
|---|---|
| Same head, original wording vs paraphrase (30 cells) | 30/30 vs 24/30 [E-0017] |
| Rewrite the paraphrase with an off-board language model first | 23/30; no rewriter reached 95% accuracy [E-0017, E-0018] |
| **Train the head on teacher rollouts with 240 paraphrases** | **29/30** vs 23/30 (6 wins, 0 losses) [E-0019] |
| Full check on 210 cells (all 7 families) | **187/210 vs 172/210**, +7.1 [+2.9, +11.9] [E-0029] |

→ This paraphrase-trained head is now **the method in use**.

**Visual:** two speech bubbles (original vs paraphrase) → robot succeeds / fails, then "after training" both succeed.

**Say:** "The policy wasn't bad at the task. It didn't recognise the new wording. Teaching it many phrasings fixed that, with no extra model on the board."

---

# 10. Why speed should matter — moving targets

**Visual (reuse):** `docs/proposal/fig_results.png`. (a) Object suite with a moving can on the Pi: ours 83 vs TurboVLA 53. (b) Filmstrip: ours reaches the can at 1.5 s and lifts it; TurboVLA's first decision arrives after 1.5 s, the can has moved, it misses.

**Say:** "A slow policy acts on an old picture of the world. If the target moves, the 1.2 s model reaches for where the can *was*."

(Check before the talk: confirm the source run behind fig_results (a) and write its id on the slide.)

---

# 11. ...but speed alone does not win every dynamic task

New dynamic tasks, all three models at their own real decision times (sim stage, 100 paired episodes per task) [E-0034]:

| Task | Ours | TurboVLA | π0.5 | Ours − TurboVLA at 20 s |
|---|---|---|---|---|
| F2: target jumps 8 cm mid-episode | 47 | 42 | 41 | +5 [−7, +15] |
| F3: receptacle moving at 10 cm/s | 46 | 42 | 63 | +4 [−14, +22] |

Neither difference is significant (inconclusive by the pre-set rule).

**Why? We looked at every release in F3** [E-0037]:
- Failures come from the **placing** step, not from grasping. Typical failure: the first release comes right after the receptacle reverses direction and lands 10-16 cm off; the policy then re-grasps again and again.
- Releases per episode: ours 13.4, π0.5 7.7, TurboVLA 3.3.

**Visual:** timeline of one failed episode: receptacle position (line), gripper open/close (ticks), arrow at "reversal → release → miss → re-grasp loop". (TODO: plot from experiments/E-0037/results/anatomy.json)

**Say:** "Being fast lets us *see* the change. But the student didn't learn what to *do* when the target stops moving. That points to the next experiment (E-0035): teach placing on moving targets with teacher labels."

---

# 12. What did not work (and what we learned)

| Idea | Result | Lesson |
|---|---|---|
| Does the policy follow the object *name*? (two objects, swapped) | Switches object with the instruction in only 1/20 pairs; ~70% of first grasps go to whatever sits at the trained spot [P-XINST] | High language scores ≠ language understanding; the policy is "slot-anchored" |
| Mix all fixes into one head | Loses the layout gain on the board (46 vs 66 for the single-fix head) [Q-Pi29] | Mixed heads are sensitive to the int8 encoder error (sim with chip features: 48) |
| LIBERO-10: add teacher recovery segments to training | base 58.1 / +labels 60.0 / +recovery 58.1 on 105 cells; no significant change [E-0032] | No-lift failures dropped (29 → 14) but failures moved to later phases |
| Off-board instruction rewriter | best 79% accuracy, < 95% needed [E-0018] | Fix it inside the policy instead (slide 9) |

**Say:** "Negative results are results. Each one told us where the real bottleneck is."

---

# 13. Engineering that made this possible: 9x faster board testing

- One board episode took **~98 s**. About 75% of that was simulator **rendering**, not the Pi (Pi compute ~1 s per episode).
- Fixes: render only the frames the policy actually reads, persistent workers, 8 clients in parallel, seeds passed end to end so runs repeat exactly.
- 30-cell panel: **2932 s → 328 s (8.9x)**; GPU-render screening chain: 2.2 s per episode. [E-0031]

**Visual:** stacked bar "before" (render 58 s, startup 20 s, Pi 1 s) vs "after" (one short bar).

**Say:** "Faster testing meant more experiments per day, and more honest statistics."

---

# 14. Demo

**Option A — live (preferred if the board can come):**
1. Pi 5 + Hailo-8L on the table, terminal open on the projector.
2. Laptop/server runs the LIBERO simulator and streams frames to the Pi.
3. Show live: decision time printed per step (~30-50 ms), the arm in the simulator window solving "put the bowl on the plate".
4. Live twist: type a paraphrased instruction → the paraphrase-trained head still succeeds.

**Option B — recorded (backup, always prepare):**
- Video 1 (30 s): side by side, ours vs TurboVLA on the moving-can task (slide 10).
- Video 2 (20 s): paraphrase, old head fails vs new head succeeds (slide 9).
- Video 3 (20 s): an F3 failure showing the re-grasp loop (slide 11).

(TODO: record videos with the fast board chain; keep each under 30 s; add captions.)

**Say:** "Everything you see the arm do is decided by this $140 board."

---

# 15. Takeaways

1. A 12M student distilled from a 3.6B teacher **runs fully on a Pi 5 + Hailo-8L** within a 50 ms control step.
2. On perturbed benchmarks it is **within ~5 points of the teacher** and **on par with a 216M baseline that is 15x slower**.
3. The biggest wins came from **what data the student learns from** (DAgger, perturbations, paraphrases), not from a bigger model.
4. Speed helps on moving targets, but **long-horizon tasks and placing on moving targets remain open**.

---

# 16. Limits and next steps

- The world is simulated; only the policy runs on the real board (no physical arm).
- π0.5 numbers are from simulation (it does not fit on the Pi).
- Energy: SoC only; Hailo card power not measured.
- In progress: E-0035, teaching dynamic placing with π0.5 labels on moving-receptacle tasks.
- Open: LIBERO-10 gap to the teacher (board 62.9 vs π0.5 81.0).

**Say:** "Thank you. Questions?"

---

# Appendix A — Glossary for the audience

- **Policy:** the program that maps camera images + instruction → robot arm actions.
- **Distillation:** a small model learns to imitate a large one.
- **DAgger:** the student acts, the teacher labels the student's own states.
- **NPU (Hailo-8L):** a small chip specialised for neural network layers, int8 arithmetic.
- **Flow-matching head:** generates a short sequence of actions in a few refinement steps.
- **LIBERO / LIBERO-Plus / LIBERO-PRO:** robot manipulation benchmarks in simulation, with added perturbations.
- **95% CI:** if the interval does not include 0, the difference is unlikely to be chance.

# Appendix B — Sources for every number

- Slides 2, 4, 6-10, 12: docs/PI_RESULTS.md
- Slide 9: experiments/E-0017, E-0018, E-0019, E-0029; Slide 11: E-0033, E-0034, E-0037
- Slide 12: E-0032 (closed, hold); Slide 13: E-0031; Slide 16: E-0035, RESEARCH.md
