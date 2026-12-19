# E-0058 p5 Part 2: exposure and capacity of two disjoint 10-unit panels per task (tasks 2, 6, 8, 9) from the stored inventory (results/inventory.json) and p4's movable-object geometry failures (results/probes/p4.md Part 2a).
# Reading A: exclude declared training inits (0-1, 20-29), the rehearsal units (8,47), (9,10) and p4 geometry failures. Reading B: A and also every init the inventory records under an E-0043 pilot / p1 / dry (selection or development use).
import json
inv = json.load(open('results/inventory.json')); TRAIN = set(range(0, 2)) | set(range(20, 30)); REH = {8: 47, 9: 10}; GF = {2: {18, 27}, 6: set(), 8: {3, 4, 33, 46, 47}, 9: set()}; SEL = ('E-0043:pilot', 'E-0043:p1', 'E-0043:dry'); out = {}
for t in (2, 6, 8, 9):
    used = inv[str(t)]['used']; A = [i for i in range(50) if i not in TRAIN and i != REH.get(t) and i not in GF[t]]; B = [i for i in A if not any(s in used.get(str(i), []) for s in SEL)]
    out[t] = dict(n_A=len(A), n_A_never_used=sum(str(i) not in used for i in A), n_A_reused=sum(str(i) in used for i in A), n_B=len(B), n_B_never_used=sum(str(i) not in used for i in B), n_B_reused=sum(str(i) in used for i in B), need=20, A_ok=len(A) >= 20, B_ok=len(B) >= 20,
                  A=A, B=B, reused_sources_A={i: used[str(i)] for i in A if str(i) in used}, never_used_A=[i for i in A if str(i) not in used])
json.dump(out, open('results/probes/p5_data/capacity.json', 'w'), indent=1)
for t, r in out.items(): print(t, {k: r[k] for k in ('n_A', 'n_A_never_used', 'n_A_reused', 'n_B', 'n_B_never_used', 'A_ok', 'B_ok')}, 'never used:', r['never_used_A'])
