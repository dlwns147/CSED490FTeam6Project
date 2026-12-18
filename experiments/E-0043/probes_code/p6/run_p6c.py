"""p6 part c: sensitivity of the stale-target count (OURS and PI0, failures outside task 5) from attempts.jsonl."""
import json, collections
import numpy as np
S = json.load(open('results/probes/p6_out/summary.json')); c0 = S['thr']['c0']; E0 = S['thr']['E_thr']
A = [json.loads(l) for l in open('results/probes/p6_out/attempts.jsonl')]
EP = collections.defaultdict(list)
for a in A: EP[(a['arm'], a['kind'], a['task'], a['init'], a['ep'])].append(a)
out = {}
for arm in ('OURS', 'PI0', 'TV', 'TV0', 'TV7'):
    fails = [v for k, v in EP.items() if k[0] == arm and k[1] == 'mov' and k[2] != 5 and not v[0]['ok']]
    pl = lambda v: [a for a in v if a.get('stay_end') not in (None, 'none') and a.get('j_free') is not None]
    r = dict(n_fail=len(fails))
    r['any_table_air_ended_placement'] = sum(any(a['stay_end'] in ('table', 'air') for a in pl(v)) for v in fails)
    for kk in (1.0, 0.5):
        for thr in (E0, 0.04, 0.03):
            r[f'stale k={kk} thr={thr:.3f}'] = sum(any(a['stay_end'] in ('table', 'air') and 'D' in a and abs(a['e_ax'] - c0) > thr and abs(a['e_ax'] - c0 + kk * a['D']) <= thr for a in pl(v)) for v in fails)
    # sign-consistent: displacement pushes the bowl toward the side where it left (e and -D same sign, |D|>=1 cm)
    r['table/air placements with sign(e-c0)=sign(-D), |D|>=1cm'] = sum(any(a['stay_end'] in ('table', 'air') and 'D' in a and abs(a['D']) >= 0.01 and np.sign(a['e_ax'] - c0) == np.sign(-a['D']) for a in pl(v)) for v in fails)
    r['table/air placements (any), all fails'] = sum(any(a['stay_end'] in ('table', 'air') for a in pl(v)) for v in fails)
    P = [a for v in fails for a in pl(v) if a['stay_end'] in ('table', 'air') and 'D' in a]
    r['n table/air placements'] = len(P); r['of which |D|<=1cm'] = sum(abs(a['D']) <= 0.01 for a in P); r['of which |e-c0|>E_thr'] = sum(abs(a['e_ax'] - c0) > E0 for a in P)
    r['median |D| table/air'] = float(np.median([abs(a['D']) for a in P])) if P else None; r['median |e| table/air'] = float(np.median([abs(a['e_ax']) for a in P])) if P else None
    out[arm] = r
json.dump(out, open('results/probes/p6_out/summary_c.json', 'w'), indent=1)
for a, r in out.items(): print(a, json.dumps(r))
