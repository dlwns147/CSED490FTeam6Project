I've read the charter, directives, state, the ledger (claims + graveyard + index), the context index, the previous T02 synthesis/decision, and the locked E‑0026 prereg. Here is the S1 diagnosis for thread **T02 (scope C‑0029: "Is the paraphrase command identifiable from text alone")**.

---

## Summary

I looked at where thread T02 actually stands: the thread owns the *identifiability* half of C‑0029 (can an independent reader recover the benchmark's intended command from a held‑out paraphrase using only the information a text model gets), yet the one queued T02 experiment (E‑0026) measures the *scene* question (C‑0031/C‑0035) and is mis‑wired — it depends on **E‑0024**, which is thread **T01's robot‑init starting‑pose diagnostic** and will never emit the "Item‑MK" ambiguity labels E‑0026 needs, and its queue record carries empty target claims [OBS:STATE.yaml]. Both models already agreed on this in iter 8 and Codex escalated it for queue review [OBS:prev/decision.yaml]. So the missing, lower‑stage prerequisite — a **blinded text‑only reader panel on C‑0029** — is the single highest‑value thing T02 can build, and it is near‑zero GPU cost (LLM API, no rollouts, no board). I propose it as #1, a selector‑side lesion as #2, and a near‑free structural pre‑screen as #3. All three are diagnostic; none propose a method or fix.

One honest caveat up front, because Codex raised it and it is real: C‑0029 is phrased about a *human* reader, but we can only run *blinded LLM readers* at scale (the directive is that Claude runs experiments and the PI intervenes rarely). A model‑reader panel bounds **blinded‑reader identifiability**, not human identifiability. I handle this explicitly in Proposal 1 rather than papering over it.

---

## Proposal 1 — Blinded text‑only reader panel (identifiability) **[top]**

**1. Target.** C‑0029 (open: is the intended command recoverable from paraphrase text alone). Downstream it supplies the eligibility labels that C‑0031 (scene resolves ambiguous reference) and C‑0035 (omission persists with a clear scene) need — i.e. it is the prerequisite E‑0026 currently tries to draw from the wrong experiment.

**2. What is measured.** On the existing 360‑item LIBERO‑Plus Spatial paraphrase→command set (each item = one held‑out paraphrase + its ten candidate canonical commands, which differ only in spatial relation [OBS:knowledge/claims.jsonl C‑0029]), give N≥3 *fresh, blinded* readers exactly the information the text model gets — the paraphrase string and the ten candidates in randomized order, **no image, no benchmark key**. Readers must be model families *different from the selectors under test* (not bge‑base, not the 7B chooser). Each reader does two things per item: (a) mark the **compatible set** — every candidate the paraphrase could denote; (b) make a **forced single‑best choice**. Measured quantities:
- reader–reader agreement on the forced choice: unanimity rate and Fleiss' κ;
- compatible‑set size distribution (median candidates marked compatible per item);
- benchmark‑key compatibility, scored *separately* from agreement (C‑0029's prediction asks for exactly this split): fraction of items where the key is in **every** reader's compatible set, and fraction where the modal forced choice equals the key;
- item taxonomy — **Item‑U** (all readers uniquely pick the key), **Item‑MK** (all readers mark ≥2 compatible including the key = ambiguous from text), **Item‑X** (readers disagree or some exclude the key);
- selector overlay: on the items readers resolve uniquely (Item‑U), do bge‑base/7B/MiniLM also hit the key? The reader accuracy on the items selectors miss is the *recoverable* share of the gap.

**3. Predicted outcome under each competing hypothesis.** (H‑identif = text identifies the command, so the gap is selector‑side referring‑expression handling, C‑0032/33/34; H‑scene = C‑0031; H‑omit = C‑0035; H‑record = C‑0036, owned by T03.)

| measured quantity | H‑identif | H‑scene (C‑0031) | H‑omit (C‑0035) | H‑record (C‑0036) |
|---|---|---|---|---|
| reader–reader agreement (forced) | high, ≈unanimous | low on affected items | low on affected items | high, toward a consistently‑offset candidate |
| compatible‑set size | 1 for most items | ≥2 on affected items | ≥2 on affected items | 1 |
| key in *all* readers' compatible set, incl. selector‑error items | yes | often no (needs scene) | no | key displaced by a fixed record offset |
| modal forced choice == key | high | mixed | low | low but systematically shifted |

The four columns differ on agreement and compatible‑set size, so the experiment is not vacuous; crucially it separates "identifiable but the selectors fail" from "genuinely under‑specified from text," which is the conflation C‑0029 names.

**4. Smallest setup.** No robot rollouts, no board, no training. Reuse the stored 360‑item set and the already‑computed selector predictions. Use **T03‑verified records only** so a record mismatch (C‑0036, T03's scope — read its ledger, do not re‑litigate it here) cannot masquerade as ambiguity. Stratify the read to cover **all selector‑error items** plus a base‑task‑matched correct sample; if the full 360 is cheap enough at API rates, read all of them.

**5. Known‑answer sanity check.** Two planted control sets disjoint from the items: (a) **text‑unique** items whose paraphrase lexically names the exact relation (e.g. "the bowl to the *left* of the plate") with both left/right candidates present — blinded readers must score ≈100% Item‑U; (b) **text‑ambiguous** items with two genuinely compatible relations — readers must score Item‑MK. If readers fail the unique controls the panel has regressed and the main read is void.

**6. Estimated cost.** ≈0 GPU‑h (LLM API only); token cost small and far under the ≤12 GPU‑h / ≤12 board‑h per‑experiment caps and the 500 GPU‑h remaining. One Pi board slot is untouched.

**7. Ledger effect and next stage.**
- High agreement + key‑in‑compatible‑set even on selector errors → update C‑0029 toward "identifiable; gap is selector referring‑expression handling"; promote C‑0032/C‑0033/C‑0034 for testing; downgrade C‑0031/C‑0035. Next: **S2** to make the selector‑side claims precise, then a solve sub‑charter on the text encoder.
- A material fraction of Item‑MK (low agreement, large compatible sets) → update C‑0029 toward "text under‑specifies"; C‑0031/C‑0035 become live and the image follow‑up (the *repaired* E‑0026) is justified. Next: **S3**, with E‑0026 re‑pointed to depend on **this** experiment's Item‑MK labels and given real targets (C‑0031, C‑0035).
- Either way, this produces the eligibility labels E‑0026 currently mis‑sources from E‑0024; I recommend E‑0026 stay un‑executed until re‑wired (this matches Codex's escalation).

**Design decision I want on record (the human‑vs‑model‑reader caveat):** this panel measures **blinded‑reader** identifiability and the C‑0029 update must be worded that way, not as "humans can/can't." Cheapest anchor to the human question: a ~20‑item spot‑check by the PI or a labmate on the Item‑MK/Item‑U boundary cases, non‑blocking; I will not claim human identifiability from model readers alone.

---

## Proposal 2 — Referring‑expression vs spatial‑relation sensitivity lesion on the stored selectors

**1. Target.** C‑0029 mechanism, and the selector‑side hypotheses C‑0033 (equivalent object descriptions disrupt selection) and C‑0034 (selectors confuse spatial relational roles).

**2. What is measured.** C‑0029 records a specific, testable structural fact: the paraphrases vary the *object referring expression* while the ten candidates differ only in *spatial relation* [OBS:knowledge/claims.jsonl C‑0029]. On the stored embeddings/predictions (plus re‑embedding of controlled minimal‑pair edits — no new rollouts): for each selector, correlate top‑1 correctness with (a) object‑phrase similarity between paraphrase and key vs (b) spatial‑relation token match; run two minimal‑pair edits per item — (i) replace the object phrase with the canonical noun, relation fixed; (ii) keep the object phrase, swap the relation — and record which edit flips the choice; and compute the **inverse‑choice rate** (how often the selector picks the role‑reversed command when it is among the ten; chance = 0.10).

**3. Predicted outcome under each hypothesis.**

| measured quantity | C‑0033 (object desc. distracts) | C‑0034 (role confusion) | identifiability failure |
|---|---|---|---|
| object‑phrase edit flips choice | yes, large | no | n/a (ambiguous either way) |
| relation‑swap edit flips choice | small | large | small |
| inverse‑choice rate | ≈chance 0.10 | ≫0.10 | ≈chance |

**4. Smallest setup.** Stored embeddings + a few hundred re‑embeddings of edited strings; CPU‑dominated, no board.

**5. Known‑answer sanity check.** Reproduce the stored bge‑base exact‑command accuracy of 0.79 within ±0.01 before any edit [OBS:knowledge/claims.jsonl C‑0029] — confirms embeddings and item IDs are aligned (the same control the prior embedding prereg used).

**6. Estimated cost.** ≤2 GPU‑h (re‑embedding only).

**7. Ledger effect and next stage.** Localizes the selector failure as lexical (C‑0033), relational (C‑0034), or neither; feeds **S2**. Explicit limit — this reads only the *selector* side; a selector failing does not show whether text suffices, so it cannot close C‑0029 on its own. That is why it ranks below Proposal 1.

---

## Proposal 3 — Candidate‑set collision pre‑screen (structural upper bound on text‑only accuracy)

**1. Target.** C‑0029 ceiling and C‑0035 (omission). A near‑free triage to run *before* spending on the reader panel.

**2. What is measured.** Pure string/ontology check, no model: for each item, count how many of the ten candidate commands are *not* excludable by the paraphrase's explicit tokens (stated relation + object category). Report the per‑item count of explicitly‑compatible candidates and the fraction of items with ≥2.

**3. Predicted outcome.** Many items with ≥2 explicitly‑compatible candidates → the task is under‑determined by construction, a text‑only ceiling below 0.95 is baked in, consistent with C‑0035. ≈all items with exactly 1 → the gap is model‑side, consistent with identifiability‑with‑selector‑failure (favouring the Proposal‑1/2 reads).

**4. Smallest setup.** The 360‑item set's text fields plus a small relation/object ontology; no model, no board.

**5. Known‑answer sanity check.** The hand‑labelled text‑unique controls from Proposal 1 must return exactly 1 compatible candidate.

**6. Estimated cost.** ≈0 GPU‑h.

**7. Ledger effect and next stage.** Gives a quick structural upper bound and lets Proposal 1 skip or down‑weight items that are trivially resolvable; informs whether C‑0035 is even reachable. It is weaker than Proposal 1 because "excludable by explicit tokens" is itself a judgment the reader panel measures directly — so it is a pre‑screen, not a substitute.

---

## Why the top proposal beats the others

Proposal 1 is the only experiment that answers the question **thread T02 actually owns** — C‑0029's open identifiability split — and it does so by generating a genuinely new observation (blinded reader–reader agreement and key‑compatibility, scored separately, exactly as C‑0029's prediction specifies), not by re‑reading the same embeddings or the same papers. Proposals 2 and 3 only ever constrain the *selector* side or the *structural* side: a selector failing, or two candidates sharing tokens, tells you nothing definitive about whether the command is recoverable from text — so neither can close C‑0029, whereas Proposal 1 can swing it in either direction and, by producing Item‑U/Item‑MK labels, is the prerequisite that unblocks and repairs E‑0026 (today pointed at the unrelated T01 robot‑init experiment E‑0024 with empty targets). Its cost is the lowest meaningful one on the board — no GPU training, no rollouts, no board time — so its information gain per GPU‑hour is by far the highest. Proposals 2 and 3 are worth running precisely *because* they are cheap complements that sharpen the mechanism once Proposal 1 establishes whether there is a text‑recoverability gap at all.

**Process note for the queue (non‑blocking):** I concur with Codex's escalation — E‑0026 should not execute until its dependency is re‑pointed from E‑0024 to the Proposal‑1 panel and it is given its real targets (C‑0031, C‑0035). I have not modified any files; this is a diagnosis-stage answer only.