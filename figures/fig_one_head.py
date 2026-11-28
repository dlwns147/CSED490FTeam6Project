# P-A (g222): one 21M head trained on all four suites' demos + DAgger r1-r2 vs. the per-suite DAgger round-2 heads (g141, g162, g205, g216).
# Release belt 10 cm/s, async d2, E8, no exclusion, n = 200 (Goal 160). Differences: cmp.py (my computation, 18:40 UTC; the other session's verdict pending).
# Rule (fixed before data, QUEUE 17:40): point >= -3 on every suite. Made 2026-11-26 18:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; B='#0072B2'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
S=[('Spatial',63.5,59.5,200,-4.0,-11.0,3.0),('Object',85.0,84.5,200,-0.5,-6.0,5.0),('Goal',65.0,64.4,160,-0.6,-6.2,5.6),('LIBERO-10',68.5,65.5,200,-3.0,-9.0,3.0)]
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),gridspec_kw={'width_ratios':[1.4,1]})
x=np.arange(4); w=.36
for dx,k,c,l in [(-w/2,1,Gr,'one head per suite (4 files)'),(w/2,2,B,'one head for all 40 tasks (1 file)')]:
    for i,s in enumerate(S):
        v=s[k]; lo,hi=wil(v,s[3]); a.bar(i+dx,v,w-.04,color=c,label=l if i==0 else None); a.plot([i+dx]*2,[v-lo,v+hi],color='#333',lw=1)
        a.text(i+dx,v/2,f'{v:.1f}',ha='center',color='white',fontsize=8.5,weight='bold')
a.set(xticks=x,ylim=(0,100),ylabel='success % at 10 cm/s (simulation)',title='(a) Same 21M size, one file instead of four'); a.set_xticklabels([s[0] for s in S])
a.legend(fontsize=8,frameon=False,loc='upper left',ncol=2)
for i,s in enumerate(S[::-1]):
    n,_,_,_,m,lo,hi=s; ok=m>=-3; c=B if ok else '#D55E00'
    b.plot([lo,hi],[i,i],color=c,lw=2.2); b.plot(m,i,'o',color=c,ms=9,mec='white'); b.text(m,i+.2,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=8)
b.axvline(0,color='#333',lw=.8); b.axvline(-3,color='#D55E00',ls='--',lw=1.2); b.text(-3.2,3.45,'margin −3',color='#D55E00',fontsize=8,ha='right')
b.set(yticks=range(4),ylim=(-.5,3.6),xlim=(-12,7),xlabel='one head − per-suite head (points)',title='(b) Rule: point ≥ −3 on every suite')
b.set_yticklabels([s[0] for s in S[::-1]])
for ax in (a,b): ax.spines[['top','right']].set_visible(False)
a.grid(color='#eee',axis='y'); b.grid(color='#eee',axis='x')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/one_head.png',dpi=150); print('ok')
