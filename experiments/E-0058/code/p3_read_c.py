# p3 Part C read-out: E-0041 scripted gates (g381 vs g237) and our head on clean Spatial (h381 vs h237), per task, paired per unit.
import json, glob, os, sys
W = '/SSD/dl_imp_vla/work/E-0058/c41'; out = {}
for arm in ('g381', 'g237', 'g337'):
    f = f'{W}/{arm}/gates.json'
    if os.path.exists(f):
        d = json.load(open(f)); out[arm] = dict(g1_pooled=d['g1_pooled'], g1_pass=d['g1_pass'], g2_pass=d['g2_pass'], g1={m: {k: v[k] for k in ('n', 'ok', 'stay', 'launch', 'pen_over2')} for m, v in d['g1'].items()},
            g2={m: {n: z for n, z in v.items()} for m, v in d['g2'].items()})
        print(arm, json.dumps(out[arm])[:1500])
H = {}
for arm in ('h381', 'h237', 'h337'):
    for f in sorted(glob.glob(f'{W}/head_{arm}/OURS_s0_t*_i10.json')):
        t = int(f.split('_t')[1].split('_')[0]); d = json.load(open(f))
        for r in d['rows']: H[(arm, t, r['ep'])] = (bool(r['ok']), r.get('t_ok'), r.get('t_lift'), r.get('dmin'), (r.get('first_close') or {}).get('obj') if isinstance(r.get('first_close'), dict) else None, d['runtime'].get('mujoco') if isinstance(d.get('runtime'), dict) else None)
print('task | h381 ok/5 | h237 ok/5 | h337 ok/5 | per unit (h381 ok,t_ok | h237 ok,t_ok | h337 ok,t_ok)')
T = [0, 0, 0]
for t in range(10):
    a = [H.get(('h381', t, e)) for e in range(5)]; b = [H.get(('h237', t, e)) for e in range(5)]; c3 = [H.get(('h337', t, e)) for e in range(5)]
    sa = sum(x[0] for x in a if x); sb = sum(x[0] for x in b if x); sc = sum(x[0] for x in c3 if x); T[0] += sa; T[1] += sb; T[2] += sc
    print(t, f'{sa}/{sum(x is not None for x in a)}', f'{sb}/{sum(x is not None for x in b)}', f'{sc}/{sum(x is not None for x in c3)}', ' ; '.join(f'{x[0]*1},{x[1]}|{y[0]*1},{y[1]}|{z[0]*1},{z[1]}' if x and y and z else '-' for x, y, z in zip(a, b, c3)))
print('total', T, 'mujoco in rows:', {v[5] for v in H.values()})
json.dump({'|'.join(map(str, k)): v for k, v in H.items()}, open(f'{W}/p3_head_units.json', 'w'))
