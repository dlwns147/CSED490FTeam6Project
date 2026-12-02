I reviewed the three proposed diagnostics against the claims ledger, the evaluation log, and the locked image-panel design. [OBS:candidate.md] The blinded text-only panel is the strongest proposal because it measures which commands readers consider compatible separately from which command they choose. [INFER] I would retain it as a model-reader pilot. Its proposed decision rules overreach on human recoverability, and the other two diagnostics need revised tests before they can support their stated conclusions. [INFER]

## Fatal flaws

- **Proposal 1 cannot settle the human question or distinguish the two ambiguity mechanisms.** C-0029 (whether an independent human reader can recover the intended command from text alone) concerns human judgments. The candidate acknowledges that limitation, but its ledger rule still treats model agreement as evidence that the command is uniquely recoverable. Model readers can converge on the same plausible default while accepting multiple commands, or share a mistake on wording humans can resolve. A spot-check selected around model-defined boundaries can reveal individual disagreements while leaving their prevalence unknown. [INFER] The prediction table also expects the benchmark’s intended command to be excluded under C-0031 (a matching scene resolves the reference) and C-0035 (ambiguity persists even with a clear scene). Under either hypothesis, the intended command can remain compatible alongside another command, and readers can agree on a favorite. The two hypotheses diverge when a matching image is added, so the text-only result cannot favor one over the other or justify downgrading either on unexamined items. [INFER]

- **Proposal 2 cannot identify which mechanism caused a choice change.** C-0033 (equivalent object descriptions disrupt selection) predicts recovery toward the intended command after a meaning-preserving object-phrase edit, relative to a comparable edit elsewhere in the sentence. Any choice flip counts improvements and regressions alike. C-0034 (selectors confuse the spatial roles of target and landmark) predicts repeated or systematically reversed choices on verified role reversals. A selector that consistently chooses the inverse can flip on every edit, and a selector that tracks a single relation word can do the same. The proposed flip rates therefore fit multiple mechanisms. [INFER] The 10% inverse-choice baseline assumes uniform choice among ten candidates. It has no justification on a slice selected for errors or under a selector with relation preferences. [INFER]

- **Proposal 3 does not establish an accuracy ceiling.** Several candidates can survive a literal token filter even when the full wording selects one through a synonym or an indirect description. Even genuine ambiguity leaves room for a text-only predictor to use unequal command frequencies, so counting ambiguous items does not establish a ceiling below the 95% board-eligibility threshold. A defensible empirical bound would group genuinely identical visible inputs, with candidate order randomized independently of the key, and count the most frequent key in each group. Without such evidence, retain the token check as triage. [INFER]

## Evidence problems

- **The queue diagnosis is supported, with an important distinction.** The locked preregistration for E-0026 (the image-assisted reader panel) explicitly requires text-ambiguity labels from E-0024 (a starting-pose diagnostic). The queue record for E-0026 itself lists neither dependencies nor target claims. The locked design and the queue metadata both need attention. The preregistration also uses a `yaml` fence and comparison operators where the supplied template expects a `predictions` fence and `above` or `below`. [OBS:experiment/prereg.md] [OBS:STATE.yaml] [OBS:experiment_template/prereg.md]
- **The aggregate replay target is too weak to verify alignment.** E-0018 (the off-board canonicalizer evaluation) reports 79% exact-command accuracy for bge-base across 360 off-panel items. That figure does not establish the expected accuracy on a selected subset, and a broken join can reproduce the aggregate while changing which items are wrong. Verify the source command, candidate mapping, and saved prediction item by item on the replayed records. [OBS:context/latest_results.md] [INFER]
- The PI directives assign execution to Claude and describe infrequent PI involvement. They do not establish that a blinded human panel is infeasible. The API cost is also unestimated even though the supplied state records $130.67 used against a $150 cap. Zero project GPU-hours leaves the dollar cost unresolved. [OBS:process/directives.md] [OBS:STATE.yaml] [INFER]

## Fixable weaknesses

- Freeze a sampling plan before reading outcomes. If selector errors are oversampled, report stratum counts and inclusion weights for any full-panel estimate. Define unique recovery as every reader supplying the same singleton compatible set containing the intended command. For ambiguity, preserve the actual alternatives and ask a blinded adjudicator to verify that at least two specific readings are viable. A small, independently sampled human panel would directly address the human question. [INFER]
- Score the wording edits by the direction of the choice change. Compare recovery after a reader-verified object-phrase simplification with recovery after a matched wording edit elsewhere. For role reversals, use pairs with both answers available and score correct tracking, repeated choices, and inverse choices separately. [INFER]
- Before registering a replacement image panel, verify that the source records link the ambiguous paraphrases to the exact LIBERO-Plus Spatial scenes. The locked design names a rendering procedure from the Object study, which does not establish that those Spatial scenes are available. Ask readers in both arms to justify their own compatibility judgments without implying they saw the other arm, then independently verify the visible fact alleged to rule out each alternative. [OBS:experiment/prereg.md] [INFER]

## Unique value

Keep the separation between forced choice, compatibility judgments, and agreement with the benchmark’s intended command. Comparing those measures on verified selector errors and matched correct cases can show where a particular selector misses a command other readers can justify. The planted unique and ambiguous controls can expose readers who accept everything or force a single answer. The review also correctly identifies the missing text-only measurements needed by the image follow-up. [OBS:candidate.md] [INFER]

## Clarity

Define `Item-U`, `Item-MK`, and `Item-X` in plain language and specify whether readers must agree on the same alternatives. Identify E-0018’s 360 items as off-panel for the original selector evaluation and distinguish them from the later 120-item held-out split for policy training. The two denominators support different comparisons. [OBS:candidate.md] [OBS:context/latest_results.md]

```verdict
fatal:
  - "Model-reader agreement cannot settle human recoverability, and text-only judgments cannot distinguish scene-resolved ambiguity from ambiguity that persists with a clear image."
  - "Choice flips and an unqualified uniform-choice baseline cannot distinguish object-description interference from spatial-role confusion."
  - "Literal token compatibility does not establish an upper bound on exact-command accuracy."
fabrication_suspected: []
unique_value:
  - "Separate compatible sets, forced choices, and agreement with the benchmark command on verified records."
  - "Use planted unique and ambiguous controls to check reader behavior."
  - "Generate the text-only compatibility judgments required by the image follow-up."
```