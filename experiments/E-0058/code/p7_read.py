# E-0058 p7 reader (runs in the container, no GPU). Usage: p7_read.py DIR OUT_JSON [E43_FULL_DIR]
# Reads DIR/<ARM>_<cond>_t<task>_i<lo>.json (ARM NAT | SLOW | SLOWH, cond mov | s0), prints identity checks and the tables of p7.md.
import json, sys, glob, os, re, math, collections
import numpy as np
D, OUT = sys.argv[1], sys.argv[2]; F43 = sys.argv[3] if len(sys.argv) > 3 else ''
ARMS = ('NAT', 'SLOWH', 'SLOW'); CONDS = ('mov', 's0'); TASKS = (2, 6, 8, 9)
L = lambda p: json.load(open(p))
E = {}  # (arm, cond, task, init) -> episode record
for p in sorted(glob.glob(D + '/*_t*_i*.json')):
    m = re.match(r'(NAT|SLOWH|SLOW)_(mov|s0)_t(\d+)_i(\d+)\.json$', os.path.basename(p))
    if not m: continue
    arm, c, t, lo = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)); d = L(p); inits = [int(x) for x in d['args']['m_inits'].split(',')]
    assert len(d['rows']) == len(inits), (p, len(d['rows']), inits)
    for r, i in zip(d['rows'], inits):
        st = r['stay']; rel = st['rel']; tok = r['t_ok']; acc3 = st['acc'].get('3'); T = r['t']
        nrel_before = sum(1 for x in rel if tok is not None and x[0] <= tok)
        lat = [b - a for a, b in r['arr']]
        if r['ok']: kind = 'success'
        elif r['t_lift'] is None: kind = 'never lifted'
        elif not rel: kind = 'lifted, never released on the plate'
        elif st['breaks'] and st['breaks'][-1][1] >= rel[-1][0]: kind = 'missed placement (released on plate, then lost: ' + st['breaks'][-1][2] + ')'
        else: kind = 'released, window not finished by 60 s'
        E[(arm, c, t, i)] = dict(arm=arm, cond=c, task=t, init=i, ok=bool(r['ok']), t_ok=tok, t_pass=(acc3[1] if acc3 else None), t_lift=r['t_lift'], T=T, acts=r['acts'], holds=r['holds'], nrel=len(rel), nrel_before=nrel_before,
                                 first_pass=bool(r['ok'] and nrel_before == 1), retry_only=bool(r['ok'] and nrel_before >= 2), rel_first=(rel[0][1] if rel else None), rel_win=(rel[nrel_before - 1][1] if r['ok'] and nrel_before else None),
                                 age=r['age'], lat=lat, dd_ok=(r['dd_asked'][:len(lat)] == lat), kind=kind, breaks=[b[2] for b in st['breaks']], ninf=r['ninf'], wait=r['holds'] / max(T, 1),
                                 mtr0=(r['mtr'][0] if not isinstance(r['mtr'], str) else json.loads(r['mtr'])[0]), cmd_off=[x[1] for x in (r['st'] if not isinstance(r['st'], str) else json.loads(r['st']))],
                                 rel=rel)
        E[(arm, c, t, i)]['v_arg'] = d['args']['v']
units = collections.defaultdict(set)
for k in E: units[k[2]].add(k[3])
U43 = L(os.environ.get('P7_UNITS', '/SSD/dl_imp_vla/work/E-0058/p7/src/experiments/E-0043/results/units.json'))['units']
mark = {t: set(U43[str(t)]['mov'][:4]) for t in TASKS}
res = dict(n=len(E)); P = lambda *a: print(*a, flush=True)
P('episodes read', len(E), 'per cell', {f'{a}/{c}': sum(1 for k in E if k[0] == a and k[1] == c) for a in ARMS for c in CONDS})
# ---------- identity checks ----------
bad = []
for c in CONDS:
    for t in TASKS:
        for i in sorted(units[t]):
            r = [E.get((a, c, t, i)) for a in ARMS]; r = [x for x in r if x]
            if len(r) < 2: continue
            same0 = all(np.array_equal(np.array(r[0]['mtr0']), np.array(x['mtr0'])) for x in r[1:])
            n = min(len(x['cmd_off']) for x in r); same_path = all(np.array_equal(np.array(r[0]['cmd_off'][:n]), np.array(x['cmd_off'][:n])) for x in r[1:])
            if not (same0 and same_path): bad.append((c, t, i, same0, same_path))
P('identity: initial state row (mtr[0]) and plate command path over the common steps equal across arms for', sum(1 for _ in bad) == 0 and 'ALL units' or f'NOT all: {bad[:6]}')
bad2 = []
for t in TASKS:
    for i in sorted(units[t]):
        a, b = E.get(('NAT', 'mov', t, i)), E.get(('NAT', 's0', t, i))
        if a and b and not np.array_equal(np.array(a['mtr0']), np.array(b['mtr0'])): bad2.append((t, i))
P('identity: initial state equal between plate at rest and moving plate (NAT):', 'ALL units' if not bad2 else bad2[:6])
dlbad = [(k, ) for k, e in E.items() if not e['dd_ok']]
P('delay logged per decision == delay asked:', 'ALL decisions' if not dlbad else dlbad[:6])
for a in ARMS:
    L_ = [x for k, e in E.items() if k[0] == a for x in e['lat']]
    if L_: P(f'  {a}: decisions {len(L_)}, delay steps min/mean/max {min(L_)}/{np.mean(L_):.1f}/{max(L_)} ({50 * np.mean(L_):.0f} ms mean)')
res['identity'] = dict(state_path_bad=bad, rest_vs_mov_bad=bad2, delay_bad=len(dlbad))
# ---------- native vs E-0043 reference ----------
if F43:
    rows = []
    for (a, c, t, i), e in E.items():
        if a != 'NAT': continue
        lo = 2 if i < 10 else 10 if i < 15 else 15
        p = f'{F43}/OURS_{c}_t{t}_i{lo}.json'
        if not os.path.exists(p): continue
        d = L(p); inits = [int(x) for x in d['args']['m_inits'].split(',')]
        if i not in inits: continue
        r = d['rows'][inits.index(i)]; rows.append((c, t, i, bool(r['ok']) == e['ok'], r['t_ok'] == e['t_ok'], r['t_lift'] == e['t_lift'], r['acts'] == e['acts'], r['stay']['rel'] == e['rel']))
    n = len(rows); P(f'native vs E-0043 OURS on the same units ({n}): ok equal {sum(r[3] for r in rows)}, t_ok equal {sum(r[4] for r in rows)}, t_lift equal {sum(r[5] for r in rows)}, acts equal {sum(r[6] for r in rows)}, release list equal {sum(r[7] for r in rows)}'); res['ref_e43'] = dict(n=n, ok=sum(r[3] for r in rows), t_ok=sum(r[4] for r in rows), t_lift=sum(r[5] for r in rows), acts=sum(r[6] for r in rows), diff=[r[:3] for r in rows if not all(r[3:])])
    P('  differing units:', res['ref_e43']['diff'])
# ---------- tables ----------
def cell(a, c, ts=TASKS, only=None): return [e for k, e in E.items() if k[0] == a and k[1] == c and k[2] in ts and (only is None or k[3] in only.get(k[2], ()))]
def mean(x): return float(np.mean(x)) if len(x) else float('nan')
def med(x): return float(np.median(x)) if len(x) else float('nan')
P('\n## success at 60 s, by arm and task (n ok / n)')
for c in CONDS:
    for a in ARMS:
        P(c, a, {t: f"{sum(e['ok'] for e in cell(a, c, (t,)))}/{len(cell(a, c, (t,)))}" for t in TASKS}, 'total', f"{sum(e['ok'] for e in cell(a, c))}/{len(cell(a, c))}")
def paired(a, b, c, ts=TASKS, only=None):
    x = {(e['task'], e['init']): e for e in cell(a, c, ts, only)}; y = {(e['task'], e['init']): e for e in cell(b, c, ts, only)}; ks = sorted(set(x) & set(y)); n = len(ks)
    dif = np.array([int(x[k]['ok']) - int(y[k]['ok']) for k in ks]); w = sum(1 for v in dif if v > 0); l = sum(1 for v in dif if v < 0)
    se = float(dif.std(ddof=1) / math.sqrt(n)) if n > 1 else float('nan'); return dict(n=n, a=int(sum(x[k]['ok'] for k in ks)), b=int(sum(y[k]['ok'] for k in ks)), d=int(dif.sum()), a_only=w, b_only=l, se_units=se * n, keys=ks)
dec = {}
for slow in ('SLOWH', 'SLOW'):
    P(f'\n## paired NAT minus {slow} (d = successes native - slow)')
    out = {}
    for c in CONDS:
        pr = paired('NAT', slow, c); out[c] = {k: v for k, v in pr.items() if k != 'keys'}; P(c, 'all units', {k: v for k, v in pr.items() if k != 'keys'})
        for t in TASKS: pt = paired('NAT', slow, c, (t,)); P('   task', t, {k: v for k, v in pt.items() if k != 'keys'}); out[f'{c}_t{t}'] = {k: v for k, v in pt.items() if k != 'keys'}
        pm = paired('NAT', slow, c, only=mark); out[c + '_marked'] = {k: v for k, v in pm.items() if k != 'keys'}; P(c, 'marked 16', {k: v for k, v in pm.items() if k != 'keys'})
    lost = [e for e in cell('NAT', 'mov') if e['ok']]; lost = [(e, E.get((slow, 'mov', e['task'], e['init']))) for e in lost]; lost = [(e, s) for e, s in lost if s and not s['ok']]
    kinds = collections.Counter(s['kind'].split(' (')[0] for e, s in lost); miss = sum(v for k, v in kinds.items() if k.startswith('missed placement'))
    dmov, drest = out['mov']['d'], out['s0']['d']; dm16, dr16 = out['mov_marked']['d'], out['s0_marked']['d']
    share = miss / len(lost) if lost else float('nan')
    out['lost_mov_kinds'] = dict(kinds); out['lost_n'] = len(lost); out['miss_share'] = share
    out['rule'] = dict(d_mov=dmov, d_rest=drest, d_mov_ge5=dmov >= 5, diff_ge5=(dmov - drest) >= 5, miss_half=bool(lost) and share >= 0.5, d_mov_16=dm16, d_rest_16=dr16, diff_16=dm16 - dr16)
    out['rule']['reaction_counts'] = bool(out['rule']['d_mov_ge5'] and out['rule']['diff_ge5'] and out['rule']['miss_half'])
    dec[slow] = out; P(f'  moving episodes native-ok / {slow}-failed ({len(lost)}), failure kinds of the slow episode:', dict(kinds)); P('  RULE', out['rule'])
res['paired'] = dec
P('\n## per arm and condition: first-pass, retry-only, time, offsets, age, waiting')
tab = {}
for c in CONDS:
    for a in ARMS:
        es = cell(a, c); ok = [e for e in es if e['ok']]; ages = [x for e in es for x in e['age']]
        row = dict(n=len(es), ok=len(ok), first_pass=sum(e['first_pass'] for e in es), retry_only=sum(e['retry_only'] for e in es), mean_retries=mean([e['nrel'] - 1 for e in es if e['nrel']]), n_with_release=sum(1 for e in es if e['nrel']),
                   t_succ_start_s_med=0.05 * med([e['t_ok'] for e in ok]), t_succ_done_s_med=0.05 * med([e['t_pass'] for e in ok]), rel_first_cm_med=100 * med([e['rel_first'] for e in es if e['rel_first'] is not None]), rel_win_cm_med=100 * med([e['rel_win'] for e in ok if e['rel_win'] is not None]),
                   age_mean_steps=mean(ages), age_p90_steps=float(np.percentile(ages, 90)) if ages else float('nan'), age_max=max(ages) if ages else None, wait_share=mean([e['wait'] for e in es]), kinds=dict(collections.Counter(e['kind'].split(' (')[0] if not e['kind'].startswith('missed') else e['kind'] for e in es if not e['ok'])))
        tab[f'{a}/{c}'] = row; P(a, c, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()})
res['table'] = tab
res['per_episode'] = [{k: v for k, v in e.items() if k not in ('mtr0', 'cmd_off', 'age', 'lat')} | dict(age_mean=mean(e['age']), lat_mean=mean(e['lat'])) for e in E.values()]
json.dump(res, open(OUT, 'w'), default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o) if isinstance(o, np.floating) else int(o) if isinstance(o, np.integer) else str(o))
