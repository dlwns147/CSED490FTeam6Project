# E-0058 p6: rules fixed before the run (2026-12-19 18:20), plan 1219-1811-D2 S1
They add to results/p5_protocol.md (third version) and replace only its sentence that stops the part when five default starts differ: they did (results/probes/p5.md, 20 of 20 requests, up to 4.1e-3).
1. Host: one Slurm RTX 3090, the GPU exclusive, one-minute host load noted at each start. All starts of rules 2 to 6 on the same physical node and GPU. If the node is lost, everything starts anew.
2. Reference: the first start of the official direct path at default settings with an empty compile cache that ends without an error. It is designated before any output is compared with anything. p5's starts are not candidates: they ran on another host. Saved: compiled program cache, the tensors after preprocessing, the injected noise, the 20 chunks, the fixed-delay traces on (task 8, init 47) and (task 9, init 10).
3. Repair: one configuration only: the compile cache of the reference start is kept and every later start loads it. No other flag. The cache is proven to be loaded (hit logged, no recompilation).
4. Order: the request with the largest spread in p5 first; then all 20, direct and served, each in two new starts; then the two traces.
5. Pass: preprocessed tensors and noise bit-equal, chunks bit-equal to the reference, traces equal in every applied action and scorer event. One miss: the repair has failed; no second configuration.
6. Tensors or noise unequal at the boundary: report which; the input path is the fault, not the execution.
7. Scorer: a stay is broken by any contact of the bowl with a body other than the plate (hand, table, fixture, other objects). All nine fixtures and the arithmetic must pass, in a copy of recv.py inside E-0058.
8. Audit of old runs (E-0043 panels and E-0058 p4): where the log holds the contacts, score anew and report success, charged seconds and completions per minute by arm and task beside the old values; where it does not, say so and count. It decides nothing.
9. What a pass means: one qualified execution of the official policy. It does not describe the spread between default starts; that spread (p5) is reported beside every pi0.5 number.
