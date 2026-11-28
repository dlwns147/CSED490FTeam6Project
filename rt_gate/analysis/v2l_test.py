# Pre-registered test (QUEUE 2026-11-21 23:25 UTC): ours at 2.5 cm/s, random belt, stop-and-think d4 / d12 / d24 (g119).
# Statistic: success(d24) / success(d4), per-arm collision exclusion as in the law fit, 95% cluster bootstrap (task x placement).
# Predictions written before the run: v^2*L law 0.91, displacement law 0.77, latency law 0.56.
# Confirmed if the CI contains 0.91 and excludes 0.77.
import json,glob,collections,sys,numpy as np
R='/SSD/dl_imp_vla/rt/g119/'
def cells(d):
    C={}
    for f in glob.glob(R+f'sync{d}_rand_v2.5_s0_sc*_t*.json'):
        k=f.split('_sc')[1][:-5]; X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
        C[k]=(sum(r['ok'] for r in X),len(X))
    return C
A,B,M=cells(4),cells(24),cells(12); K=sorted(set(A)&set(B)); print('clusters',len(K),'| d4',len(A),'d12',len(M),'d24',len(B))
P=np.array([A[k]+B[k] for k in K],float)
ratio=lambda X:(X[:,2].sum()/X[:,3].sum())/(X[:,0].sum()/X[:,1].sum())
rng=np.random.default_rng(0); bs=[ratio(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]; lo,hi=np.percentile(bs,[2.5,97.5])
s4=P[:,0].sum()/P[:,1].sum(); s24=P[:,2].sum()/P[:,3].sum(); s12=sum(v[0] for v in M.values())/max(1,sum(v[1] for v in M.values()))
if len(K)<40 and '--partial' not in sys.argv: sys.exit(f'only {len(K)} / 40 clusters complete; rerun when done')
print(f'success d4 {100*s4:.1f}  d12 {100*s12:.1f}  d24 {100*s24:.1f}; ratio d24/d4 = {ratio(P):.3f} [{lo:.3f}, {hi:.3f}]')
print('v^2L law (0.91):', 'inside CI' if lo<=0.91<=hi else 'outside CI', '| displacement (0.77):', 'excluded' if not (lo<=0.77<=hi) else 'NOT excluded', '| latency (0.56):', 'excluded' if not (lo<=0.56<=hi) else 'NOT excluded')
import sys
if len(K)<40 and '--partial' not in sys.argv: sys.exit(f'only {len(K)} / 40 clusters: no verdict (pass --partial to see the incomplete ratio only)')
print('VERDICT:', 'v^2L CONFIRMED' if (lo<=0.91<=hi and not lo<=0.77<=hi) else 'not confirmed')
