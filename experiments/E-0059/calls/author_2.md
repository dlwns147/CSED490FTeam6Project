```json
{
  "edits": [
    {
      "old": "- Claim:",
      "new": "- Claim: Higher completion throughput under the static Pi contract, with no demonstrated loss in 280-action success. A throughput win leaves success noninferiority and the contribution of better action choices unresolved."
    },
    {
      "old": "→ accept D1 for the registered scope. If the success estimate is negative with an inactive veto, report that deficit as unresolved.",
      "new": "→ record a throughput win under the static Pi contract with no demonstrated success loss. Report the success estimate and both intervals. Success noninferiority remains unresolved, including when the estimate is negative and the veto is inactive."
    },
    {
      "old": "Set `accept_d1=1` only on the audited S3 win and `reject_d1=1` only on a valid S3 success veto or confirmed throughput non-superiority.",
      "new": "Set `static_pi_throughput_win_no_demonstrated_success_loss=1` only on the audited S3 win. Give the accepted claim that same scope in the verdict JSON and record success noninferiority as unresolved. Set `reject_d1=1` only on a valid S3 success veto or confirmed throughput non-superiority."
    },
    {
      "old": "- {role: win, metric: accept_d1, group: board, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze_e0059_throughput.py}",
      "new": "- {role: win, metric: static_pi_throughput_win_no_demonstrated_success_loss, group: board, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze_e0059_throughput.py}"
    },
    {
      "old": "The curve and alternate charge are descriptive. Retain the archived LIBERO-10, swapped-position and moving-plate weaknesses in their original settings.",
      "new": "The curve and alternate charge are descriptive. Also split the log rate ratio into descriptive contributions from success fraction, actions per success and ticks per action. From the same family-weighted rows, let `p` be success fraction, `a` be weighted successful actions divided by weighted successes, and `k` be weighted successful ticks divided by weighted successful actions. Evaluate `log(60p / (0.05pak + 60(1−p)))`, replacing the rival's values with ours in the order `p`, `a`, `k`. Report each increment so the three terms sum to the log rate ratio with the 60 s failure charge. Report the split as undefined if either arm has zero successes. Retain the archived LIBERO-10, swapped-position and moving-plate weaknesses in their original settings."
    },
    {
      "old": "The records do not establish an 80%-power minimum detectable throughput ratio for 70 pairs.",
      "new": "The 80%-power minimum detectable throughput ratio for 70 pairs is pending p9."
    },
    {
      "old": "- Probes needed: none. P5–p8 supply the qualification evidence. Scorer fixtures and the launch preflight remain required.",
      "new": "- Probes needed: p9 is in progress. Resample 70 archived g379/g359 pairs, one per family × base-task stratum, and apply both registered cluster bootstraps. Report the 5th percentile of the smaller of the two lower bounds and the throughput ratio at which both lower bounds exceed 1 in 80% of resampled panels. P5–p8 supply the qualification evidence. Scorer fixtures and the launch preflight remain required."
    }
  ],
  "dispositions": [
    "- Review 1 issue 1: accepted — A negative but unvetoed success estimate is reachable. The Claim, decision table, verdict record and win rule now describe the static Pi throughput win and leave success noninferiority unresolved.",
    "- Review 1 issue 2: accepted — The same win can arise from fewer actions or fewer ticks per action. Claim limits the attribution, and Breakdown adds the descriptive decomposition from existing rows.",
    "- Review 1 issue 3: measure — p9"
  ]
}
```