# E-0059 p3 part 3: read the reset-check outputs (gs09 reset_*.jsonl copied to results/probes/p3/reset_all.jsonl)
import json,collections,numpy as np
P='experiments/E-0059/results/probes/'; R=[json.loads(l) for l in open(P+'p3/reset_all.jsonl')]; out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
cells=json.load(open('experiments/E-0059/results/cells_d1.json'))['panel210']; done={(r['task'],r['init']) for r in R}
pr(f'- panel cells reset in the simulator without a policy: {len(R)} of {len(cells)}; reset ok {sum(r["reset_ok"] for r in R)}; errors {[ (r["task"],r["err"]) for r in R if not r["reset_ok"]][:3]}')
ok=[r for r in R if r['reset_ok']]
pr(f'- second reset of the same cell in the same env identical (max abs diff of arm joints, gripper, object positions): max {max(r["repeat_diff"] for r in ok):.1e}; scene vector length {sorted({r["dim"] for r in ok})}')
cmp_=[r for r in ok if r['min_diff_to_used'] is not None]
pr(f'- cells whose variant has a stored use at another init: {len(cmp_)}; smallest max-abs scene difference to any of those scenes: {min(r["min_diff_to_used"] for r in cmp_):.4f} m / rad (median {np.median([r["min_diff_to_used"] for r in cmp_]):.4f}); cells with an identical scene (<1e-6): {sum(r["min_diff_to_used"]<1e-6 for r in cmp_)}')
sh=collections.Counter(r['vec_sha'] for r in ok); pr(f'- distinct scene hashes among the {len(ok)} cells: {len(sh)} (cells sharing a scene share (base task, init): distinct (base, init) in the list {len({(r["base"],r["init"]) for r in ok})})')
pr('- by family (cells reset / ok / with earlier-use comparison): '+', '.join(f'{f} {sum(r["family"]==f for r in R)}/{sum(r["family"]==f and r["reset_ok"] for r in R)}/{sum(r["family"]==f and r["min_diff_to_used"] is not None for r in ok)}' for f in sorted({r["family"] for r in R})))
miss=[(c['task'],c['init']) for c in cells if (c['task'],c['init']) not in done]; pr(f'- cells not yet reset: {len(miss)}')
open(P+'p3_resetall.md','w').write('\n'.join(out)); print('\n'.join(out))
