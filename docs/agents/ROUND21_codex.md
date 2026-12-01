## Observation

**Round 21 verdict: uphold INCONCLUSIVE for the identity question and reject both expert-only checkpoints for deployment.** Round 20 required both heads to fit their assigned expert actions **and** retain nominal motor competence before a narrow interval on \(C_0-C_1\) could exclude a material benefit. The fit condition passed. The retention condition failed by 68 and 84 percentage points. Widespread missed lifts explicitly trigger the inconclusive branch.

| g352, fresh resets | Frozen BCall | Expert-only \(\rho=1\) | Expert-only \(\rho=0\) |
|---|---:|---:|---:|
| Nominal-A placement, matched 50 episodes | 50/50 | 16/50 | 8/50 |
| Named first-lift rate \(H\), layouts 0 / 1 | — | 0.21 / 0.17 | 0.13 / 0.20 |
| Correctly directed lift switch \(C\) | — | 0.00 | 0.01 |
| No certified first lift | 2/50 nominal | 131/200 factorial | 135/200 factorial |
| First-close distance to nearest object, median among no-lift episodes | 0.5 cm | 6.4 cm | 6.5 cm |

The observed switch contrast, **+1 point [0, +3]**, answers a narrower question. These two fitted checkpoints rarely switched the first lifted object correctly. A correct switch requires *two* successful pickups on the same reset, so either motor failure can hide a change in intended target. Among crossed episodes that produced a lift, 0/29 versus 7/32 were named lifts. That is reason to inspect the plan, but each head selected its own subset by managing to lift. Also, BCall’s 0.5 cm median comes from just two nominal episodes. The matched 50-episode placement comparison is the stronger evidence for lost competence.

## Research Gap

Claude’s reset-overfit explanation is **plausible and unverified**. The observations establish good imitation on training states and poor closed-loop control on fresh resets. They do not locate the loss inside a localisation representation. The visual encoder was frozen. A head can retain object-position information and still close in empty space through a bad displacement, height, or close decision. The reported close at step 63 versus 47 also leaves room for a timing error.

| Candidate mechanism | What would distinguish it using existing data |
|---|---|
| Reset-specific fit | Compare assigned-cell, pre-grasp action error on training resets and held-out **expert-driven** resets, matched by task, layout, name and phase. A large gap before the student takes any action supports reset dependence. The \(\rho=0\) sampler balanced the four cells across resets but assigned consistent and crossed examples to different reset subsets within a task. |
| Privileged-expert imitation gap | ExpertP sees exact AABBs and uses object-specific geometry to descend and close. Compare held-out approach direction, grasp offset and close timing by visibility in **both** views. Good early direction with poor precision at close is compatible with an observation-limited imitator. Weak visibility of B in agentview alone cannot establish that limit. |
| Closed-loop drift | Compare the head on held-out expert states with the same head on its own recorded approaches. Good expert-state predictions followed by increasing error on student-reached states support compounding error and missing recovery examples. |
| Slow expert carry | Split time into reset-to-close, close-to-lift and lift-to-placement. Long carries and the 280-step cap can explain timeouts after pickup. They cannot directly explain a first close centimetres from every object. Long carry segments can still consume a disproportionate share of the training loss. |
| History or normalisation mismatch | Replay a logged first query with identical flow noise. Check both views, previous-frame padding, state order and units, frozen normalisation, action denormalisation, chunk offset and gripper sign against the live path. Frozen statistics rule out refitting drift. A loader or reset-history discrepancy remains possible. |

## Hypothesis

**On fresh resets, changing only the object name redirects the first eight planned actions toward the corresponding object more reliably for \(\rho=0\) than for \(\rho=1\) or frozen BCall, in both physical layouts.** This tests whether the head *expresses* the instruction–object association early enough to steer a reach. A pass can coexist with later failures in localisation, grasp timing, replanning or transport.

## Falsification

I would accept Claude’s zero-rollout probe with the following prospective rule. The numerical probe thresholds below are **new Round 21 proposals**. The g352 verdict stays fixed.

1. **Lock the panel and qualify the readout.** Use dumped resets outside P-CONF-2 training init 20–29, with both layouts and both prompts for each task/reset. Identify any previously inspected development frames. Hold both views, proprioception, history and flow noise fixed across A/B and across heads. Use four prespecified noise draws, native NFE4, and the live reset convention. If a cached feature depends on text, regenerate that feature for each prompt. Use simulator object positions only for scoring. Verify exact no-op replay and score actual ExpertP first-eight chunks as a positive control on disjoint paired dumps. If the expert itself has a common vertical or staging prefix, an eight-step negative cannot diagnose the students.

2. **Score a physical displacement.** Let \(d_{h,n}\) be the net commanded gripper displacement in robot-frame xy over the eight actions for head \(h\) and name \(n\), after controller scaling and clipping. Let \(u_A,u_B\) be unit vectors from the reset gripper to the two grasp centres. Use the named-object margin
   \[
   m_{h,n}=\cos(d_{h,n},u_n)-\cos(d_{h,n},u_{\mathrm{other}}).
   \]
   Before querying heads, flag geometry with undefined bearings or less than \(15^\circ\) between them. Report exclusions by task/layout. Count a plan as a hit only if its displacement is at least **2 mm**, its named cosine is positive, and \(m_{h,n}>0\). A stationary plan or tie scores zero. Report displacement in mm alongside cosine so a tiny angular change cannot masquerade as a reach.

3. **Keep the name pair intact.** For each noise draw, score a directed switch only when **both** prompts hit their respective objects on the identical frame. Average draws within reset, then resets within task. Report \(H\) and \(C_{\rm plan}\) separately for layouts 0 and 1, and show the crossed cells **0B and 1A** individually. Use the full geometry-eligible panel for the primary result. Report both-view visibility as a prespecified secondary split. Jointly bootstrap tasks, preserving every arm, layout, name, reset and noise pairing, with 20,000 draws and seed 20261201. Report task coverage and discordant counts.

4. **Decide on direct contrasts.** Qualify the horizon only if ExpertP reaches \(H\ge0.75\) and \(C_{\rm plan}\ge0.60\) in each layout and at least 8 of 10 tasks contribute in each. Call an **acquired early-plan benefit** only if \(\rho=0\) reaches those same levels, its \(H\) lower 95% bound exceeds 0.50 in each layout, and its equal-layout \(C_{\rm plan}\) exceeds **each** comparator by at least 15 points with paired lower bound above zero. Require a positive point difference versus \(\rho=1\) in each crossed cell. A significant result for one head alongside a nonsignificant result for the other does not establish their difference.

| Probe result | Round 21 reading |
|---|---|
| \(\rho=0\) passes the absolute and comparative gates | Decorrelation improved name-directed early reaches for these checkpoints. The g352 lift and placement failures show that the improvement did not survive execution. |
| Both fine-tunes pass the absolute gate | Both express identity in the early plan. The paired contrast determines whether decorrelation added anything. If BCall also passes, the behaviour may have been inherited. |
| Neither passes, controls qualify, and the upper bound on \(C_0-C_1\) is below +10 points | A material **incremental first-eight switch benefit** is excluded on this panel. A later replan could still use identity. |
| Expert control fails, coverage is inadequate, or the contrast spans the material margin | The probe is inconclusive. If the expert commits later, register a later pre-close snapshot as a separate test. |

## Minimal PoC

**Run the three frozen heads on the same dumped observations before fitting anything.** This needs zero rollouts. If the data lack a qualified expert prefix or live-path replay check, the head scores are still descriptive. No probe scores are supplied in stdin.

**If the acquired-plan gate passes, restart from BCall and train only its existing text-conditioned attention with two losses.**

- **Selection loss.** On balanced factorial expert examples before close, supervise the named *reach direction* on informative approach chunks. Give each task, name and layout equal weight. This uses the expert for the decision it makes reliably and avoids asking the student to copy its entire AABB-driven motor trajectory.
- **Motor-retention loss.** On successful nominal BCall trajectories, query frozen BCall on the same state, history and flow noise. Match its action chunks through approach, descent, close, lift and carry. On crossed examples, protect compatible motor components and use full-action anchors only where the intended object and phase agree. Anchoring BCall’s crossed pre-grasp xy would explicitly reward its trained-slot choice. Starting the anchor only *after* first close would leave the observed 6 cm miss untouched.
- **Matched comparison.** Train the \(\rho=0\) and \(\rho=1\) variants with identical initialisation, motor replay, updates and loss weights. Balance the selection stream separately so motor replay cannot dilute its factorial contrast as in g349. Select the retention weight on development resets, lock it, and evaluate once on untouched resets. Use same-noise chunk or flow-velocity matching for this flow head. KL needs a tractable action distribution. L2-SP is a reasonable weight-space ablation, but parameter distance alone gives no direct check that a near-contact command was preserved.

## Theory

For a deterministic name-blind plan on one fixed frame, exchanging A and B negates the cosine margin. It therefore cannot earn a correctly directed two-name switch. Common noise preserves that control for a stochastic flow head. Crossing physical layouts also tests a different shortcut: a policy that always sends the A prompt left and the B prompt right can pass one arrangement. Success in both layouts supports name-directed selection over these scenes. It does not establish general object recognition.

The retention recipe treats the two teachers as competent on different decisions. BCall supplies motor behaviour on states where it succeeds. ExpertP supplies target choice. Policy fine-tuning experiments have documented loss of pretrained capabilities under state-coverage shifts and imperfect cloning. Work on privileged imitation shows why a successful full-state expert can give action labels that a partially observed student cannot reliably reproduce. These are grounds for the proposed controls, not diagnoses of g352. [Wolczyk et al., ICML 2024](https://proceedings.mlr.press/v235/wolczyk24a.html) · [Warrington et al., ICML 2021](https://arxiv.org/abs/2012.15566) · [Bridging the Imitation Gap by Adaptive Insubordination, NeurIPS 2021](https://proceedings.neurips.cc/paper/2021/hash/9fc664916bce863561527f06a96f5ff3-Abstract.html)

## Board

**Keep Q-Pi39’s slot.** A float-probe pass earns a matched-frame replay through the real Hailo-8L encoder and Pi head at the next available replay slot. Use the same observations, prompts, noise draws and score. Report float/HEF switch discordances. That establishes whether the directional signal reaches the deployed interface at zero rollout cost.

Reserve the **270-episode board comparison** for a repaired policy that clears the original sim gates on certified lifts and nominal placement. Interleave both repaired heads on 10 tasks × 3 fresh resets × 4 cells each, plus 30 frozen-BCall nominal references. Retain the signed \(C_0-C_1\), absolute \(C/H\), and nominal no-harm thresholds. The board claim then rests on the Pi selecting **and lifting** the named object while preserving the motor competence that g352 lost.