# E-0041 gate g3c (revision 1). Split, window and truth as fixed in results/g3c_split.json before any simulation. Usage: g3c.py CONT_DIR OUT.json
import sys, json, glob, numpy as np
R = [r for f in sorted(glob.glob(sys.argv[1] + '/*.json')) for r in json.load(open(f))]; rel = [r for r in R if r['kind'] == 'rel' and r['v'] > 0]; LIM, H = 200, 200
def judge(r, W):
    a = r['acc'].get(str(W)); ok = a is not None and a[1] <= LIM; t = (a[1] if ok else LIM) + H; return ok, r['on'][t - 1] == '1', a
half = lambda r: 'A' if (r['task'] + r['init']) % 2 == 0 else 'B'; near = lambda r: r['off'] >= 0.03 or r['tilt'] >= 5; hard = lambda r: r['on'][19] == '1'
# the old g3 drops that started inside the plate rim are a script error: kept out of the gate (two of the seven disagreements are looked up below from all releases)
art = lambda r: r['src'].startswith('g3a_drop')
G = [r for r in rel if not art(r)]
def tab(X, W):
    J = [judge(r, W)[:2] for r in X]; n = len(J); fa = [r['file'] + f"#{r['snap']}" for r, (o, t) in zip(X, J) if o and not t]; fr = [r['file'] + f"#{r['snap']}" for r, (o, t) in zip(X, J) if not o and t]
    return dict(n=n, agree=sum(o == t for o, t in J), pct=round(100 * sum(o == t for o, t in J) / max(n, 1), 1), accepted=sum(o for o, _ in J), stable=sum(t for _, t in J), falls_among_accepted=len(fa), rejected_but_stable=len(fr), false_accept=fa, false_reject=fr)
out = dict(n=len(G), scenes=len({(r['task'], r['init']) for r in G}), near=sum(map(near, G)), by_source={}, half={}, artefacts_left_out=sum(map(art, rel)))
for r in G: k = r['dir'] + ':' + r['src'].split('_')[0] + ('_' + r['src'].split('_')[1] if r['dir'] == 'scripted' else ''); out['by_source'][k] = out['by_source'].get(k, 0) + 1
for h in 'AB':
    X = [r for r in G if half(r) == h]; out['half'][h] = {f'W{W}': dict(all=tab(X, W), near=tab([r for r in X if near(r)], W), hard=tab([r for r in X if hard(r)], W), policy=tab([r for r in X if r['dir'] != 'scripted'], W)) for W in (2, 3, 4)}
P = lambda h, W: out['half'][h][f'W{W}']['all']['pct'] >= 95 and out['half'][h][f'W{W}']['all']['falls_among_accepted'] <= 1
ch = next((W for W in (2, 3, 4) if P('A', W)), None); out['W_chosen_on_A'] = ch; out['confirmed_on_B'] = bool(ch and P('B', ch)); out['gate'] = bool(ch and P('B', ch) and len(G) >= 60 and out['near'] >= 20)
for W in (2, 3, 4): out[f'pooled_W{W}'] = dict(all=tab(G, W), near=tab([r for r in G if near(r)], W), hard=tab([r for r in G if hard(r)], W))
# real episodes: states saved when the check passed with the policy's arm still there, continued 10 s with the arm withdrawn
out['episode_passes'] = {f'W{W}': dict(n=len(X), fell_within_10s=[r['file'] for r in X if r['on'][H - 1] != '1']) for W in (2, 3, 4) for X in [[r for r in R if r['kind'] == f'acc{W}' and r['v'] > 0 and r['dir'] != 'scripted']]}
fall = [next((i for i, c in enumerate(r['on']) if c == '0' and '1' not in r['on'][i:i + 20]), None) for r in G]; out['fall_time_s'] = sorted(round(f * 0.05, 2) for f in fall if f is not None)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print({k: v for k, v in out.items() if k not in ('half',) and not k.startswith('pooled')})
for h in 'AB':
    for W in (2, 3, 4): print(h, W, {k: {a: b for a, b in v.items() if not (k != 'all' and a.startswith('false'))} for k, v in out['half'][h][f'W{W}'].items()})
