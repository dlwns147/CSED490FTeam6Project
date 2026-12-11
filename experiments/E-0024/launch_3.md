```launch
ok_to_launch: false
code_sha256: d416873aca3ebda4a6af939b9a76b7a2221ed8bf066785568e24de5a7da877d6
issues:
- {where: "code/run_panel.py:trace_status", registered: "Validate traces against the recorded episode length. Retain placement for a genuinely short episode and mark its incomplete opening inconclusive.", computed: "The validator compares the three trace lengths with each other but never checks the recorded episode length r['t']. The passing early-termination test demonstrates the gap: its fixture records t=80 and saves only six steps in each trace.", flip: "Resume skips a truncated 80-step rollout, and finalization accepts its placement while treating the missing opening steps as a genuine early termination.", fix: "Require len(tr) and len(tr2) to equal r['t'], and len(tr3) to equal min(r['t'], 40). Test both cases: six saved steps with t=6 must retain placement; the same traces with t=80 must fail resume and finalization."}
```