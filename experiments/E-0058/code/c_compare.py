# E-0058 Part C: compare server starts. (1) fixed-input chunks of the 20 recorded observations across starts, (2) the 20 (PI0) / 10 (TV) moving episodes: same outcome, identical trace (step count), per start,
# and against the recorded E-0043 rows of the same units. Usage: c_compare.py C_DIR OUT.json
import sys, os, json, glob, gzip, numpy as np
D, out = sys.argv[1:3]; res = dict(fixed={}, episodes={}); starts = sorted(p for p in os.listdir(D) if os.path.isdir(f'{D}/{p}') and p[0] in 'PTE' and os.path.exists(f'{D}/{p}/repeat.npz'))
ch = {s: np.load(f'{D}/{s}/repeat.npz')['chunks'] for s in starts}
for a in starts:
    for b in starts:
        if a < b and a[0] == b[0]: res['fixed'][f'{a} vs {b}'] = dict(max_abs=float(np.abs(ch[a] - ch[b]).max()), n_obs_with_diff=int((np.abs(ch[a] - ch[b]).max(axis=(0, 2, 3)) > 0).sum()), n_obs=int(ch[a].shape[1]))
def rows(f):
    try: return json.load(open(f))['rows']
    except Exception: return None
def ep_key(f, r): return (os.path.basename(f)[:-5], r['ep'])
E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/results/raw'
for s in starts:
    R = {}
    for f in sorted(glob.glob(f'{D}/{s}/*_mov_*.json')):
        rs = rows(f)
        if rs is None: continue
        for r in rs: R[(os.path.basename(f)[:-5], r['ep'])] = r
    res['episodes'][s] = {f'{k[0]}#{k[1]}': dict(ok=bool(r['ok']), t=r['t'], t_ok=r.get('t_ok')) for k, r in R.items()}
ss = [s for s in starts]
res['summary'] = {}
for a in ss:
    for b in ss:
        if a < b and a[0] == b[0]:
            A, B = res['episodes'][a], res['episodes'][b]; ks = sorted(set(A) & set(B))
            res['summary'][f'{a} vs {b}'] = dict(n=len(ks), same_outcome=sum(A[k]['ok'] == B[k]['ok'] for k in ks), identical_t=sum(A[k]['t'] == B[k]['t'] for k in ks), ok_a=sum(A[k]['ok'] for k in ks), ok_b=sum(B[k]['ok'] for k in ks), differing=[k for k in ks if A[k]['t'] != B[k]['t']])
json.dump(res, open(out, 'w'), indent=1); print(json.dumps(res['fixed'], indent=1)); print(json.dumps(res['summary'], indent=1)[:3000])
