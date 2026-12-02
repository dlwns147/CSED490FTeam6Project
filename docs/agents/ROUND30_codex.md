## Observation

**Round 30 verdict. E-0017 establishes six recoverable board failures. E-0018 rules out all four tested canonicalizers under the registered gate. I would advance E-0019 to fitting with a matched control and the prospective rule below.** Collection is underway. E-0019 has no sim or board result yet.

| Card and endpoint | Result | Audit |
|---|---|---|
| E-0017 · board task success, g373 | Raw **24/30**, oracle canonical **30/30**, MiniLM retrieved **23/30** | Canonical rescued all six raw failures and lost zero successes, a 20-point gain. MiniLM rescued four and lost five. It missed both gates, ≥26 successes and ≥4 net over raw. |
| E-0017 · retrieval errors | MiniLM chose the correct command on **22/30**. Task success was **22/22** on correct choices and **1/8** on wrong choices. | A wrong command was costly even though the frozen head could execute the intended command on every cell. |
| E-0017 · repeat and sim | Earlier board raw **22/30** on the same cells, g339. Sim raw/retrieved/canonical **21/23/30**, g374. | Use the within-run raw comparator. The two-success change between board runs is a net change and leaves the total number of individual flips unknown. |
| E-0018 · held-out exact-command accuracy, 360 off-panel variants | bge-base **0.79** [0.66, 0.90], Qwen2.5-7B chooser **0.72** [0.52, 0.89], MiniLM **0.63** [0.50, 0.75], gte-Qwen2-7B **0.38** [0.22, 0.53] | Every reported upper bound is below **0.95**. No tested method earned a board run. These are command-selection scores. Board task success is a separate endpoint. |

## Research Gap

Supplying the intended training command was sufficient on these 30 cells. That intervention changes the input to the entire CLIP–FiLM–action path, so it cannot localize the failure to CLIP alone. TurboVLA’s 29/30 makes paraphrase robustness a credible target, but the two policies differ in more than their encoders.

E-0019 asks whether action supervision under paraphrases generalizes to **unseen wording for known Spatial tasks**. Its matched canonical arm controls the number of added episodes and their starting cells. Wording can also change π0.5’s trajectory, success, and action labels. The paired arms therefore estimate the effect of the **whole collection-and-training recipe**. A narrower claim about student exposure to wording needs a same-trajectory comparison.

## Hypothesis

The frozen CLIP-RN50 embeddings retain enough information about bowl, landmark, and relation for FiLM to learn the appropriate action on unseen paraphrases. Training on the exact phrases that π0.5 acted on should improve raw-instruction task success over both deployed BCall and an equally trained canonical-data control. The board target is recovery of the six observed failures while preserving BCall’s existing successes.

## Falsification

These are **proposed engineering margins to lock before fitting**. For each paired comparison, net wins equal candidate-only successes minus comparator-only successes. Report both discordant counts and a paired 95% interval obtained by resampling canonical base tasks with all their variants together.

| Gate | Proposed rule |
|---|---|
| Data and fit | Lock the **240/120/30** split. Verify all 240 paired starts and logged instructions, with raw text reaching the treatment’s teacher and student. Report teacher success by base task, usable action chunks, and actual training-draw share in each arm. Match update count and sampled chunk count. Exclude the 120 and the board 30 from fitting and checkpoint selection. |
| Sim efficacy | Run treatment, canonical-trained control, and frozen BCall on the **same 120 raw variants**. Advance only if treatment gains **≥12 net wins over BCall** and **≥6 over the matched control**, with the lower bound above zero for both. These are 10- and 5-point margins for practical benefit and the incremental value of paraphrase collection. |
| Sim retention | Use the canonical wording on the same 120 starts. Require the lower bound for treatment minus frozen BCall to exceed **−5 percentage points**. A raw gain accompanied by failure of retention earns no board promotion. |
| Board qualification | On the locked 30 cells require **≥28/30 raw**, **≥4 net wins over contemporaneous raw BCall**, **zero BCall-only successes**, and **≥2 net wins over the canonical-trained control evaluated raw**. At the observed 24/30 baseline, this recovers at least four of six failures and finishes within two of the oracle. **30/30** matches the observed ceiling. |

If the qualified sim comparison’s upper bound against the matched control is **below +5 points**, exclude the prespecified incremental benefit for this recipe and dose. If the interval still includes +5 and the advance rule fails, call it inconclusive. A board miss means no promotion on this panel. Report which clause failed, especially if the canonical-trained control obtains the same gain.

## Minimal PoC + Theory + Board

**Fit.** Start both heads from the same Spatial BCall checkpoint. Preserve its original mixture and use identical `group_w`, `hist_fix`, optimizer schedule, training seed, and final-checkpoint rule. Add one π0.5 episode per train variant under its exact paraphrase in treatment and under its canonical instruction in control. For the cheapest direct test of wording coverage, reuse the treatment trajectories in a third fit with only the student-facing text replaced by the verified canonical wording. This holds observations and action targets fixed and costs zero additional teacher rollouts.

**Encoder alternative.** There is a principled challenger, with no evidence yet that it beats E-0019. Freeze BCall and train a small text adapter offline to map each training paraphrase toward its **verified canonical 1024-d CLIP input**. Anchor the canonical phrases to their original vectors. On stored observations with common policy noise, also match frozen BCall’s action chunks under the canonical phrase. Train against hard negatives differing in a single landmark or relation. This gives the adapter a target already validated by E-0017. Simply projecting a 7B embedding to 1024 dimensions supplies the right shape but gives FiLM no assurance that the coordinates mean what it learned.

Start with an adapter on the existing CLIP vector. If two distinct instructions collapse to the same vector, that adapter cannot recover the distinction. A compact token-level student can then use stronger-encoder features as **offline auxiliary supervision**, with verified task labels taking precedence over E-0018 chooser predictions. Encode unseen raw text locally once per instruction and measure cold prompt latency separately from control-loop delay. Compare the frozen challenger head-to-head with E-0019 on identical raw cells. A tie at 30/30 can support a cost advantage if measured. Success superiority requires fresh cells with remaining headroom.

**Board line.** Pi 5 + Hailo-8L · Spatial Language **`f99e35`** · 30 variants × one episode · init 0, seed 5000 · E8, async, d2 with measured `dauto`, NFE4. Interleave raw BCall, raw E-0019, and raw matched control on pinned cells. Report successes, paired wins/losses, distance to the **30/30** canonical reference, failures before/after lift, and measured delay. **Current board record: raw 24/30, retrieved 23/30, oracle 30/30, E-0019 pending.**