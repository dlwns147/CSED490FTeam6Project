The revision removes my round-1 reason, but K1 is still a REJECT. The selector it now relies on is already published: KeyStone (arXiv:2605.08638) proposes the same training-free medoid selection. What survives is a choice among existing configurations on a Pi, so it rates incremental and `accept_if` stays empty.

**1. Is my round-1 reason gone? Yes.**
- **My reason:** "Slice 1 is the gate, and its WIN occurs under R2 (outcome stochasticity with no usable modes) … The oracle pass@k says nothing about whether a per-decision selector without outcome access can choose."
- **The revision's answer:** "The old slice-1 gate (whole-episode rescue H and breakage B) is removed." WIN now needs "e beats each of a, b, d, r, c with paired lower bound >0 and point estimate >=10 pp."
- **Effect:** R2 predicts that every arm ties, so R2 can no longer satisfy WIN. The undefined B is gone, replaced by discordant counts reported in both directions. The cap objection is answered: about 525 episodes at a projected 6.3–10.4 GPU-h, with an R1 kill before Stage 2.

**2. What the revision adds, checked against the literature.** The new selector is "medoid of K=4 under L2", training-free. KeyStone already proposes this method:
- Its abstract: it "draws K candidate action chunks in parallel from a shared model context, clusters them in continuous action space, and returns the medoid of the largest cluster", with "no additional model".
- Its results: up to 13.3% over single-trajectory sampling, accuracy on par with model-based selectors, across VLAs and world-action models.
- Its latency reasoning is the same as K1's source (6) premise: action diffusion is memory-bandwidth bound, so K chains run in parallel at negligible cost.
- The packet does not cite KeyStone (missing in packet).
- The other arms are also published configurations:
  - continuity selection: the TeV family (arXiv:2609.39038), and VOTE (arXiv:2507.05116), which averages the agreeing candidates;
  - refinement: arXiv:2611.29383;
  - zero noise and deeper integration (NFE 16) are existing settings.

**3. New reason created by this revision** (decisive, `created by this revision`). Two changed clauses:
- "all selectors are training-free; a learned selector is a later question only if the contest shows the ceiling is high"
- "Mode-seeking selection (medoid of K=4 …) avoids them"

Together they turn the question into: which of five published recipes works best at Pi head cost? Under rule 5 that is incremental. It reverses the class from moderate (my round 1, and Codex's) to incremental.

The one Pi-specific open fact is narrow. KeyStone's "free K" premise rests on memory-bound decoding, while the candidate projects the A76 as arithmetic-bound at about 4× head time. Stage 0 measures that, but measuring it is a deployment measurement, not a research question. This is the kind of transfer the charter's project track takes ("transfer known strong methods … no novelty gate").

**4. Other objections**
- **Precision** (`still open`). The candidate concedes it: one stream resolves only effects of about 12 pp or more, and power is about 20% at the published 5–7 pp. KeyStone's "up to 13.3%" is a best case. So WIN is reachable only for an effect well above the typical published one. KILL is reachable when e ties the best rival (observed about 0 or below). The likely outcome is inconclusive, followed by a request to go over the cap. This would not block on its own in a project-track run.
- **Codex's objections:**

| Codex objection | Status |
|---|---|
| Retry headroom is not decision-level evidence | Removed |
| Rival set incomplete | Added; TeV's learned verifier is replaced by training-free continuity. Acceptable, given KeyStone's parity with model-based selectors and the unpriced TeV verifier. |
| Training not charged | Charged (none needed) |
| Paired task-level precision missing | Stated, but insufficient (above) |
| Board run of one winner cannot show the matched-cost contrast | Answered: Stage 3 runs the winner and the best rival |
| Codex's `accept_if`: a costed comparison that can change the deployment choice within the cap | Met only for effects of about 12 pp or more |

**The single objection that blocks even if the others were fixed:** the surviving question is a choice among published configurations (KeyStone medoid, VOTE/TeV continuity, refinement, zero noise, more steps). It adds no new mechanism or method, so it fails the research track's novelty bar. As a project-track item it is reasonable as designed.

```gate
gate:
- {id: "K1", verdict: REJECT, class: incremental, pattern: "peripheral", parent: "", missing: "", searched: "2026-12-13 reused (this conversation): 'test-time sampling verification small robot policy best-of-N LIBERO-Plus RoboMonkey 2026 lightweight verifier latency', 'memory-bandwidth bound action head batch candidates free best-of-N sampling edge CPU robot policy latency', 'distilled few-step flow policy sample diversity best-of-N selection small robot policy 2026'; new 2026-12-13: 'diffusion policy sample multiple action chunks select medoid consensus mode-seeking training-free robot', 'VOTE trajectory ensemble voting VLA action candidates select arXiv 2507.05116 method', fetched arXiv:2605.08638 abstract", nearest: "arXiv:2605.08638 KeyStone (abstract: 'draws K candidate action chunks in parallel from a shared model context, clusters them in continuous action space, and returns the medoid of the largest cluster - no additional model'; up to +13.3% over single-trajectory sampling, on par with model-based selectors, negligible latency because diffusion inference is memory-bandwidth bound); arXiv:2507.05116 VOTE (keep the agreeing candidates and average them); arXiv:2609.39038 TeV; arXiv:2611.29383 refinement; arXiv:2610.37196 selectable headroom; internal G-0001 graveyard, E-0031 done, E-0032 hold, G4b5 screen", shown: "Training-free medoid selection over K parallel action chunks is published and beats single sampling on VLAs/WAMs at matched-quality to learned selectors. Continuity/voting selection and refinement are published. The revision's selector, comparators and mechanism ('mode-seeking avoids low-density chunks') are therefore existing configurations.", open: "Only the deployment ordering of these published recipes at measured Pi A76 head time for one 12M NFE-4 student on Plus L10, where KeyStone's 'K is free when memory-bound' premise may fail (candidate projects arithmetic-bound, ~4x).", reason: "My round-1 reason is removed: H/B gate dropped, and WIN now needs e to beat zero-noise, NFE-matched, refinement and continuity arms, which R2 predicts tie. Deciding objection, created by this revision ('all selectors are training-free; a learned selector is a later question' + 'Mode-seeking selection (medoid of K=4 ...)'): the selector is KeyStone's published method, missing in packet, so only a choice among existing configurations survives (rule 5 -> incremental). This reverses the class from moderate. Still open, not decisive alone: one stream resolves only >=~12 pp; power ~20% at the published 5-7 pp; the likely result is inconclusive plus an over-cap extension. Codex objections: retry headroom removed; rivals added (TeV's learned verifier replaced by continuity, acceptable given KeyStone's parity with model-based selectors); training charged; resolution stated but insufficient; board stage now winner vs best rival. Single blocker if the others were fixed: no new mechanism or method beyond published recipes.", contribution: "As revised: a Pi A76 deployment ordering of KeyStone-style medoid selection, continuity voting, refinement, zero noise and deeper integration for one distilled student; incremental for the research track.", repair: "Not settled for the project track: no source measures these recipes at Pi CPU cost. Route the contest to the project track (charter 1.4: transfer of known strong methods, no novelty gate), cite KeyStone as the method and its memory-bound premise as the Stage 0 test, and size for the >=12 pp resolvable effect. For the research track, a selector whose design follows from a measured property of this student that KeyStone does not use would be needed; the tail-risk account as stated predicts the same medoid rule.", accept_if: ""}
```

```searches
searches:
- {query: "diffusion policy sample multiple action chunks select medoid consensus mode-seeking training-free robot", where: "web; arXiv abstract fetched for 2605.08638", found: ["arXiv:2605.08638 KeyStone (Geometry Guided Self-Consistency for Physical AI)", "arXiv:2606.14084 Selected Diffusion Noise", "arXiv:2510.22201 Action Coherence Guidance", "arXiv:2510.01068 General Policy Composition"], conclusion: "Training-free medoid-of-largest-cluster selection over K parallel action chunks is published (up to +13.3% over single sampling, on par with model-based selectors, negligible latency claimed because decoding is memory-bound). Edge CPU cost of K chains is unmeasured.", date: "2026-12-13", by: "claude"}
- {query: "VOTE trajectory ensemble voting VLA action candidates select arXiv 2507.05116 method", where: "web", found: ["arXiv:2507.05116 VOTE"], conclusion: "VOTE forms a committee from historical and current predictions, keeps the larger agreeing set and averages it; a continuity/consensus selector already published.", date: "2026-12-13", by: "claude"}
refs:
- {id: "arXiv:2605.08638", title: "Geometry Guided Self-Consistency for Physical AI (KeyStone)", date: "2026-05", url: "https://arxiv.org/abs/2605.08638"}
- {id: "arXiv:2606.14084", title: "Selected Diffusion Noise (SDN)", date: "2026-06", url: "https://arxiv.org/html/2606.14084"}
papers:
- {id: "arXiv:2605.08638", result: "K parallel action chunks, cluster in action space, execute medoid of largest cluster; up to +13.3% task success over single-trajectory sampling; on par with model-based selectors; negligible latency claimed (memory-bound diffusion inference); code dywsjtu/keystone", assumption: "Euclidean distance between chunks tracks physical similarity; spare compute in memory-bound decoding makes K free", endpoint: "task success across VLAs and WAMs (models not named on abstract page)", open: "arithmetic-bound edge CPUs where K is not free; distilled few-step students; Plus/PRO", added: "2026-12-13", by: "claude"}
- {id: "arXiv:2606.14084", result: "filters initial noise seeds by comparing outputs on original vs object-masked views; tested on π0 and GR00T (search summary)", assumption: "some noise seeds cause hallucinated actions", endpoint: "manipulation success", open: "edge cost; small students", added: "2026-12-13", by: "claude"}
```

Sources:
- [arXiv:2605.08638](https://arxiv.org/abs/2605.08638)
- [arXiv:2507.05116](https://arxiv.org/pdf/2507.05116)
- [arXiv:2606.14084](https://arxiv.org/html/2606.14084)
- [arXiv:2510.22201](https://arxiv.org/html/2510.22201v2)
- [arXiv:2510.01068](https://arxiv.org/html/2510.01068v2)
- [arXiv:2603.01953](https://arxiv.org/html/2603.01953v1)
- [arXiv:2606.01238](https://arxiv.org/pdf/2606.01238)
- [arXiv:2503.00339](https://arxiv.org/html/2503.00339v2)
- [arXiv:2610.09369](https://arxiv.org/pdf/2610.09369)
