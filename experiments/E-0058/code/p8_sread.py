# E-0058 p8 part 1 reader of the scripted placement trials. Usage: p8_sread.py DIR_OF_PHASES(p8_data) PATHS.json
import sys, json, glob, collections
D, PJ = sys.argv[1], sys.argv[2]; P = {(q['task'], q['init']): q for q in json.load(open(PJ))}
for ph in ('nat', 'late', 'toolate'):
    R = []
    for f in sorted(glob.glob(f'{D}/sc_{ph}/*.json')):
        d = json.load(open(f)); r = d['rows'][0]; t = d['args']['task']; q = P[(t, r['init'])]; ls = r['t_lift_sub'] / 25 if r['t_lift_sub'] is not None else None
        r['task'] = t; r['rel_s'] = None if ls is None else round((r['ev']['rel'] - ls) * 0.05, 2); r['T_leave'] = q['t_leave']; r['clear'] = q['clear'].get(str(r['angle'])); R.append(r)
    if not R: continue
    n = len(R); ok = [r for r in R if r['ok']]; ms = [r for r in R if r['miss']]
    print(f'## {ph}: {n} trials (starts {len(set((r["task"], r["init"]) for r in R))}), success {len(ok)}, miss {len(ms)}, neither {n - len(ok) - len(ms)}')
    print('  release (s after lift flag) median', sorted(r['rel_s'] for r in R if r['rel_s'] is not None)[n // 2] if n else None, ' T_leave median', sorted(r['T_leave'] for r in R)[n // 2], '; released before plate exit:', sum(1 for r in R if r['rel_s'] is not None and r['rel_s'] <= r['T_leave']), 'after:', sum(1 for r in R if r['rel_s'] is not None and r['rel_s'] > r['T_leave']))
    print('  plate follow error max (m):', max(r['err_max'] for r in R), ' plate-other contact steps (sum):', sum(r['po_steps'] for r in R), ' other objects moved max (m):', max(r['other_moved_max'] for r in R), ' full reversals in ok trials:', collections.Counter(r['n_full'] for r in ok), ' off_max (m) min/max over trials:', min(r['off_max'] for r in R), max(r['off_max'] for r in R))
    per = collections.defaultdict(list)
    for r in R: per[(r['task'], r['init'])].append(r)
    print('  starts with >= 1 successful trial:', sum(1 for k, v in per.items() if any(x['ok'] for x in v)), 'of', len(per), '; starts with all trials successful:', sum(1 for k, v in per.items() if all(x['ok'] for x in v)))
    for r in R:
        if not r['ok']: print('   FAIL', r['task'], r['init'], 'angle', r['angle'], 'hover', r['hover'], 'rel_s', r['rel_s'], 'T_leave', r['T_leave'], 'miss', r['miss'], 'breaks', r['breaks'], 'po', r['po_steps'], 'err', round(r['err_max'], 4), r.get('po_first'))
