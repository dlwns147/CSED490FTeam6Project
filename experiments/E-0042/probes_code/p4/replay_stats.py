# p4: replay exactness and nominal re-render check over all rendered episodes. usage: python replay_stats.py FEATS_DIR SPLIT
import sys, glob, json, numpy as np, collections
S = json.load(open(sys.argv[2])); E = {(e['file'], e['ep']): e for e in S['episodes']}; rows = []
for f in sorted(glob.glob(sys.argv[1] + '/*.npz')):
    z = np.load(f); b = f.split('/')[-1][:-4]; fl, ep = b.rsplit('_ep', 1); e = E[(fl, int(ep))]
    rows.append(dict(file=fl, ep=int(ep), task=e['task'], set=e['set'], sd=float(z['state_diff']), ext=float(z['nom_ext_diff'].max()) if len(z['nom_ext_diff']) else None, wr=float(z['nom_wrist_diff'].max()) if len(z['nom_wrist_diff']) else None, weq=int(z['wrist_equal']), wn=int(z['wrist_n']), n=int(z['n']), rows=len(z['rows']), init=int(z['init_used']), init_pred=e['init0'] + e['ep']))
ok = [r for r in rows if r['sd'] <= 1e-4]; print('episodes', len(rows), 'exact replay (state diff <= 1e-4)', len(ok), 'rows in exact', sum(r['rows'] for r in ok), 'of', sum(r['rows'] for r in rows))
print('by task exact/total', {t: (sum(1 for r in ok if r['task'] == t), sum(1 for r in rows if r['task'] == t)) for t in range(10)})
okv = [r for r in ok if r['ext'] is not None]; print('exact episodes: nominal re-render vs stored feature max abs (ext, wrist): median %.3f max %.3f / %.3f' % (np.median([r['ext'] for r in okv]), max(r['ext'] for r in okv), max(r['wr'] for r in okv)), 'feature scale ~33; wrist identical across poses', sum(r['weq'] for r in ok), '/', sum(r['wn'] for r in ok))
bad = [r for r in rows if r['sd'] > 1e-4]; print('inexact: n', len(bad), 'max state diff', max([r['sd'] for r in bad] or [0]), 'median', np.median([r['sd'] for r in bad] or [0]), 'tasks', dict(collections.Counter(r['task'] for r in bad)), 'ok-flag of bad (from split):', dict(collections.Counter(E[(r['file'], r['ep'])]['ok'] for r in bad)))
print('init offset (resolved - init0 - ep) counts', dict(collections.Counter(r['init'] - r['init_pred'] for r in rows)))
json.dump(rows, open(sys.argv[1].rstrip('/') + '_stats.json', 'w'))
