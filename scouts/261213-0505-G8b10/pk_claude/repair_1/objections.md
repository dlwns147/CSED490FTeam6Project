# Objections (all gates, all rounds)

## Codex value gate, round 1 (REJECT strong)
```gate
gate:
- id: "K1"
  verdict: REJECT
  class: strong
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "2026-12-13 reused searches.jsonl queries 'arxiv 2611.03103 VLALagBench moving receptacle delay', 'VLA dynamic manipulation moving target placement velocity history anticipation action chunking moving receptacle benchmark', 'VLA moving target placement failure single-frame velocity history frames dynamic manipulation 2026', 'oracle future observation vs execution timing ablation dynamic object manipulation world model forecasting VLA conveyor', 'privileged future observation oracle ablation moving target lag compensation visuomotor policy placement moving receptacle forecast vs replanning rate 2026', and 'VLALagBench v2 lazy async release mechanism (full text, first 100k chars)'. Live 2026-12-13 queries included 'VLALagBench staleness appendix release moving surface delay formula', 'moving target robot placement phase lead visual servoing tracking error feedforward VLA after:2026-12-12', 'KRA hover placement tracking coverage 2611.41679 latency', and 'after:2026-12-12 VLA receptacle anticipatory visual servo target extrapolation moving placement'. Grepped HISTORY, experiment and claims indexes, graveyard, outcomes and literature for moving, receptacle, tracking, forecast, foresight, stale, commitment, release attempts, F3, E8 and E-0033–36."
  nearest: "arXiv:2611.03103 §4.2 and §5.1 Eq. 1, arXiv:2612.17132 App. B.5 Table 12, arXiv:2611.41679 §§3.5–4 Table 1. Internal E-0034 HOLD/inconclusive, E-0033 HOLD, E-0035 running. E-0036 status and traces missing in packet. No matching graveyard parent."
  shown: "VLALagBench π0.5 release at 10 cm/s and 200 ms improves 48.5 to 81.5 percent under lazy versus synchronous execution. Its empirical model permits speed-dependent failures at zero delay. WM4VLA fixes the frozen policy, schedule and execution horizon and obtains 47.56/55.91/60.53 percent for stale/forecast/oracle observations on Meta-World. KRA already combines kinematic forecasts and feedback correction. E-0034 establishes a dynamic placement deficit and timeout burden without identifying its cause."
  open: "Does the deployed student's pre-release tracking error retain the independently predicted v/K component when observation age changes, and does correcting that component outperform commitment or terminal-motion control at matched Pi cost on F3?"
  reason: "A controller with accurate present-position alignment and a 0.5 s release-to-contact delay needs the same 5 cm lead at 10 cm/s. Rescuing two high-retry failures and losing one success under the negative shift per ten-cell task gives F+/C/F- of 70/50/40 percent, a positive clustered lower bound and fewer retries among remaining failures. Every WIN clause fires without proportional tracking lag. Fixed latency cannot establish independence. A fixed image-shift loss cannot retire velocity feedback. The stated 0.83 throughput ratio compares against TurboVLA, while the 18 pp success gap compares against pi0.5, so the claimed throughput crossover does not follow either."
  contribution: "Establishing a predictable intrinsic tracking error in fast single-frame policies would redirect edge manipulation effort toward motion-aware control, while a valid exclusion would redirect it toward release commitment or terminal control over the tested deployment regime."
  repair: "Separate pre-release pursuit from release-to-contact motion on common states. Require the independently fitted closing-rate prediction to distinguish them across controlled observation ages at fixed dispatch and horizon, with terminal timing or relative motion independently controlled. Alternatively contest a deployable causal forecast against the strongest eligible commitment or state-coverage recipe at matched measured Pi cost on paired success and throughput, treating cause as secondary. Restrict any loss to the tested intervention and scope."
  accept_if: ""
```
## New evidence available to the repair (PI, measured after round 1; development cells, not audited)

# E-0036 probe p1 (development units; not the registered run, no result on the question)

**Fact measured:** on F3 v10, tasks 0-9 x inits 40-43 (40 cells; development inits), both arms E8 and RC with the call-1 code unchanged (rt_eval_e36.py, `--E 8 --d 2 --dauto 1 --dd_mix 0.07 --mode async --nfe 4 --recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03 --wallcap 1200`), the success at 60 s per arm and task, the release events, and seconds per episode.
**How:** run id E-0036-p1b (gs09 dlimp, GPUs 0-3 x 2 workers = 8 concurrent clients; 20 runs = task x arm, 4 episodes each, seed 8000+100*task, init0 40). The two arms of a task are consecutive runs on the same worker (same GPU and host, order alternating by task parity), not interleaved episode by episode. Raw run jsons: `results/probes/p1raw/`; `analyze.py build` output: `results/probes/p1_build/`; tables by `code/probe_p1_analyze.py`. (First launch E-0036-p1 failed before any episode: code not synced, I ran sync.sh from the wrong directory; relaunched.)

Caveats (facts about the measurement): n = 40 per arm, 4 inits per task; no bootstrap. "along" assumes the belt moves along world y with the sign of the trace's belt-velocity column at the release step; "across" = world x. Task 8 init 42 has off(tgt,rec) = 2.065 m at every release (the receptacle or object position there is far from the hand; not investigated). "Landed" = target within 0.08 m xy of the receptacle 20 steps after the release (`off20`; the 0.08 m threshold is analyze.py's descriptive one), episode ok = env success at 60 s.

## 1. Success at 60 s (F3 v10, tasks 0-9 x inits 40-43; 40 cells/arm)
| task | E8 | RC | RC-E8 | discordant cells (E8 only / RC only) |
|--|--|--|--|--|
| 0 | 3/4 | 2/4 | -0.25 | 1/0 |
| 1 | 1/4 | 1/4 | +0.00 | 0/0 |
| 2 | 2/4 | 2/4 | +0.00 | 0/0 |
| 3 | 4/4 | 3/4 | -0.25 | 1/0 |
| 4 | 0/4 | 0/4 | +0.00 | 0/0 |
| 5 | 2/4 | 2/4 | +0.00 | 0/0 |
| 6 | 1/4 | 1/4 | +0.00 | 0/0 |
| 7 | 1/4 | 2/4 | +0.25 | 0/1 |
| 8 | 3/4 | 3/4 | +0.00 | 0/0 |
| 9 | 3/4 | 3/4 | +0.00 | 0/0 |
| all | 20/40 = 0.500 | 19/40 = 0.475 | -0.025 | 2/1 |

Paired task vector RC-E8 (tasks 0-9): [-0.25, 0.0, 0.0, -0.25, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0]. Discordance rate: 3/40 = 0.075 (E8-only 2, RC-only 1). Task-cluster bootstrap not computed (probe).

Failure phase at termination (grasp/carry/place): E8: 0/0/20; RC: 0/0/21

## 2. Release events
Definitions (code/rt_eval_e36.py:748): `post` = decision whose chunk predicts gripper open (kopen) beyond the E8 executed prefix (E8 postpones it); `ext` = RC extended the prefix to the predicted open. Offsets from rel records (`hand` - `rec`, xy): along = component on belt axis y signed by the belt velocity at release (+ = hand ahead of receptacle in its direction of motion), across = x.
| arm | episodes | eps with >=1 open-beyond-prefix decision | open-beyond-prefix decisions/ep (mean) | total | eps where RC fired | RC fires total |
|--|--|--|--|--|--|--|
| E8 | 40 | 32 | 3.77 | 151 | 0 | 0 |
| RC | 40 | 32 | 3.67 | 147 | 32 | 147 |

Per task (open-beyond-prefix decisions per episode, E8 | RC; RC fires per episode):
| task | E8 post/ep | RC post/ep | RC fires/ep |
|--|--|--|--|
| 0 | 2.25 | 2.75 | 2.75 |
| 1 | 3.50 | 2.50 | 2.50 |
| 2 | 5.25 | 9.75 | 9.75 |
| 3 | 2.00 | 2.75 | 2.75 |
| 4 | 6.50 | 5.00 | 5.00 |
| 5 | 6.75 | 4.25 | 4.25 |
| 6 | 3.25 | 3.25 | 3.25 |
| 7 | 3.25 | 1.50 | 1.50 |
| 8 | 2.75 | 3.25 | 3.25 |
| 9 | 2.25 | 1.75 | 1.75 |

Releases of RC episodes at plan index beyond the E8 prefix (idx >= 9, lifted; i.e. executed through a predicted release):
| task | init | t | idx | along (m) | across (m) | off(tgt,rec) at release (m) | off20 (m) | episode ok |
|--|--|--|--|--|--|--|--|--|
| 0 | 41 | 82 | 10 | -0.123 | -0.031 | 0.080 | 0.078 | False |
| 0 | 41 | 316 | 10 | -0.064 | -0.011 | 0.077 | 0.076 | False |
| 0 | 41 | 406 | 10 | -0.055 | -0.026 | 0.088 | 0.06 | False |
| 0 | 41 | 652 | 14 | -0.087 | -0.069 | 0.083 | 0.112 | False |
| 0 | 41 | 682 | 14 | -0.086 | -0.043 | 0.084 | 0.124 | False |
| 0 | 41 | 725 | 11 | -0.106 | -0.010 | 0.114 | 0.14 | False |
| 0 | 41 | 1016 | 13 | -0.098 | -0.052 | 0.120 | 0.12 | False |
| 0 | 41 | 1083 | 11 | -0.114 | +0.116 | 0.120 | 0.12 | False |
| 0 | 42 | 85 | 13 | -0.161 | -0.043 | 0.122 | 0.1 | False |
| 0 | 42 | 167 | 10 | -0.091 | -0.026 | 0.046 | 0.049 | False |
| 1 | 40 | 113 | 9 | +0.115 | +0.022 | 0.073 | 0.073 | False |
| 1 | 40 | 652 | 13 | +0.112 | +0.049 | 0.086 | 0.087 | False |
| 1 | 40 | 807 | 11 | +0.088 | +0.049 | 0.090 | 0.09 | False |
| 1 | 42 | 113 | 9 | -0.044 | +0.001 | 0.091 | 0.083 | False |
| 1 | 42 | 886 | 13 | -0.381 | +0.112 | 0.219 | 0.219 | False |
| 1 | 43 | 147 | 11 | -0.040 | +0.009 | 0.091 | 0.089 | False |
| 1 | 43 | 213 | 10 | -0.056 | +0.001 | 0.118 | 0.116 | False |
| 2 | 42 | 209 | 11 | +0.145 | +0.056 | 0.114 | 0.128 | False |
| 2 | 42 | 371 | 10 | +0.097 | +0.084 | 0.119 | 0.118 | False |
| 2 | 42 | 734 | 13 | +0.132 | +0.118 | 0.176 | 0.167 | False |
| 2 | 42 | 975 | 9 | +0.097 | +0.087 | 0.203 | 0.203 | False |
| 2 | 42 | 1001 | 10 | +0.082 | +0.069 | 0.203 | 0.203 | False |
| 2 | 43 | 102 | 14 | +0.138 | -0.016 | 0.100 | 0.098 | False |
| 2 | 43 | 307 | 13 | +0.093 | +0.048 | 0.081 | 0.076 | False |
| 2 | 43 | 328 | 13 | +0.089 | +0.048 | 0.076 | 0.068 | False |
| 2 | 43 | 345 | 9 | +0.072 | +0.041 | 0.067 | 0.067 | False |
| 2 | 43 | 364 | 11 | +0.073 | +0.042 | 0.066 | 0.062 | False |
| 2 | 43 | 393 | 13 | +0.073 | +0.028 | 0.064 | 0.063 | False |
| 2 | 43 | 422 | 13 | +0.079 | +0.024 | 0.064 | 0.061 | False |
| 2 | 43 | 458 | 12 | +0.073 | +0.032 | 0.060 | 0.06 | False |
| 2 | 43 | 477 | 11 | +0.072 | +0.023 | 0.060 | 0.066 | False |
| 2 | 43 | 518 | 9 | +0.069 | +0.031 | 0.060 | 0.058 | False |
| 2 | 43 | 578 | 12 | +0.078 | +0.014 | 0.066 | 0.067 | False |
| 2 | 43 | 598 | 12 | +0.083 | +0.015 | 0.067 | 0.07 | False |
| 2 | 43 | 657 | 11 | +0.092 | +0.018 | 0.076 | 0.076 | False |
| 2 | 43 | 678 | 13 | +0.091 | +0.016 | 0.076 | 0.077 | False |
| 2 | 43 | 698 | 12 | +0.091 | +0.013 | 0.077 | 0.079 | False |
| 2 | 43 | 751 | 13 | +0.092 | +0.017 | 0.083 | 0.084 | False |
| 2 | 43 | 772 | 13 | +0.096 | +0.011 | 0.084 | 0.086 | False |
| 2 | 43 | 801 | 13 | +0.103 | +0.013 | 0.089 | 0.089 | False |
| 2 | 43 | 819 | 10 | +0.100 | +0.015 | 0.090 | 0.084 | False |
| 2 | 43 | 846 | 11 | +0.096 | +0.023 | 0.085 | 0.088 | False |
| 2 | 43 | 889 | 13 | +0.102 | +0.017 | 0.090 | 0.093 | False |
| 2 | 43 | 940 | 11 | +0.105 | +0.024 | 0.093 | 0.091 | False |
| 2 | 43 | 970 | 14 | +0.096 | +0.023 | 0.087 | 0.091 | False |
| 2 | 43 | 988 | 10 | +0.102 | +0.023 | 0.091 | 0.09 | False |
| 2 | 43 | 1033 | 13 | +0.099 | +0.021 | 0.088 | 0.091 | False |
| 2 | 43 | 1053 | 12 | +0.100 | +0.019 | 0.091 | 0.094 | False |
| 2 | 43 | 1097 | 12 | +0.101 | +0.024 | 0.092 | 0.093 | False |
| 2 | 43 | 1131 | 10 | +0.109 | +0.020 | 0.099 | 0.091 | False |
| 2 | 43 | 1160 | 13 | +0.097 | +0.022 | 0.089 | 0.095 | False |
| 2 | 43 | 1181 | 13 | +0.103 | +0.016 | 0.095 | None | False |
| 3 | 40 | 91 | 11 | +0.124 | -0.016 | 0.078 | 0.079 | False |
| 3 | 40 | 190 | 11 | +0.066 | +0.010 | 0.100 | 0.1 | False |
| 3 | 40 | 762 | 12 | +0.083 | +0.135 | 0.148 | 0.148 | False |
| 3 | 40 | 784 | 14 | +0.114 | +0.147 | 0.148 | 0.148 | False |
| 3 | 40 | 821 | 13 | +0.081 | +0.140 | 0.148 | 0.148 | False |
| 3 | 41 | 89 | 9 | +0.131 | -0.012 | 0.083 | 0.082 | True |
| 3 | 41 | 116 | 11 | +0.109 | -0.026 | 0.082 | 0.081 | True |
| 3 | 41 | 149 | 9 | +0.085 | -0.009 | 0.081 | 0.081 | True |
| 3 | 41 | 174 | 9 | +0.065 | +0.002 | 0.080 | 0.075 | True |
| 4 | 40 | 762 | 10 | -0.157 | +0.062 | 0.131 | 0.137 | False |
| 4 | 40 | 861 | 11 | -0.161 | +0.053 | 0.135 | 0.154 | False |
| 4 | 40 | 1080 | 11 | -0.128 | +0.027 | 0.102 | 0.128 | False |
| 4 | 41 | 565 | 13 | -0.155 | +0.042 | 0.140 | 0.137 | False |
| 4 | 41 | 619 | 14 | -0.155 | +0.022 | 0.137 | 0.135 | False |
| 4 | 41 | 1004 | 9 | -0.398 | +0.237 | 0.207 | 0.207 | False |
| 4 | 41 | 1038 | 10 | -0.400 | +0.235 | 0.207 | 0.207 | False |
| 4 | 41 | 1057 | 11 | -0.388 | +0.238 | 0.207 | 0.207 | False |
| 4 | 41 | 1116 | 11 | -0.323 | +0.232 | 0.207 | 0.207 | False |
| 4 | 41 | 1141 | 9 | -0.294 | +0.198 | 0.207 | 0.207 | False |
| 4 | 41 | 1159 | 10 | -0.293 | +0.196 | 0.207 | 0.207 | False |
| 4 | 41 | 1176 | 9 | -0.281 | +0.196 | 0.207 | 0.207 | False |
| 4 | 42 | 635 | 13 | -0.066 | +0.194 | 0.067 | 0.067 | False |
| 4 | 42 | 776 | 13 | -0.100 | +0.192 | 0.067 | 0.067 | False |
| 4 | 42 | 841 | 9 | -0.060 | +0.193 | 0.067 | 0.067 | False |
| 4 | 42 | 868 | 11 | -0.041 | +0.178 | 0.067 | 0.067 | False |
| 4 | 43 | 125 | 13 | +0.149 | -0.037 | 0.111 | 0.126 | False |
| 4 | 43 | 176 | 11 | +0.140 | -0.034 | 0.115 | 0.114 | False |
| 4 | 43 | 265 | 9 | +0.131 | -0.036 | 0.140 | 0.147 | False |
| 5 | 41 | 91 | 11 | -0.153 | -0.034 | 0.122 | 0.114 | False |
| 5 | 41 | 130 | 9 | -0.141 | -0.017 | 0.113 | 0.118 | False |
| 5 | 41 | 315 | 9 | -0.093 | -0.159 | 0.120 | 0.12 | False |
| 5 | 41 | 981 | 10 | -0.138 | -0.132 | 0.120 | 0.12 | False |
| 5 | 42 | 497 | 9 | -0.169 | +0.084 | 0.052 | 0.048 | True |
| 5 | 42 | 527 | 14 | -0.081 | +0.051 | 0.047 | 0.045 | True |
| 5 | 42 | 561 | 10 | -0.060 | +0.023 | 0.046 | 0.04 | True |
| 5 | 42 | 590 | 13 | -0.052 | +0.012 | 0.047 | 0.047 | True |
| 5 | 42 | 644 | 14 | -0.057 | -0.002 | 0.049 | 0.049 | True |
| 5 | 42 | 1033 | 13 | +0.033 | -0.009 | 0.046 | 0.039 | True |
| 5 | 43 | 93 | 13 | -0.207 | +0.135 | 0.228 | 0.415 | False |
| 5 | 43 | 322 | 13 | -0.183 | +0.380 | 0.413 | 0.413 | False |
| 5 | 43 | 814 | 12 | -0.268 | +0.293 | 0.397 | 0.394 | False |
| 5 | 43 | 857 | 11 | -0.241 | +0.254 | 0.395 | 0.395 | False |
| 5 | 43 | 932 | 11 | -0.203 | +0.219 | 0.395 | 0.395 | False |
| 6 | 40 | 108 | 12 | +0.007 | +0.016 | 0.049 | 0.048 | False |
| 6 | 41 | 109 | 13 | +0.132 | +0.004 | 0.088 | 0.07 | False |
| 6 | 41 | 126 | 9 | +0.107 | -0.019 | 0.072 | 0.042 | False |
| 6 | 41 | 688 | 12 | +0.080 | +0.100 | 0.141 | 0.122 | False |
| 6 | 41 | 892 | 12 | +0.054 | +0.087 | 0.114 | 0.111 | False |
| 6 | 41 | 1106 | 14 | -0.051 | -0.123 | 0.113 | 0.113 | False |
| 6 | 41 | 1195 | 9 | -0.094 | -0.099 | 0.113 | None | False |
| 6 | 43 | 108 | 12 | +0.095 | +0.006 | 0.048 | 0.046 | False |
| 6 | 43 | 624 | 12 | -0.117 | +0.003 | 0.040 | 0.04 | False |
| 6 | 43 | 717 | 13 | -0.147 | -0.027 | 0.040 | 0.04 | False |
| 6 | 43 | 922 | 13 | -0.141 | -0.092 | 0.040 | 0.04 | False |
| 7 | 40 | 116 | 12 | -0.052 | -0.022 | 0.098 | 0.109 | False |
| 7 | 41 | 122 | 10 | +0.105 | +0.007 | 0.064 | 0.06 | False |
| 7 | 43 | 122 | 10 | +0.097 | +0.006 | 0.055 | 0.055 | True |
| 7 | 43 | 391 | 13 | +0.034 | +0.139 | 0.106 | 0.106 | True |
| 7 | 43 | 411 | 12 | +0.040 | +0.129 | 0.106 | 0.094 | True |
| 8 | 42 | 81 | 9 | +0.024 | -1.018 | 2.065 | 2.065 | False |
| 8 | 42 | 179 | 10 | -0.031 | -1.061 | 2.065 | 2.065 | False |
| 8 | 42 | 238 | 11 | -0.021 | -1.095 | 2.065 | 2.065 | False |
| 8 | 42 | 551 | 9 | -0.027 | -0.903 | 2.065 | 2.065 | False |
| 8 | 42 | 702 | 9 | -0.061 | -0.885 | 2.065 | 2.065 | False |
| 8 | 42 | 722 | 12 | -0.018 | -0.899 | 2.065 | 2.065 | False |
| 8 | 42 | 900 | 10 | -0.044 | -1.039 | 2.065 | 2.065 | False |
| 8 | 42 | 917 | 9 | -0.066 | -1.021 | 2.065 | 2.065 | False |
| 8 | 42 | 962 | 13 | -0.045 | -1.066 | 2.065 | 2.065 | False |
| 8 | 42 | 1125 | 11 | -0.045 | -0.924 | 2.065 | 2.065 | False |
| 9 | 42 | 116 | 12 | -0.042 | -0.023 | 0.088 | 0.086 | False |
| 9 | 42 | 136 | 12 | -0.037 | -0.011 | 0.086 | 0.078 | False |
| 9 | 42 | 589 | 13 | -0.110 | -0.009 | 0.115 | 0.118 | False |
| 9 | 42 | 824 | 13 | -0.067 | -0.066 | 0.164 | 0.164 | False |
| 9 | 42 | 889 | 9 | -0.039 | -0.069 | 0.164 | 0.164 | False |

N fires with release (lifted, idx>=9): 126; median along -0.019, median |across| 0.036; off20 non-null 124; object within 0.08 m of receptacle (off20, else off at release) 41/126; episode ok after the release 13/126.

All lifted releases (any index), per arm: count/ep, share with off20<0.08, idx>=9 share
- E8: 15.8/ep; off20 known 614, <0.08: 205; idx>=9: 5
- RC: 17.6/ep; off20 known 686, <0.08: 248; idx>=9: 126

## 3. Time per episode (wall, 8 concurrent clients on GPUs 0-3 x2, 4 episodes per run)
| arm | mean s/ep (t_loop1-t_loop0 over 4 eps) | min | max |
|--|--|--|--|
| E8 | 4.9 | 0.8 | 8.0 |
| RC | 4.6 | 0.8 | 8.3 |
Whole probe: START 1797105652, EXIT 1797106003 = 351 s for 80 episodes (+ startup ~15 s per run).

## Summary of the numbers asked for
1. Success at 60 s: E8 20/40 = 0.500, RC 19/40 = 0.475, RC-E8 = -0.025; paired task vector [-0.25, 0, 0, -0.25, 0, 0, 0, +0.25, 0, 0]; discordance 3/40 = 0.075 (E8-only 2, RC-only 1). Failures are all place-phase in both arms (E8 20, RC 21).
2. Release events: 32/40 episodes (both arms) have >=1 decision whose chunk predicts open beyond the E8 prefix; 3.77 such decisions/ep on E8 (151 total, i.e. postponed), 3.67/ep on RC (147). RC fired on every one of them (147 fires in 32 episodes); 126 of the 147 led to a release at plan index 9-14 with the object lifted. At those 126 releases: median along offset -0.019 m (hand behind the receptacle in its motion on average; sign varies by task: tasks 1-3, 6 mostly +, tasks 0, 4, 5 mostly -), median |across| 0.036 m; object within 0.08 m of the receptacle 20 steps later in 41/126; the episode ended in success in 13/126 (tasks 3 i41, 5 i42, 7 i43). E8 postponed openings per episode: 3.77 on average; all 20 E8 failures end at the 1200-step cap with the gripper cycling (15.8 lifted releases/ep on E8, 17.6 on RC; E8 itself has 5 lifted releases at idx >= 9 in total).
3. Seconds per episode at 8 concurrent clients: E8 4.9 s, RC 4.6 s wall (loop only; per-run range 0.8-8.3 s/ep); whole probe 351 s for 80 episodes incl. ~15 s startup per run.

status: probed
