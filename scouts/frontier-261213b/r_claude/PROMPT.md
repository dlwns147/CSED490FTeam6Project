# Literature reader: extend the project's map of recent papers

Read-only: do not run code or write files; search the web. Your final message is the whole answer. Files here:
`CHARTER.md` (the field) and `literature.md` (the papers already in the map for your areas and the searches already
made). Do not propose research questions; return evidence only.
Use the paper ids and dated queries already in the map to skip known work; for each contender open its method,
comparison table, setup and limitations passages (not the whole paper) and follow stronger rivals it cites; record
the passage location and setting as you go. Stop on a contender once its decisive passage is read.

**Frontier mode** (the line at the end says "frontier"): do not start from areas. For each goal in CHARTER.md (its
metric and matched cost), find the methods that work best **now**: search through today, newest first (arXiv, main
venues, leaderboards, code releases), and rank them by the goal's metric at comparable cost (for an understanding, theory or measurement goal: the
strongest accounts or results, ranked by their evidence, and the test or observation that could change them), with numbers and the
setting they were measured in; follow each one's comparisons to anything stronger. For the top methods give what
limits them (a reported failure, an assumption, a case they skip, an untested explanation, with the passage), the
strongest rival account of why the best one works, and what no method does yet. Fill
`templates/frontier.md` (it is in this folder) as a ```frontier block (markdown inside; `Refreshed:` = today; the Rank cell starts with its number, a qualifier may follow), then
the searches block with every cited paper in `papers`.

Otherwise (areas mode): survey the areas named at the end: papers of the last 12-18 months, newest first (arXiv, main venues, their code
and limitations sections), skipping the ids already in `literature.md`. Follow citations to the strongest rival of
each main result. Aim for at least 10 new papers, fewer if the areas are thin; say so. For each paper record the
main result with numbers, what it assumes, the endpoint and units, what it leaves open (a limitation, a failed case,
an untested explanation), and which papers it contradicts. Quote or point to the passage; mark what you could not
verify.
```searches
searches:
- {query: "...", where: "arXiv / OpenReview / ...", hits: ["arXiv:2601.00001 Title"], open: "what they leave open"}
refs:
- {id: "arXiv:2601.00001", title: "the exact title you saw", url: "...", checked: "YYYY-MM-DD"}
papers:
- {id: "arXiv:2601.00001", title: "...", date: "YYYY-MM", result: "...", assumption: "...", endpoint: "...", open: "...", contradicts: ""}
```

The project: a robot manipulation policy deployed fully on a Raspberry Pi 5 (Cortex-A76 CPU) + Hailo-8L NPU (13 TOPS int8): a 9.5M int8 CNN image encoder on the NPU and a 12M flow-matching action head on the Pi CPU, 27-32 ms per decision, distilled from pi0.5, evaluated on LIBERO / LIBERO-Plus / LIBERO-PRO and dynamic variants in sim and on the real board. frontier_current.md is the frontier written earlier today; it has no section for Pi-class deployment as such. User request (G-9): find the newest and best research for Pi-class environments and its gaps.

Write a NEW first section "Goal P: Pi-class deployment (edge CPU / NPU / microcontroller-class or Jetson-Nano-class compute, small robot policies)". Search through 2026-12-13, newest first. Cover at least:
- robot policies or VLAs that run fully on a Raspberry Pi, phone SoC, Coral / Hailo / other NPUs, Jetson Orin Nano or smaller, or a laptop CPU: their task success, benchmark, latency, energy, parameter count, quantization;
- methods for making policies run on such devices: distillation into small students, int8 / int4 quantization of encoders and action heads, NPU compilation limits, few-step flow / consistency heads, token / frame caching, early exit, model splitting between NPU and CPU;
- what limits each (with the passage) and what no method does yet at Pi-class cost (e.g. robustness benchmarks, dynamic tasks, language, energy, real-board repeatability).
Rank within comparable settings; mark proxies; give paper ids, dates, numbers, cost, code. Then refresh the other sections only where you find something new.

frontier
