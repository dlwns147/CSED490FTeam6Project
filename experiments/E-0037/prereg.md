# E-0037 — Anatomy of F3 place failures (measurement, no verdict)

- Id: E-0037
- Track: research input (G-8; batches 9-10 dry on D2 for the same missing fact). Type: measurement / feasibility count; no win or kill rows; `audit: not run: nothing rests on it` until a prereg cites a number, which is then verified from its retained inputs.
- Why: both gates and the Codex scout of batches 9-10 rejected or dropped D2 candidates because the damaged population is unmeasured: which F3 place failures are pursuit error while the receptacle moves, which happen at reversals or rests, how release-to-contact motion moves the object, and what pi0.5 does differently on the same cells.
- Inputs: experiments/E-0034/results/raw (OURS, TV, PI0 per-episode logs, F3 v10 and F2 d8t, stage-S seeds), experiments/E-0036/results (probe p1 traces with release records, 40 development cells, E8 and RC), experiments/E-0035 base / N results when complete.
- Measure (per arm: ours E8, pi0.5, TurboVLA where traces allow; per task):
  1. Place-phase timeline per episode: hand-to-receptacle offset along / across the receptacle velocity over time; receptacle state (moving, reversing, at rest); whether the offset scales with receptacle speed (lag) or not.
  2. Releases: count per episode; receptacle state at each release; offset at release; object landing offset at contact (release-to-contact displacement) vs offset at release.
  3. Opportunity: share of failures in which the receptacle rested (2 s endpoint) during the place phase, and what the head did then.
  4. Successes: receptacle state at the successful release (moving vs at rest), per arm. Does pi0.5 succeed mostly at rests (waiting) or while moving (leading)?
  5. Data gaps: which of these the logs cannot give; if needed, re-run at most 40 development cells (inits 40-43) per arm with full pose logging on gs09 (<= 1 GPU-h), never stage-S or registered-panel cells.
- Output: results/anatomy.md (tables per arm x task, 3 quoted episode timelines per arm), results/anatomy.json.
- Budget: <= 1 GPU-h, executor $5, readable within 2 h.
