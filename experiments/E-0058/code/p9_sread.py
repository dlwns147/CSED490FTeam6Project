# E-0058 p9 part 1/4 reader of scripted trials. Usage: p9_sread.py SCDIR PATHS_DIR  -> text; one block per sc/<paths>__<phase> directory
import sys, json, glob, os, collections
D, PD = sys.argv[1], sys.argv[2]; TK = [2, 6, 8, 9]
for dd in sorted(glob.glob(D + '/*__*')):
    nm = os.path.basename(dd); pf, ph = nm.split('__'); P = {(q['task'], q['init']): q for q in json.load(open(f'{PD}/paths_{pf}.json'))}; R = []
    for f in sorted(glob.glob(dd + '/*.json')):
        d = json.load(open(f)); r = d['rows'][0]; t = d['args']['task']; q = P[(t, r['init'])]; ls = r['t_lift_sub'] / 25 if r['t_lift_sub'] is not None else None
        r['task'] = t; r['rel_s'] = None if ls is None else round((r['ev']['rel'] - ls) * 0.05, 2); r['T_leave'] = q['t_leave']; r['wait_s'] = q['wait'] * 0.05; R.append(r)
    if not R: continue
    print(f'## {nm}: {len(R)} trials; success {sum(r["ok"] for r in R)}, miss {sum(r["miss"] for r in R)}, neither {sum(1 for r in R if not r["ok"] and not r["miss"])}')
    for w in sorted(set(r['wait_s'] for r in R)):
        x = [r for r in R if r['wait_s'] == w]; before = [r for r in x if r['rel_s'] is not None and r['rel_s'] <= r['T_leave']]; after = [r for r in x if r['rel_s'] is not None and r['rel_s'] > r['T_leave']]
        print(f'  wait {w:.1f} s (T_leave {x[0]["T_leave"]:.1f} s): n {len(x)}; released before leaving {len(before)} -> success {sum(r["ok"] for r in before)}; after {len(after)} -> success {sum(r["ok"] for r in after)}; no release {len(x) - len(before) - len(after)}; by task ' + ', '.join(f't{t}: {sum(r["ok"] for r in x if r["task"] == t)}/{sum(1 for r in x if r["task"] == t)}' for t in TK))
    rs = sorted(r['rel_s'] for r in R if r['rel_s'] is not None); print('  release s after lift: min %.2f median %.2f max %.2f' % (rs[0], rs[len(rs) // 2], rs[-1]) if rs else '  no release')
    print('  rel_off (plate offset at release, cm): ' + str(sorted(round(r['rel_off'] * 100, 1) for r in R if r.get('rel_off') is not None)))
    print('  err_max (mm) max %.1f; plate-other contact steps %d; other objects moved max %.1f mm; n_full of successes %s; bowl-on-plate at end of successes %s' % (1e3 * max(r['err_max'] for r in R), sum(r['po_steps'] for r in R), 1e3 * max(r['other_moved_max'] for r in R), dict(collections.Counter(r['n_full'] for r in R if r['ok'])), dict(collections.Counter(r['bowl_on_at_end'] for r in R if r['ok']))))
    for r in R:
        if r.get('po_first') and r['po_first']['names']: print('   contact', r['task'], r['init'], r['po_first'])
    for r in R:
        if not r['ok']: print('   not ok: t%d i%d angle %s rel_s %s T_leave %.1f rel_off %s miss %s breaks %s' % (r['task'], r['init'], r['angle'], r['rel_s'], r['T_leave'], None if r.get('rel_off') is None else round(r['rel_off'] * 100, 1), r['miss'], r['breaks']))
