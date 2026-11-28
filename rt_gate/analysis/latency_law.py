# Latency law (QUEUE 2026-11-21 07:55 / 12:37 UTC): success(p, v, L) = s[p, v] * g(x), x = v * L = object travel during one decision (cm).
# Stop-and-think cells only, both policies (ours si3v s0; TurboVLA with official stats). Fits a shared monotone g (isotonic, by
# alternating least squares with per-(policy, cell) intercepts) and a per-policy g; reports the fraction of points the shared g fits
# within 10 points. Decision cell: 10 cm/s random belt; the 5 cm/s back-and-forth cell is shown but not used (phase effects).
import json,glob,os,collections,numpy as np
R='/SSD/dl_imp_vla/rt/'; STEP=0.05
SRC={'ours':[('g109a/sync{d}_{c}_s0',[2,12]),('g106/sync{d}_{c}_s0',[4,8,16,24])],
     'TurboVLA':[('g109b/st2_sync{d}_{c}',[2,4,12]),('g107/st2_sync{d}_{c}',[7,16,24]),('g104/st2_sync{d}_{c}',[8])]}
def rate(pat):
    ok=n=0
    for f in glob.glob(R+pat+'_sc[1-4]000_t*.json'):  # original belt seeds only (all cells exist there)
        for r in json.load(open(f))['rows']:
            if r['t_lift'] is not None and r['t_lift']<30: continue
            ok+=r['ok']; n+=1
    return (ok/n if n else None),n
pts=[]
for p,L in SRC.items():
    for c,v in [('rand_v10',10),('tri_v5',5)]:
        for pat,ds in L:
            for d in ds:
                s,n=rate(pat.format(d=d,c=c))
                if s is not None and n>=100: pts.append(dict(p=p,c=c,v=v,d=d,x=v*d*STEP,s=s,n=n))
for q in sorted(pts,key=lambda q:(q['c'],q['p'],q['d'])): print(f"{q['c']:8s} {q['p']:8s} d{q['d']:2d}  x={q['x']:4.1f} cm  success {100*q['s']:5.1f}  (n {q['n']})")
def iso_dec(y,w):  # weighted isotonic regression, non-increasing (pool adjacent violators)
    b=[[yi,wi,1] for yi,wi in zip(y,w)]; i=0
    while i<len(b)-1:
        if b[i][0]<b[i+1][0]:
            m=(b[i][0]*b[i][1]+b[i+1][0]*b[i+1][1])/(b[i][1]+b[i+1][1]); b[i]=[m,b[i][1]+b[i+1][1],b[i][2]+b[i+1][2]]; del b[i+1]; i=max(i-1,0)
        else: i+=1
    out=[]; [out.extend([m]*k) for m,_,k in b]; return np.array(out)
def fit(P):
    P=sorted(P,key=lambda q:q['x']); keys=sorted({(q['p'],q['c']) for q in P}); s={k:max(q['s'] for q in P if (q['p'],q['c'])==k) for k in keys}
    for _ in range(200):
        g=iso_dec([q['s']/s[(q['p'],q['c'])] for q in P],[q['n']*s[(q['p'],q['c'])]**2 for q in P]); g=np.minimum(g,1.0)
        for k in keys:
            I=[i for i,q in enumerate(P) if (q['p'],q['c'])==k]; s[k]=sum(P[i]['s']*g[i]*P[i]['n'] for i in I)/max(sum(g[i]**2*P[i]['n'] for i in I),1e-9)
    res=[100*(q['s']-s[(q['p'],q['c'])]*g[i]) for i,q in enumerate(P)]; return P,g,s,res
# Parametric fit (an isotonic g with free intercepts interpolates small point sets exactly, so it cannot test anything):
# g(x) = exp(-x / x0); intercept s[p] = success at zero travel. Shared x0 vs. per-policy x0, weighted least squares (weights n).
def pfit(P,shared=True):
    best=None; grid=np.linspace(0.5,40,160)
    for x0a in grid:
        for x0b in ([x0a] if shared else grid):
            x0={'ours':x0a,'TurboVLA':x0b}; sp={}
            for p in {q['p'] for q in P}:
                Q=[q for q in P if q['p']==p]; e=np.array([np.exp(-q['x']/x0[p]) for q in Q]); w=np.array([q['n'] for q in Q]); y=np.array([q['s'] for q in Q])
                sp[p]=min(1.0,float((w*e*y).sum()/(w*e*e).sum()))
            res=np.array([100*(q['s']-sp[q['p']]*np.exp(-q['x']/x0[q['p']])) for q in P]); sse=float((np.array([q['n'] for q in P])*res**2).sum())
            if best is None or sse<best[0]: best=(sse,dict(x0),dict(sp),res)
    return best
D=[q for q in pts if q['c']=='rand_v10']
if len({q['p'] for q in D})==2 and len(D)>=6:
    sh=pfit(D,True); se=pfit(D,False); within=np.mean(np.abs(sh[3])<10)
    print(f"10 cm/s random: shared x0 = {sh[1]['ours']:.1f} cm, s0 = { {k: round(100*v,1) for k,v in sh[2].items()} }, residuals {[round(float(r),1) for r in sh[3]]}, within 10 pts {100*within:.0f}%")
    print(f"per-policy x0: ours {se[1]['ours']:.1f} cm, TurboVLA {se[1]['TurboVLA']:.1f} cm; weighted SSE shared {sh[0]:.0f} vs separate {se[0]:.0f}")
    print('LAW HOLDS (shared decay with displacement)' if within>=0.75 else 'policies differ in delay tolerance')
    print(f"travel for 80% retention (shared fit): {-sh[1]['ours']*np.log(0.8):.1f} cm")
else: print('not enough points yet for the parametric fit')
json.dump(pts,open(R+'latency_law.json','w'),indent=1)

# --- Registered test (QUEUE 2026-11-21 14:39 UTC, C33): within each policy, random belt at 5 and 10 cm/s, binomial likelihood.
# A (displacement law): p = s_v * exp(-x / x0), x = v*L, one x0 per policy, free intercept per speed.
# B (separate decay per speed): x0_5, x0_10 free.  C (pure-latency law): p = s_v * exp(-L / L0), one L0 (same #params as A).
# Displacement law holds if B is not significantly better than A (LRT, 1 dof, p > 0.05) AND A fits better than C.
# Stop-and-think points only; each policy uses its own chunk (ours 8, TurboVLA 12): the cross-policy x0 comparison is chunk-confounded (C31).
from scipy.optimize import minimize
from scipy.stats import chi2
def lawpts(p):
    P=[]
    for pat,ds in SRC[p]+[('g112/sync{d}_{c}_s0',[4,8,16,24])]*(p=='ours')+[('g109c/st2_sync{d}_{c}',[8]),('g109b/st2_sync{d}_{c}',[16,24])]*(p=='TurboVLA'):
        for d in ds:
            for c,v in [('rand_v10',10),('rand_v5',5)]:
                ok=n=0
                for f in glob.glob(R+pat.format(d=d,c=c)+'_sc[1-4]000_t*.json'):
                    for r in json.load(open(f))['rows']:
                        if r['t_lift'] is not None and r['t_lift']<30: continue
                        ok+=r['ok']; n+=1
                if n>=100 and not any(q['d']==d and q['v']==v for q in P): P.append(dict(v=v,d=d,L=d*STEP,x=v*d*STEP,k=ok,n=n))
    return P
def nll(P,f):
    e=0.0
    for q in P:
        pr=min(max(f(q),1e-6),1-1e-6); e-=q['k']*np.log(pr)+(q['n']-q['k'])*np.log(1-pr)
    return e
def fitm(P,model):
    sig=lambda z:1/(1+np.exp(-z))
    def F(th):
        s5,s10=sig(th[0]),sig(th[1])
        if model=='A': return lambda q:(s5 if q['v']==5 else s10)*np.exp(-q['x']/np.exp(th[2]))
        if model=='C': return lambda q:(s5 if q['v']==5 else s10)*np.exp(-q['L']/np.exp(th[2]))
        return lambda q:(s5 if q['v']==5 else s10)*np.exp(-q['x']/np.exp(th[2] if q['v']==5 else th[3]))
    k=4 if model=='B' else 3; best=None
    for x0 in [np.log(2),np.log(6),np.log(20)]:
        r=minimize(lambda th:nll(P,F(th)),[1.0,0.5,x0,x0][:k],method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-6,fatol=1e-6))
        if best is None or r.fun<best.fun: best=r
    return best
print('\n=== registered law test (C33) ===')
for p in ['ours','TurboVLA']:
    P=lawpts(p); vs=sorted({q['v'] for q in P})
    print(p,'points:',[(q['v'],q['d'],round(100*q['k']/q['n'],1)) for q in sorted(P,key=lambda q:(q['v'],q['d']))])
    if vs!=[5,10] or min(sum(q['v']==v for q in P) for v in (5,10))<2: print(f'  {p}: needs >= 2 delays at each speed; test pending'); continue
    A,B,C=fitm(P,'A'),fitm(P,'B'),fitm(P,'C'); lr=2*(A.fun-B.fun); pv=chi2.sf(max(lr,0),1)
    print(f"  A displacement x0={np.exp(A.x[2]):.1f} cm nll {A.fun:.1f} | B per-speed x0 = {np.exp(B.x[2]):.1f} / {np.exp(B.x[3]):.1f} cm nll {B.fun:.1f} | C latency L0={np.exp(C.x[2]):.2f} s nll {C.fun:.1f}")
    print(f"  LRT B vs A: chi2 {lr:.2f}, p {pv:.3f}; A vs C: dNLL {C.fun-A.fun:+.1f} ({'displacement' if A.fun<C.fun else 'latency'} fits better)  ->",
          'DISPLACEMENT LAW HOLDS' if (pv>0.05 and A.fun<C.fun) else 'law not supported')
