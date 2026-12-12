**Yes. g380 counts as three fresh Pi-served repeats under the registered rule. The corrected verdict is `hold`.** I misread `npu=0` and `dev=cuda:N` as evidence that the GPU served the policy. Those fields describe the scene host and its local configuration. I withdraw the deployment-identity finding.

The packet reports nonempty `pi_ms` traces in **180 of 180 g380 episodes**. The sampled g380 episode records `policy=pi`, the BCall checkpoint, both remote-routing keys, and ten per-decision timing rows. The audited g379 board episode has the same routing keys and four-component timing structure despite also recording `npu=0` and a CUDA device. Across the six decisions shown for each run, the fourth timing component spans **69.5–88.2 ms for g380** and **67.4–81.6 ms for g379**. This combination is sufficient evidence of Pi service for the registered comparison. I inspected the paired excerpts and the packet’s coverage count. A Pi-server log joining each request ID to the loaded checkpoint and Hailo artifact would strengthen independent attribution. Its absence does not block the result. [Header and timing comparison](recheck_1/header_compare.txt)

| Fresh seed | Language | Robot-init | Language minus Robot-init |
|---|---:|---:|---:|
| 5101 | 22/30 | 22/30 | 0 |
| 5207 | 23/30 | 22/30 | +1 |
| 5349 | 23/30 | 19/30 | +4 |

The **instability gate fails** because the minimum gap was exactly zero. Individual cells reversed often enough to move the gap by four placements, but Robot-init never led. The **reproducible-gap gate also fails** because seed 5101 tied and the mean gap of **+1.67 placements** has a paired-seed 95% *t* interval of **[−3.50, +6.84]**. The hold is therefore a scored outcome from three complete blocks. It preserves C-0042 and the original C-0027 observation. [Registered decision rule](experiments/E-0025/prereg.md) · [Placement rows](experiments/E-0025/results/per_unit.jsonl)

```audit
pass: true
verdict: hold
interval: "Mean Language-minus-Robot-init gap +1.67 placements per 30-cell family panel; paired-seed 95% t interval [-3.50, +6.84], df=2."
full_run_verified: true
scope: "Across three fresh Pi-served BCall repeats on the fixed Language and Robot-init panels, Language tied once and led twice. Neither registered directional conclusion was established. Preserve C-0042 and the original C-0027 observation."
published: []
blocking: []
nonblocking: []
```