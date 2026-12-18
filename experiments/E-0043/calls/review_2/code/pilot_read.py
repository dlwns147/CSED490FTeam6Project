# Reads the checkpoint pilot (launch.sh pilot --pilot 1): released TurboVLA (files TV_*) against TurboVLA-BC (files TVX_*), 3 off-panel units per task, moving plate, Pi delay. Writes results/pilot_tv.json. Same success and episode time as analyze.py.
import collections, glob, json, os, re
D = '/SSD/dl_imp_vla/work/E-0043/out/pilot/'; H = os.path.dirname(os.path.abspath(__file__)); q = collections.defaultdict(dict); dl = collections.Counter()
for f in sorted(glob.glob(D + 'TV*_mov_*.json')):
    d = json.load(open(f)); g = d['args']; k = g['rck'].split('@')[0]; assert (g['arm'], k) in (('TV', 'rel'), ('TVX', 'bc')) and g['v'] == 10
    for r in d['rows']:
        a = r['stay']['acc'].get('3'); ok = bool(r['ok']) and a is not None and a[0] <= 1200; su = r['m']['suc']; dl.update(b - x for x, b in r['m']['arr'])
        q[k][(g['task'], g['init0'] + r['ep'])] = dict(ok=ok, s=(a[0] if ok else 1200) * .05, why=None if ok else 'never lifted' if not su['lifted'] else 'never released on the plate' if not r['stay']['rel'] else 'did not stay 3 s')
assert set(q['rel']) == set(q['bc']) and len(q['rel']) == 30
out = dict(units=30, inits=sorted({i for _, i in q['rel']}), delay_steps={str(k): v for k, v in sorted(dl.items())})
for k, u in q.items():
    n = sum(v['ok'] for v in u.values()); s = sum(v['s'] for v in u.values())
    out[k] = dict(solved=n, total_s=round(s, 2), completions_per_min=round(60 * n / s, 4), median_s_solved=sorted(v['s'] for v in u.values() if v['ok'])[n // 2] if n else None, by_task={t: sum(v['ok'] for (a, _), v in u.items() if a == t) for t in range(10)}, failures=dict(collections.Counter(v['why'] for v in u.values() if v['why'])), units={f't{t}_i{i}': [int(v['ok']), v['s']] for (t, i), v in sorted(u.items())})
out['both'] = sum(q['rel'][x]['ok'] and q['bc'][x]['ok'] for x in q['rel']); out['chosen'] = max(('rel', 'bc'), key=lambda k: out[k]['completions_per_min'])
json.dump(out, open(H + '/../results/pilot_tv.json', 'w'), indent=1); print(json.dumps({k: ({a: b for a, b in v.items() if a != 'units'} if isinstance(v, dict) else v) for k, v in out.items()}, indent=0))
