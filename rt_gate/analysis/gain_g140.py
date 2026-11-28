# g140 verdict (rule QUEUE 2026-11-23 04:25 UTC): pi0.5 gain16 at T=30 >= 2x the largest of our four heads, with a task-cluster
# bootstrap CI > 0 on the difference. Also prints gain8 / lead16 and the noise yardstick (2 SD(pi0.5 lead16) / sqrt(n)). Refuses partials.
import json,glob,sys,numpy as np
R='/SSD/dl_imp_vla/rt/g140/'; POL=['pi05','si3v_x4dn3','enc_x4dn3_flow','t2_ours_demo','t2_ours_dagger1']
def load(p,T):
    D={}
    for t in range(10):
        f=f'{R}{p}_t{t}.json'
        try: D[t]=[r for r in json.load(open(f))['rows'] if r['T']==T]
        except FileNotFoundError: pass
    return D
for T in (5,30,50):
    G={p:load(p,T) for p in POL}
    if any(len(G[p])<10 for p in POL) and '--partial' not in sys.argv: sys.exit(f'T={T}: incomplete ({ {p:len(G[p]) for p in POL} }), no verdict')
    K=sorted(set.intersection(*[set(G[p]) for p in POL])); rng=np.random.default_rng(0)
    m=lambda p,key,ks:np.mean([r[key] for k in ks for r in G[p][k]])
    ld=np.array([r['lead16'] for k in K for r in G['pi05'][k]]); yard=2*ld.std()/np.sqrt(len(ld))
    print(f'T={T} ({len(K)} tasks); noise yardstick 2SD(pi05 lead16)/sqrt(n) = {yard:.3f}')
    for p in POL: print(f'  {p:18s} gain16 {m(p,"gain16",K):+.3f}  gain8 {m(p,"gain8",K):+.3f}  lead16 {m(p,"lead16",K):+.3f}')
    ours=POL[1:]; best=max(ours,key=lambda p:m(p,'gain16',K))
    bs=[]
    for _ in range(5000):
        ks=list(rng.choice(K,len(K))); bs.append(m('pi05','gain16',ks)-m(best,'gain16',ks))
    lo,hi=np.percentile(bs,[2.5,97.5]); d=m('pi05','gain16',K)-m(best,'gain16',K); ratio=m('pi05','gain16',K)/max(m(best,'gain16',K),1e-9)
    if T==30: print(f'  VERDICT: pi05 - {best} = {d:+.3f} [{lo:+.3f}, {hi:+.3f}], ratio {ratio:.2f} ->','SUPPORTED' if (lo>0 and ratio>=2) else 'NOT SUPPORTED')
    else: print(f'  (descriptive) pi05 - {best} = {d:+.3f} [{lo:+.3f}, {hi:+.3f}]')
