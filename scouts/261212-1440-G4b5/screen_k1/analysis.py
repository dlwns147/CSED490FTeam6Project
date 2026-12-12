import json,numpy as np
from scipy import stats
C=json.load(open('cells.json'))
def arm(g,prefix):
    d={}
    for a,c in C[g].items():
        if a.startswith(prefix): d.update({tuple(map(int,k.split(','))):v[0] for k,v in c.items()})
    return d
P={
 'lr-d2 (Q-Pi18, 8cm)':(arm('g254','pilr'),arm('g254','pidag2')),
 'vp-d2 (Q-Pi21, 30deg)':(arm('g266','pivp'),arm('g266','pidag2')),
 'bcvp-vp (Q-Pi24 vs 21, 30deg)':(arm('g280','pibcvp'),arm('g266','pivp')),
 'mix-d2 30deg (Q-Pi23)':(arm('g275','pimixcam30'),arm('g266','pidag2')),
 'mix-lr 8cm (Q-Pi23 vs 18)':(arm('g275','pimix_pro'),arm('g254','pilr')),
 'hyb-lr 8cm (Q-Pi29 vs 18)':(arm('g291','pihyb_pro'),arm('g254','pilr')),
 'hyb-mix 30deg (Q-Pi29 vs 23)':(arm('g291','pihybcam'),arm('g275','pimixcam30')),
 'mix-vp 30deg (Q-Pi23 vs 21)':(arm('g275','pimixcam30'),arm('g266','pivp')),
}
rng=np.random.default_rng(20261201)
res={}
T=10
def hw_proj(tau2,sw2,m,alpha):
    q=stats.t.ppf(1-alpha/2,T-1)
    return q*np.sqrt((tau2+sw2/m)/T)
rows=[]
for nm,(a,b) in P.items():
    keys=sorted(set(a)&set(b))
    X=np.zeros((T,10))
    for (t,i) in keys: X[t,i]=a[(t,i)]-b[(t,i)]
    n=len(keys); disc=np.mean(np.abs(X)); d=X.mean(); dt=X.mean(1)
    sw2=X.var(1,ddof=1).mean(); tau2=max(0,dt.var(ddof=1)-sw2/10)
    # observed task-clustered widths at m=10, simultaneous alpha=.05/3 : t and bootstrap
    q=stats.t.ppf(1-0.05/6,T-1); hw_t=q*dt.std(ddof=1)/np.sqrt(T)
    bs=np.array([dt[rng.integers(0,T,T)].mean() for _ in range(20000)])
    lo,hi=np.percentile(bs,[100*0.05/6,100*(1-0.05/6)]); hw_b=(hi-lo)/2
    rows.append((nm,n,d,disc,sw2,tau2,hw_t,hw_b))
    print(f"{nm:34s} n={n} diff={100*d:+.1f}pp disc={100*disc:.0f}% sw2={sw2:.3f} tau2={tau2:.4f} obs_hw(m=10,t,Holm3)={100*hw_t:.1f}pp boot={100*hw_b:.1f}pp")
# projection for m = cells/task
print("m cells/task, per-arm episodes, hw (pp) for low/mid/high sets")
for nm,n,d,disc,sw2,tau2,_,_ in rows: pass
lo=min(rows,key=lambda r:r[3]); hi=max(rows,key=lambda r:r[3])
print("lowest disc:",lo[0],lo[3],"highest:",hi[0],hi[3])
# pooled over small-effect pairs (diff < 15pp): bcvp-vp, mix-lr, hyb-lr, hyb-mix, mix-vp, mix-d2? 
small=[r for r in rows if abs(r[2])<0.15]
sw_s=np.mean([r[4] for r in small]); tau_s=np.mean([r[5] for r in small])
big=[r for r in rows if abs(r[2])>=0.15]
print("small-effect pairs",[r[0] for r in small],"sw2 %.3f tau2 %.4f"%(sw_s,tau_s))
sets={'low (min sw2,tau2 over pairs)':(min(r[4] for r in rows),min(r[5] for r in rows)),
      'small-effect mean':(sw_s,tau_s),
      'high (max sw2,tau2 over pairs)':(max(r[4] for r in rows),max(r[5] for r in rows))}
print(sets)
sec=87.0
for nm,(sw2,tau2) in sets.items():
    print(nm)
    for m in [5,10,15,20,25,30,40,50]:
        print(f"  m={m:2d} cells/task N={10*m:3d} hw={100*hw_proj(tau2,sw2,m,0.05/3):5.1f}pp  board-h(3 arms, median 87s/ep)={3*10*m*87/3600:5.1f}  (p90 160s: {3*10*m*160/3600:5.1f})")
    # largest m within 12h
    mmax=int(12*3600/(3*10*sec)); print("  m_max@12h median:",mmax,"hw",100*hw_proj(tau2,sw2,mmax,0.05/3))
    mmax9=int(12*3600/(3*10*160)); print("  m_max@12h p90:",mmax9,"hw",100*hw_proj(tau2,sw2,mmax9,0.05/3))
    # m for 6pp
    for m in range(1,400):
        if 100*hw_proj(tau2,sw2,m,0.05/3)<=6: print("  m for <=6pp:",m,"N=",10*m,"board-h median %.1f p90 %.1f"%(3*10*m*87/3600,3*10*m*160/3600)); break
    else:
        floor=100*hw_proj(tau2,sw2,1e9,0.05/3); print("  never <=6pp; floor with infinite cells/task:",floor,"pp (between-task tau2 only); would need more tasks")
