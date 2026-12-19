# E-0058 p9 reader (episode extraction copied from p8_read.py; analysis below is p9-specific). Usage: p8_read.py MAIN_DIR PATHS.json OUT_PREFIX   (MAIN_DIR holds ARM_cond_tT_iL.json; arms FAST SLOW NATQ; conds pass rest)
# Per episode: success, first release (k), release before/after the plate left (k_exit from the stage substeps/25), seconds between release and the plate leaving, release offset,
# holds after the release (sum of waiting steps of decisions requested at/after the first release, sync rule), observation age, failure kind; then the paired comparison and the pre-set rule.
import json, glob, sys, math, collections, statistics as S
D, PJ, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
PATH = {(q['task'], q['init']): q for q in json.load(open(PJ))}
EP = []
for f in sorted(glob.glob(D + '/*_t*_i*.json')):
    nm = f.split('/')[-1][:-5]
    if nm.startswith(('SH_', 'NOOP')): continue
    arm, cond = nm.split('_')[:2]; d = json.load(open(f)); a = d['args']; inits = [int(x) for x in str(a['m_inits']).split(',')]
    for i, r in enumerate(d['rows']):
        init = inits[i]; p8 = r.get('p8') or {}; st = r.get('stay') or {}; rel = st.get('rel') or []; kl = p8.get('t_lifted') if p8 else None
        if kl is None: kl = None
        k_exit = (p8['t_exit'] / 25.0) if p8.get('t_exit') is not None else None; k_rel = rel[0][0] if rel else None
        off = (r['t_lift'] is not None and r['m']['ev'].get('rel') is not None)
        tk = (r.get('st') and None)
        # k <-> loop t: k = t + c, c = t_lifted - t_lift
        c = (p8.get('t_lifted') - r['t_lift']) if (p8.get('t_lifted') is not None and r['t_lift'] is not None) else None
        arr = r.get('arr') or []
        hold_after = None
        if c is not None and k_rel is not None: hold_after = sum(b - a_ for a_, b in arr if a_ + c >= k_rel)  # steps spent waiting for plans requested at/after the first release
        age = r.get('age') or []
        ok = bool(r['ok']); miss = bool(p8.get('miss')) if cond == 'pass' else False
        if ok: kind = 'success'
        elif p8.get('t_lifted') is None and r['t_lift'] is None: kind = 'never lifted'
        elif not rel: kind = 'plate left, bowl never released on plate' if miss else 'lifted, never released on plate (timeout)'
        elif miss and k_exit is not None and k_rel > k_exit: kind = 'released after the plate left'
        elif miss or (not ok and (st.get('breaks'))): kind = 'released in time, then lost (' + (st['breaks'][-1][2] if st.get('breaks') else 'air') + ')'
        else: kind = 'timeout'
        EP.append(dict(arm=arm, cond=cond, task=a['task'], init=init, ok=ok, miss=miss, k_lift=p8.get('t_lifted'), k_rel=k_rel, k_exit=k_exit, t_ok=r['t_ok'], T=r['t'], rel_to_exit_s=(None if k_rel is None or k_exit is None else round((k_exit - k_rel) * 0.05, 2)), rel_off=(rel[0][1] if rel else None), n_rel=len(rel), hold_after=hold_after,
                       age_mean=(sum(age) / len(age) if age else None), age_max=(max(age) if age else None), kind=kind, angle=p8.get('angle'), wait=p8.get('wait'), t_go=p8.get('t_go'), n_full=p8.get('n_full'), acts=r['acts'], holds=r['holds'], rel_all=[x[0] for x in rel], breaks=st.get('breaks'), t_miss=p8.get('t_miss'), off_end=p8.get('off_end'), dd=(sum(r['dd']) / len(r['dd']) * 50 if r.get('dd') else None),
                       lift_to_rel_s=(None if k_rel is None or p8.get('t_lifted') is None else round((k_rel - p8['t_lifted']) * 0.05, 2))))
# ---------- p9 analysis ----------
import random
TK = [2, 6, 8, 9]; med = lambda v: (round(S.median(v), 2) if v else None)
ARMS = ['OURS', 'TVrel', 'TVbc', 'OPENPI']; ARMS = [a for a in ARMS if any(e['arm'] == a for e in EP)]; WAITS = sorted(set(e['wait'] for e in EP if e['wait'] is not None))
for e in EP:
    e['charge'] = (e['t_ok'] * 0.05 if e['ok'] and e['t_ok'] is not None else 60.0); e['stratum'] = None if e['wait'] is None else e['wait'] * 0.05
    e['in_time'] = (e['k_rel'] is not None and e['k_exit'] is not None and e['k_rel'] <= e['k_exit']); e['late'] = (e['k_rel'] is not None and e['k_exit'] is not None and e['k_rel'] > e['k_exit'])
    e['over60'] = bool(e['ok'] and e['t_ok'] is not None and e['t_ok'] * 0.05 > 60.0)
def cpm(x): return 60.0 * sum(e['ok'] for e in x) / sum(e['charge'] for e in x) if x else None
def paired(a, b, cond='pass'):
    X = {key(e): e for e in EP if e['arm'] == a and e['cond'] == cond}; Y = {key(e): e for e in EP if e['arm'] == b and e['cond'] == cond}; ks = sorted(set(X) & set(Y)); n = len(ks)
    bb = [k for k in ks if X[k]['ok'] and not Y[k]['ok']]; cc = [k for k in ks if Y[k]['ok'] and not X[k]['ok']]; d = len(bb) - len(cc)
    rng = random.Random(20261201); bs = []
    for _ in range(5000):
        s = [ks[rng.randrange(n)] for _ in range(n)]; bs.append(cpm([X[k] for k in s]) - cpm([Y[k] for k in s]))
    bs.sort(); return dict(n=n, d=d, only_a=len(bb), only_b=len(cc), se=math.sqrt(max(len(bb) + len(cc) - d * d / n, 0)) if n else None, p=mcn(len(bb), len(cc)), cpm_a=cpm(list(X.values())), cpm_b=cpm(list(Y.values())), dcpm=cpm([X[k] for k in ks]) - cpm([Y[k] for k in ks]), dcpm_lo=bs[125], dcpm_hi=bs[4875])
def mcn(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c); return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
key = lambda e: (e['task'], e['init'])
conds = sorted(set(e['cond'] for e in EP)); L = []; P = lambda *x: L.append(' '.join(str(y) for y in x)); res = {}
for cd in conds:
    P(f'## plate: {cd}'); P('| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |'); P('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for a in ARMS:
        x = [e for e in EP if e['arm'] == a and e['cond'] == cd]
        if not x: continue
        lr = [e['lift_to_rel_s'] for e in x if e['lift_to_rel_s'] is not None]; it = [e for e in x if e['in_time']]; ro = [e['rel_off'] * 100 for e in x if e['rel_off'] is not None]
        P(f'| {a} | **{sum(e["ok"] for e in x)}** | ' + ' / '.join(str(sum(e['ok'] for e in x if e['stratum'] == w * 0.05)) + '/' + str(sum(1 for e in x if e['stratum'] == w * 0.05)) for w in WAITS) + ' | ' + ' / '.join(str(sum(e['ok'] for e in x if e['task'] == t)) for t in TK) + f' | {cpm(x):.2f} | {S.median(e["charge"] for e in x):.1f} | {len(it)} -> {sum(1 for e in it if not e["ok"])} | {sum(e["late"] for e in x)} | {sum(1 for e in x if e["k_rel"] is None)} | {med(lr)} ({min(lr) if lr else None}-{max(lr) if lr else None}) | {med(ro)} | {sum(e["over60"] for e in x)} |')
    P('')
    if cd == 'pass':
        P('### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)')
        for b in ARMS[1:]:
            q = paired('OURS', b, cd); res[b] = q; P(f'- OURS - {b}: successes {q["d"]:+d} (ours-only {q["only_a"]}, rival-only {q["only_b"]}), SE {q["se"]:.2f}, p = {q["p"]:.3f}; cpm {q["cpm_a"]:.2f} vs {q["cpm_b"]:.2f}, difference {q["dcpm"]:+.2f} [{q["dcpm_lo"]:+.2f}, {q["dcpm_hi"]:+.2f}]')
        ok2 = all(res[b]['d'] >= 2 and res[b]['dcpm'] > 0 for b in ('TVrel', 'TVbc') if b in res)
        P(f'- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): {"MET -> Pi" if ok2 else "NOT MET -> replan"}**'); res['rule_met'] = bool(ok2)
        P(''); P('### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm')
        for w in WAITS:
            for t in TK: P(f'- wait {w * 0.05:.0f} s, task {t}: ' + ', '.join(f'{a} {sum(e["ok"] for e in EP if e["arm"] == a and e["cond"] == cd and e["wait"] == w and e["task"] == t)}' for a in ARMS))
        P(''); P('### Failure kinds per arm (pass)')
        for a in ARMS: P(f'- {a}: ' + str(dict(collections.Counter(e['kind'] for e in EP if e['arm'] == a and e['cond'] == cd and not e['ok']))))
        P(''); P('### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)')
        for k in sorted(set(key(e) for e in EP if e['cond'] == cd)):
            P(f'- task {k[0]} init {k[1]} (wait {[e for e in EP if key(e) == k and e["cond"] == cd][0]["stratum"]} s, angle {[e for e in EP if key(e) == k and e["cond"] == cd][0]["angle"]}): ' + '; '.join(f'{a} ' + ('OK' if e['ok'] else e['kind']) + f' ({e["lift_to_rel_s"]}; {e["rel_to_exit_s"]})' for a in ARMS for e in EP if e['arm'] == a and key(e) == k and e['cond'] == cd))
open(OUT + '_read.md', 'w').write('\n'.join(L)); json.dump(res, open(OUT + '_res.json', 'w'), default=str); json.dump(EP, open(OUT + '_episodes.json', 'w')); print('\n'.join(L))
