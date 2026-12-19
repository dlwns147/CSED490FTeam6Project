# E-0058 p8 reader. Usage: p8_read.py MAIN_DIR PATHS.json OUT_PREFIX   (MAIN_DIR holds ARM_cond_tT_iL.json; arms FAST SLOW NATQ; conds pass rest)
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
json.dump(EP, open(OUT + '_episodes.json', 'w'))
L = []; P = lambda *x: L.append(' '.join(str(y) for y in x))
cells = sorted(set((e['arm'], e['cond']) for e in EP)); TK = [2, 6, 8, 9]
P('## Success by arm and task (n = 6 per cell)'); P('| arm | plate | ' + ' | '.join(f'task {t}' for t in TK) + ' | total |'); P('|---|---|' + '---|' * (len(TK) + 1))
for ar, cd in cells:
    x = [e for e in EP if e['arm'] == ar and e['cond'] == cd]; P(f'| {ar} | {cd} | ' + ' | '.join(str(sum(e['ok'] for e in x if e['task'] == t)) for t in TK) + f' | **{sum(e["ok"] for e in x)}** of {len(x)} |')
def mcn(b, c):  # exact two-sided McNemar
    n = b + c
    if n == 0: return 1.0
    k = min(b, c); return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
key = lambda e: (e['task'], e['init'])
def paired(x_arm, y_arm, cond):
    X = {key(e): e for e in EP if e['arm'] == x_arm and e['cond'] == cond}; Y = {key(e): e for e in EP if e['arm'] == y_arm and e['cond'] == cond}; ks = sorted(set(X) & set(Y))
    b = [k for k in ks if X[k]['ok'] and not Y[k]['ok']]; c = [k for k in ks if Y[k]['ok'] and not X[k]['ok']]; n = len(ks)
    return dict(n=n, d=len(b) - len(c), b=len(b), c=len(c), se=math.sqrt(max(len(b) + len(c) - (len(b) - len(c)) ** 2 / n, 0)) if n else None, p=mcn(len(b), len(c)), only_x=b, only_y=c, X=X, Y=Y)
dp = paired('FAST', 'SLOW', 'pass'); dr = paired('FAST', 'SLOW', 'rest'); res = dict(d_pass=dp['d'], d_rest=dr['d'])
P(''); P('## Paired FAST - SLOW (successes; fast-only / slow-only; SE of the count difference; exact McNemar p)')
for nm, q in (('pass', dp), ('rest', dr)): P(f'- {nm}: d = {q["d"]} (fast-only {q["b"]}, slow-only {q["c"]}), n = {q["n"]}, SE {q["se"]:.2f} starts, p = {q["p"]:.3f}')
P(f'- d(pass) - d(rest) = {dp["d"] - dr["d"]}')
lost_left = [k for k in dp['only_x'] if dp['Y'][k]['miss']]; res.update(fast_only=len(dp['only_x']), lost_plate_left=len(lost_left))
P(f'- starts won only by FAST on the passing plate: {len(dp["only_x"])}; of them lost by SLOW because the plate had left (miss rule fired): {len(lost_left)}; SLOW kinds: ' + str(dict(collections.Counter(dp['Y'][k]['kind'] for k in dp['only_x']))))
met = dp['d'] >= 4 and dp['d'] - dr['d'] >= 4 and len(dp['only_x']) > 0 and len(lost_left) > len(dp['only_x']) / 2
res['reaction_counts'] = bool(met); P(f'- fixed rule: d(pass) >= 4: {dp["d"] >= 4}; d(pass)-d(rest) >= 4: {dp["d"] - dr["d"] >= 4}; most fast-only wins lost by the slow arm because the plate left: {len(lost_left) > len(dp["only_x"]) / 2 if dp["only_x"] else False} -> **reaction counts: {"YES" if met else "NO"}**')
P(''); P('## Per arm: release timing, offsets, holds, age, failures')
P('| cell | success | lift->first release s (median, min-max) | first release before / after plate left | s from first release to plate leaving (median) | release offset cm (median) | releases per episode | holds after first release, steps (median) | obs age steps mean (median of means) | failures |'); P('|---|---|---|---|---|---|---|---|---|---|')
med = lambda v: (round(S.median(v), 2) if v else None)
for ar, cd in cells:
    x = [e for e in EP if e['arm'] == ar and e['cond'] == cd]; lr = [e['lift_to_rel_s'] for e in x if e['lift_to_rel_s'] is not None]
    bef = sum(1 for e in x if e['k_rel'] is not None and e['k_exit'] is not None and e['k_rel'] <= e['k_exit']); aft = sum(1 for e in x if e['k_rel'] is not None and e['k_exit'] is not None and e['k_rel'] > e['k_exit'])
    ro = [e['rel_off'] * 100 for e in x if e['rel_off'] is not None]; ha = [e['hold_after'] for e in x if e['hold_after'] is not None]; ag = [e['age_mean'] for e in x if e['age_mean'] is not None]
    fk = collections.Counter(e['kind'] for e in x if not e['ok'])
    P(f'| {ar} {cd} | {sum(e["ok"] for e in x)}/{len(x)} | {med(lr)} ({min(lr) if lr else None}-{max(lr) if lr else None}) | {bef} / {aft} (no release: {sum(1 for e in x if e["k_rel"] is None)}) | {med([e["rel_to_exit_s"] for e in x if e["rel_to_exit_s"] is not None])} | {med(ro)} | {round(S.mean(e["n_rel"] for e in x), 2)} | {med(ha)} | {med(ag)} | {dict(fk)} |')
P(''); P('## By task (pass): FAST / SLOW / NATQ  success, first release before/after exit, failures')
for t in TK:
    for ar in ('FAST', 'SLOW', 'NATQ'):
        x = [e for e in EP if e['arm'] == ar and e['cond'] == 'pass' and e['task'] == t]
        if x: P(f'- task {t} {ar}: ' + str(sum(e['ok'] for e in x)) + '/6; ' + ', '.join(f'i{e["init"]}:{"OK" if e["ok"] else e["kind"]}(rel {e["lift_to_rel_s"]}s, exit-rel {e["rel_to_exit_s"]}s)' for e in sorted(x, key=lambda e: e['init'])))
P(''); P('## Where both speeds fail (pass)')
for k in sorted(set(dp['X']) & set(dp['Y'])):
    if not dp['X'][k]['ok'] and not dp['Y'][k]['ok']: P(f'- task {k[0]} init {k[1]}: FAST {dp["X"][k]["kind"]}; SLOW {dp["Y"][k]["kind"]}')
open(OUT + '_read.md', 'w').write('\n'.join(L)); json.dump(res, open(OUT + '_res.json', 'w')); print('\n'.join(L))
