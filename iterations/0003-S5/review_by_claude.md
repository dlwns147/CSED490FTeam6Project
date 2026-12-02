I have everything I need. I verified the key data in the E-0010 result files, the provenance situation in `g363.sh`/`train_logs_excerpt.txt`, the ledger/graveyard, and — crucially — I fetched arXiv to check all four citations candidate A introduced this session. All four are real and correctly titled. Here is my Phase B blind review.

---

# Phase B — Blind review of the two S5 adversarial reviews (iteration 3)

**What I verified before judging.** I re-derived every quantitative claim from the bundle (`experiment/results/gate1_p_reach.txt`, `gate2_p_mix.txt`, `gate2_trajectories.txt`, `prereg.md`, `g363.sh`, `train_logs_excerpt.txt`) `[OBS:experiment/]`, cross-checked claim parents/status in `knowledge/claims.jsonl`, the graveyard, and `prev/`, and independently fetched the four arXiv abstract pages that candidate A says it verified this session (results below). Both reviews reach the same portfolio verdict — **audit E‑0010 first; C‑0019 is the lead; C‑0020 is a cheap diagnostic not a standalone solution; C‑0021 standalone dies; C‑0022 is not an independent solution; C‑0023 is a deferred/revised coverage test** — so the decision hinges on evidence integrity, depth, and completeness, not on disagreement over the answer.

---

## Candidate A

### 1. Fatal flaws
None. A's main conclusions are sound and supported:
- **F0‑A is correct.** `experiment/` has `prereg.lock` + `results/` but **no `audit.json`** `[OBS:experiment/]`; C‑0018 is `status: observed`, not `supported`, and C‑0019/C‑0020/C‑0022 all parent on it `[OBS:knowledge/claims.jsonl]`. Gating every PoC behind E‑0010's audit is the right top‑line call. (Minor omission: C‑0023 *also* parents on C‑0018 `[OBS:knowledge/claims.jsonl]`; A lists only C‑0019/C‑0020/C‑0022 — this strengthens, not weakens, F0‑A.)
- **F0‑C** ("plan‑level switch is already solved by ρ=0+dose; the unsolved failures are strictly closed‑loop; only C‑0019 targets the deployable object") is a defensible `[INFER]` well-anchored in C‑0003 and the E‑0010 closed-loop numbers.
- The mathematical‑equivalence kills are real **and the citations are genuine** (see §2).

### 2. Evidence problems
- **All four session‑cited papers are real and correctly titled — no fabrication.** I fetched each: `arXiv:1505.07818` = "Domain‑Adversarial Training of Neural Networks" (gradient‑reversal) `[FACT:arXiv:1505.07818]`; `arXiv:1907.02893` = "Invariant Risk Minimization" `[FACT:arXiv:1907.02893]`; `arXiv:2510.01068` = "Compose Your Policies! …Test‑time Distribution‑level Composition" (GPC, training‑free) `[FACT:arXiv:2510.01068]`; `arXiv:1911.09676` = "Third‑Person Visual Imitation Learning via Decoupled Hierarchical Controller" `[FACT:arXiv:1911.09676]`. A's titles/ids/attributions match exactly. A also correctly **withholds** ReGuide (`arXiv:2609.38616`) / DynaGuide (`arXiv:2506.13922`) as unverified. This is clean, stage‑compliant closest-work work.
- **One misattribution (fixable, not fabrication).** A tags *"no slotward start ever recovered to the named object (0/162); named starts are lost to the slot mid‑approach"* to `[OBS:experiment/results/gate2_p_mix.txt]`. That verbatim string and the **162** count are actually from `context/latest_results.md` (02:39 UTC), describing the **earlier g356 P‑MIX run**, not E‑0010/g363 `[OBS:context/latest_results.md][OBS:experiment/results/gate2_p_mix.txt]`. The qualitative point does hold in E‑0010 (0 slotward→named across all arms in `gate2_trajectories.txt`), but the file and the number are wrong for the run A is reviewing.
- **Mild overstatement in F0‑B.** The "start‑state mismatches (>1 mm) 370" figure is from the P‑REACH **expert positive‑control** panel, which the context flags as "same‑scene, near‑paired; qualification (H≥0.98) unaffected" `[OBS:context/latest_results.md][OBS:experiment/results/gate1_p_reach.txt]`. A implies it threatens the M1/M2 decomposition; it mostly does not. The single‑seed / freshly‑patched‑harness concern itself is fair.

### 3. Fixable weaknesses
- Misses the launcher comment/command provenance mismatch that B catches (see B §4).
- Accepts the M1 = "later‑replan reversion to slot" framing largely at face value (gated behind the audit), without the failure‑category decomposition B performs.

### 4. Unique value (must survive synthesis)
- **Verified closest‑work reductions that actually kill:** C‑0020 = degenerate special case of GPC `[FACT:arXiv:2510.01068]`; C‑0021 = DANN `[FACT:arXiv:1505.07818]` / IRM `[FACT:arXiv:1907.02893]`. This is the S5 idea‑killer mandate (requirements #1/#2) executed with primary sources.
- **Two‑head Pi‑latency objection to C‑0020** (~31→~62 ms, control‑tick risk) — the only place either review ties the composition idea to the CHARTER's board‑timing constraint `[OBS:CHARTER.md §1,§7]`.
- **Explicit graveyard compliance (F0‑D):** flags that C‑0019/C‑0023 legitimately meet G‑0005's `revive_if` (motor‑retaining recipe) `[OBS:knowledge/graveyard.jsonl]` — the only review to run the required graveyard check (common rule #3).
- **Explicit `review_passed: FALSE` recommendation, summary table, and an information‑gain‑ordered GPU‑h plan** — directly actionable at the decide stage.

---

## Candidate B

### 1. Fatal flaws
None. B's conclusions are sound and its sharpest findings are quantitatively correct (verified below).

### 2. Evidence problems
- **No fabrication; citations impeccable.** B cites only ledger‑verified ids (CAST `arXiv:2508.13446`, PSG `arXiv:2611.32206`, Causal Confusion `arXiv:1905.11979`, JTT `arXiv:2107.09044`, Copycat `arXiv:2010.14876`, DAgger `arXiv:1011.0686`) `[OBS:knowledge/literature/refs.jsonl]` and labels ReGuide/DynaGuide "unverified recollection." Clean.
- **Self‑limited literature search.** B states "the stdin restriction limits this to a packet search" and "exhaustive novelty determination remains open." For an idea‑killer whose requirement #1 is *active* search for mathematically equivalent prior art, this is a real gap: B argues equivalence from first principles but never names the prior method with a verified citation (e.g., it does not identify C‑0021's adversary as DANN or C‑0020 as GPC‑composition).

### 3. Fixable weaknesses
- **No graveyard check.** B never addresses G‑0005's `revive_if` for the motor‑retaining C‑0019/C‑0023 — a required check A performs `[OBS:knowledge/graveyard.jsonl]`.
- **No explicit `review_passed` recommendation** and no summary table; the "First use of resources" paragraph is good but less directly consumable at the decide stage than A's.
- **"FATAL" labels on C‑0019 are slightly inflated** relative to B's own REVISE verdict — the prediction/falsifier mismatch and motor‑compatibility issues are repairable (B itself supplies the repairs), so they read as "fatal as currently specified" rather than idea‑killing.

### 4. Unique value (must survive synthesis)
- **Provenance catch (highest‑resolution finding in either review).** B notes the `g363.sh` comment describes *phase‑partitioned* training ("pre‑close loss only from the decorrelated…post‑close only from BCall's pool") while the executed command **omits `--phase_src` and matches the full‑mixture prereg on visible flags**, and `train_logs_excerpt.txt` shows group weighting + the history fix but **no phase‑specific draw counts** `[OBS:experiment/results/g363.sh][OBS:experiment/prereg.md][OBS:experiment/results/train_logs_excerpt.txt]`. I confirmed all three: the command is `--group_w …:0.5 --early_w 8,0.5 --hist_fix 1` with no `--phase_src`, and the log reports only `group_w … 0.5 … early_w in group 8 0.5`. B's conclusion — "the comment alone is insufficient evidence of a protocol deviation; check the executed trainer version, resolved defaults and realized source‑by‑phase counts before attributing late steering to BCall's pre‑close examples" — is exactly right and is the kind of rigor the system depends on.
- **Failure‑category decomposition that corrects the M1 narrative.** B reports that of 82 named‑heading first windows, **32 lifted named, 14 slot, 9 other, 27 none**, so "calling all 50 failed conversions 'slot reversion' would misdiagnose the largest failure category." I verified this against `gate2_trajectories.txt` (0B: 42 named‑starts→22/4/4/12; 1A: 40→10/10/5/15; sums 82→32/14/9/27) `[OBS:experiment/results/gate2_trajectories.txt]` — **exact.** The largest failure bucket among named starts is *no‑lift (27)*, not slot‑reversion (14), which directly undercuts the "later‑replan reversion to slot" (M1) story motivating C‑0018/C‑0019/C‑0022. Neither point appears in A.
- **Sharper estimands/falsifiers.** The precise single primary estimand for C‑0019 (ΔError₁ₐ = P(named first lift | 1A, factorized) − P(… | speed control)); the difference‑in‑differences estimand for C‑0023 (learner‑advantage on learner states **minus** on matched expert states); and the cheapest invalidators — "execute the synthetic target directly in paired simulation first" (C‑0019) and "factual‑command replay at the first eligible replan" as one check that preempts both C‑0020 and C‑0023 — are more rigorous and often cheaper than A's.
- **Dual‑reading catch on C‑0020:** the ledger calls a successful composition a *falsifier*, but success "falsifies the limited‑transfer prediction while supporting the intervention" — a subtle, correct point A does not make.

---

## Head‑to‑head (which is more useful for the next step)

1. Both converge on the same decision (audit E‑0010 first; C‑0019 leads; C‑0021 standalone dies; C‑0020/C‑0022 are diagnostics), so I judge on execution. 
2. **A** is the more complete, stage‑compliant idea‑killer *package*: it fulfils S5's #1/#2 mandate with four independently‑verified closest‑work citations that cleanly reduce C‑0020→GPC and C‑0021→DANN/IRM, runs the required graveyard check, ties C‑0020 to the CHARTER board‑timing constraint, and emits an actionable `review_passed:FALSE` + cost‑ordered plan. 
3. **B** is scientifically deeper per‑claim and owns the two highest‑information findings — the `g363.sh` comment/command provenance mismatch and the 82→32/14/9/27 decomposition that corrects the M1 story — plus the better estimands; but it self‑limits the literature search (the stage's #1 requirement) and skips the graveyard/`review_passed` checks. 
4. A's defects are minor accuracy slips (one misattributed quote, one overstated figure) that change no conclusion; B's are completeness/compliance gaps against the stage's core mandate. 
5. Net: **A narrowly**, because it best discharges the idea‑killer mandate and is decision‑ready — but B's provenance catch, failure decomposition, and estimands are must‑keep and should be grafted in.

```verdict
preferred: A        # narrow; B's provenance + failure-decomposition findings must survive
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```