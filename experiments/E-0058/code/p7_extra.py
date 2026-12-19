# E-0058 p7 extra reading (container, no GPU): success by deadline; plate geometry at the lift (for the single-pass estimate). Usage: p7_extra.py MAIN_DIR SUMMARY_JSON RANGES_JSON
import json, sys, glob, re, os, numpy as np
D, S, RG = sys.argv[1:4]; s = json.load(open(S)); pe = s['per_episode']; R = json.load(open(RG))['tasks']
print('## success by deadline (episodes whose 3 s stay window COMPLETED by the deadline; n=40 each)')
for c in ('mov', 's0'):
    for a in ('NAT', 'SLOWH', 'SLOW'):
        es = [e for e in pe if e['arm'] == a and e['cond'] == c]
        print(c, a, {f'{T}s': sum(1 for e in es if e['ok'] and e['t_pass'] is not None and e['t_pass'] * 0.05 <= T) for T in (15, 20, 30, 40, 50, 60)})
print('\n## plate geometry at the lift, NAT moving units (offset of the commanded plate path, cm; range = clearance range lo..hi of the unit)')
rows = []
for p in sorted(glob.glob(D + '/NAT_mov_t*_i*.json')):
    d = json.load(open(p)); inits = [int(x) for x in d['args']['m_inits'].split(',')]; t = int(d['args']['task']); rg = {q['init']: (q['lo'], q['hi']) for q in R[str(t)]['per_init']}
    for r, i in zip(d['rows'], inits):
        st = np.array(r['st'] if not isinstance(r['st'], str) else json.loads(r['st'])); tl = r['t_lift']; rel = r['stay']['rel']
        if tl is None or tl >= len(st): continue
        lo, hi = rg[i]; off = float(st[tl][1]); fr = rel[0][0] if rel else None
        rows.append(dict(task=t, init=i, lo=lo, hi=hi, width=hi - lo, off=off, t_lift=tl, t_rel=fr, ok=bool(r['ok'])))
w = np.array([r['width'] for r in rows]) * 100; print('units', len(rows), 'reach width cm min/median/max', w.min(), np.median(w), w.max())
tr = np.array([(r['t_rel'] - r['t_lift']) * 0.05 for r in rows if r['t_rel'] is not None]); print('lift -> first release on the plate, native, s: min/median/p90/max', tr.min(), np.median(tr), np.percentile(tr, 90), tr.max())
ok = [r for r in rows if r['ok']]; print('lift -> success window start, native successes, s: median', np.median([(json.loads(json.dumps(0)) or 0) for _ in [0]]) if False else '')
for v in (5, 10, 20):
    for name, f in (('exit toward hi', lambda r: (r['hi'] - r['off'])), ('exit toward lo', lambda r: (r['off'] - r['lo']))):
        x = np.array([f(r) for r in rows]) / (v / 100); print(f'v={v:2d} cm/s {name}: time in reach after lift s min/median/max {x.min():.2f}/{np.median(x):.2f}/{x.max():.2f}')
    x = np.array([0.5 * ((r['hi'] - r['off']) + (r['off'] - r['lo'])) for r in rows]) / (v / 100); print(f'v={v:2d} cm/s random direction: mean time in reach {np.mean([0.5*((r["hi"]-r["off"])+(r["off"]-r["lo"]))/(v/100) for r in rows]):.2f} s; units where the plate leaves before median lift->release time ({np.median(tr):.1f} s): {np.mean([max((r["hi"]-r["off"]),(r["off"]-r["lo"]))/(v/100) < np.median(tr) for r in rows])*100:.0f} % (even for the farther exit)')
json.dump(rows, open(S[:-5] + '_geom.json', 'w'))
