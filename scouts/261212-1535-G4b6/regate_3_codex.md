**K1 — PASS for the primary deployment question, moderate value.** The earlier PARK asked, “Can the independent board passes that fit within 12 board-hours resolve the registered one-sided retirement decision on the 210 fixed cells?” The revision answers with “one fresh board pass (+ g339 as first draw) and >=8 fresh sim draws per cell,” projecting a 95% upper endpoint of about 0.013 under zero shift, against a retirement threshold of 0.030. The fresh board pass is estimated at 4.7–6.9 hours. This clears the stated feasibility gate. I use the appended eight-draw screen for this judgment; the older four-draw paragraph gives a different precision projection. The archive estimates are author-reported, and g339 must qualify as an independent first draw on the registered cells.

**The archived result favors a small shift, but leaves the deployment decision open.** On the 133 overlapping cells, the other gate’s own plug-in calculation gives \(S \approx 0.0785 - 0.5d_{ff}\), where \(d_{ff}\) is fresh fp–fp discordance on those cells. If \(d_{ff}=0.143\), the estimate is 0.007. If \(d_{ff}=0.077\), it is 0.040. Computing \(d_{ff}\) from the planned GPU draws is a worthwhile first step. A near-zero point estimate on 133 cells supplies neither the upper confidence bound nor the within-board comparison on the other 77 cells needed to qualify the full panel. C-0028 measured 28 realized disagreements. The revised test asks how much the underlying success probabilities differ after accounting for variation on **both** platforms.

The published comparisons also leave that decision open. The local Kang record compares two Hailo-8 calibration artifacts on 1,024 paired FetchReach starts. Its 96.6% versus 21.4% result establishes that calibration choice *can* matter. VLAQuantBench compares disjoint calibration draws at fixed W4A4 over 200 simulated LIBERO-Spatial episodes and reports aggregate success. Neither supplies a board–fp probability-shift bound for the BCall controller on the 210 Plus cells at Pi deployment timing. The resulting choice is concrete but local: whether fp simulation can qualify this panel at the declared tolerance or whether this controller requires device-specific evaluation. [VLAQuantBench, Appendix C, Table 16](https://arxiv.org/html/2609.25376#A3)

**The other gate’s concentration objection stands.** A probability shift of 0.5 on 21 cells and zero elsewhere gives \(S=0.025\), inside the retirement tolerance. KILL therefore supports only a panel-wide RMS bound of \(\sqrt{0.03}\approx0.173\). It cannot classify the 28 historical flips as random or qualify a high-error subset. Initial-frame feature error has no registered decision rule in this revision and earns no mechanism credit. A calibration-aware student contest would answer a separate method question. Likewise, action agreement on logged observations leaves a stale-action handoff as a rival, so the residual should be reported as *board execution*. The A/B comparison measures sensitivity to the tested calibration pair. E-0027’s audited result is teacher overlap on Robot-init failures; its reported rerun smoke observation supplies no BCall variance estimate.

```gate
gate:
- id: "K1"
  verdict: PASS
  class: moderate
  pattern: ""
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused the same-day searches on embedded int8 board–sim discrepancies, fresh-noise per-episode disagreement, disjoint calibration draws, and fixed-observation replay versus closed-loop timing. Revision 3 adds an internal archive feasibility screen and a competing interpretation of it. Neither introduces a new external method or setting requiring another literature search."
  nearest: "C-0028 open, 28/210 realized disagreements; C-0001 supported, aggregate board−sim −1.0 pp; g339 archive screen, 19/133 board-repeat disagreements; E-0027 audited hold on teacher overlap. NeurIPS2026-WS-170031, local map entry 82, paired calibration artifacts on FetchReach. arXiv:2609.25376, Appendix C Table 16, fixed-W4A4 simulated calibration-set comparisons."
  shown: "The 133-cell archive favors the chaos rival if fp repeat discordance is close to board repeat discordance. Kang establishes possible calibration sensitivity on a different controller and comparator. Neither supplies the direct 210-cell board–fp RMS bound. The appended screen projects an upper endpoint near 0.013 under zero shift with two eligible board draws, including g339, and at least eight fresh fp draws."
  open: "On all 210 prespecified cells, does direct S(board-A,fp) meet the material-shift WIN rule, or is its 95% upper endpoint below 0.030? Component shifts and their signed interaction can reveal cancellation. Feature-error concentration, a timing-specific cause, and sensitivity beyond the tested calibration pair remain open."
  reason: "The archive resolves the prior in-budget precision objection at screening level. The expected KILL is a prediction, and the available 133-cell comparison cannot establish the full-panel retirement bound. The direct endpoint survives both earlier counterexamples: an isolated loss under B and cancellation between emulated numerics and board execution."
  contribution: "A material direct shift requires device-specific qualification for this controller; a sufficiently tight upper bound permits fp substitution for the tested artifact and 210-cell panel at the declared RMS tolerance."
  repair: ""
```

```searches
searches: []
refs: []
papers: []
```