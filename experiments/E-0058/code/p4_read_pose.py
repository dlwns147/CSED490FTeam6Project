# p4 Part 2 read-out (run on gs09): runner's poses at the first control step against the release env's settled poses (p2b/relegl_t*.json = 2.3.7, hardware EGL) and our stack's settled poses (p2b/ours_t*.json = 3.8.1).
import json, numpy as np, sys
D = '/SSD/dl_imp_vla/work/E-0058'; CELLS = [(2,27),(2,10),(2,11),(8,4),(8,47),(8,10),(6,10),(6,11),(9,10),(9,11)]; out = {}; fails = {}; FIX = ('flat_stove_1', 'wooden_cabinet_1')  # fixtures: placed from the reset seed (runner seed 43000+..., evaluator seed 7), not by the stack; reported apart
for t in (2, 6, 8, 9):
    rel = json.load(open(f'{D}/p2b/relegl_t{t}.json'))['units']; ours = json.load(open(f'{D}/p2b/ours_t{t}.json'))['units']
    rows = {}
    for l in open(f'{D}/p4/pose/poses_t{t}.jsonl'):
        r = json.loads(l); rows[r['init']] = r
    res = {}
    for i in range(50):
        if i not in rows: res[i] = None; continue
        r = rows[i]; g = lambda a, b: {n: 100 * float(np.linalg.norm(np.array(a[n][:3]) - np.array(b[n][:3]))) for n in b if n in a}
        d_rel0 = g(r['t0'], rel[str(i)]['p1']); d_ours0 = g(r['t0'], ours[str(i)]['p1']); d_rel1 = g(r['t1'], rel[str(i)]['p1'])
        mv = {n: 100 * float(np.linalg.norm(np.array(r['t1'][n][:3]) - np.array(r['t0'][n][:3]))) for n in r['t0']}
        res[i] = dict(max_rel_t0=max(v for n, v in d_rel0.items() if n not in FIX), arg_rel_t0=max((n for n in d_rel0 if n not in FIX), key=d_rel0.get), max_ours_t0=max(v for n, v in d_ours0.items() if n not in FIX), fix_rel_t0=max(d_rel0.get(n, 0) for n in FIX), fix_ours_t0=max(d_ours0.get(n, 0) for n in FIX), max_rel_t1_nonplate=max(v for n, v in d_rel1.items() if 'plate' not in n and n not in FIX), moved_t1=max(mv.values()), moved_arg=max(mv, key=mv.get), n_bodies=len(d_rel0))
    out[t] = res; ok = [i for i in range(50) if res[i] and res[i]['max_rel_t0'] <= 1.0]; bad = [i for i in range(50) if res[i] and res[i]['max_rel_t0'] > 1.0]; none = [i for i in range(50) if res[i] is None]
    fails[t] = dict(pass_inits=ok, fail_inits=bad, missing=none)
    print(f'task {t}: logged {50-len(none)} of 50; pass (no object > 1 cm from the release env settled pose at the runner\'s first control step): {len(ok)}; fail {bad}; missing {none}')
    print(f'   fixtures (stove, cabinet) vs release: max {max(r["fix_rel_t0"] for r in res.values() if r):.2f} cm, vs our settled {max(r["fix_ours_t0"] for r in res.values() if r):.2f} cm')
    print(f'   runner t0 vs OUR settled (3.8.1): max over inits {max(r["max_ours_t0"] for r in res.values() if r):.4f} cm; runner t0 vs release: max {max(r["max_rel_t0"] for r in res.values() if r):.2f} cm (inits >0.1 cm: {[ (i, round(r["max_rel_t0"],2), r["arg_rel_t0"]) for i,r in res.items() if r and r["max_rel_t0"]>0.1]})')
    print(f'   after the first control step: largest body move over inits {max(r["moved_t1"] for r in res.values() if r):.3f} cm ({set(r["moved_arg"] for r in res.values() if r)}); non-plate objects vs release at t1: max {max(r["max_rel_t1_nonplate"] for r in res.values() if r):.2f} cm')
print('ten cells:'); [print('  ', c, None if not out[c[0]][c[1]] else {k: (round(v, 3) if isinstance(v, float) else v) for k, v in out[c[0]][c[1]].items()}) for c in CELLS]
json.dump(dict(per_unit={str(t): out[t] for t in out}, lists=fails), open(f'{D}/p4/pose_read.json', 'w'))
