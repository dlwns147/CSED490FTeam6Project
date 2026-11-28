# (a) Every attempt to lift the Spatial DAgger head beyond its plateau, as (variant - reference), 10 cm/s, release belt, no exclusion, n = 200, paired cluster bootstrap.
#     g144 round 3 vs round 2; g152 uniform mix vs 50/50; g151 RMD vs DAgger r1 (equal teacher budget); g169 wide head (w2048, 6 blocks, ~6x FLOPs) vs dagger3; g168 dagger2 E5 vs E8; g172 dagger2 + self-imitation vs dagger2.
# (b) g170: one head trained on both suites' demos + DAgger r1-2 vs the per-suite heads (g141 / g162). Rule: point >= -3 on each suite.
# Made 2026-11-24 03:45 UTC; g172 row added 06:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; B='#0072B2'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.7),gridspec_kw={'width_ratios':[1.25,1]})
R=[('3rd DAgger round (g144)',-2.5,-8.5,3.0),('more DAgger data in the mix (g152)',1.0,-4.0,6.0),
   ('counterfactual teacher queries, RMD (g151)',-1.5,-7.5,4.5),('6× bigger head (g169)',-0.5,-4.0,3.0),('replan every 5 steps, round-2 head (g168)',0.0,-5.5,5.5),('+ own successful rollouts (g172)',-1.0,-5.0,2.5)]
for i,(n,m,lo,hi) in enumerate(R[::-1]):
    a.plot([lo,hi],[i,i],color=G,lw=2); a.plot(m,i,'o',color='#444',ms=8,mec='white'); a.text(m,i+.2,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=8)
a.axvline(0,color='#333',lw=.8); a.axvspan(-3,3,color='#eee',zorder=0)
a.set_yticks(range(len(R))); a.set_yticklabels([r[0] for r in R[::-1]],fontsize=8.5); a.set_ylim(-.5,len(R)-.3)
a.set(xlim=(-11,9),xlabel='variant − reference DAgger head (points, Spatial 10 cm/s)',title='(a) Nothing we tried moves the Spatial plateau (~61-64%)')
x=np.arange(2); w=.36
per=[63.5,85.0]; both=[60.5,84.5]
for dx,v,c,lab in [(-w/2,per,Gr,'one head per suite'),(w/2,both,B,'one head for both suites')]:
    b.bar(x+dx,v,w-.04,color=c,label=lab)
    for xi,vi in zip(x+dx,v): lo,hi=wil(vi); b.plot([xi,xi],[vi-lo,vi+hi],color='#333',lw=1); b.text(xi,vi+hi+1,f'{vi:.1f}',ha='center',fontsize=8.5)
b.text(0,40,'−3.0 [−7.5, +1.0]',ha='center',fontsize=8.5,weight='bold',color='white',bbox=dict(fc='#333',ec='none')); b.text(1,40,'−0.5 [−5.0, +4.5]',ha='center',fontsize=8.5,weight='bold',color='white',bbox=dict(fc='#333',ec='none'))
b.set(xticks=x,ylim=(30,100),ylabel='success % at 10 cm/s (no exclusion)',title='(b) One 12M head absorbs both suites (rule: ≥ −3)')
b.set_xticklabels(['Spatial','Object']); b.legend(fontsize=8,frameon=False,loc='upper left')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='x' if ax is a else 'y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/plateau_joint.png',dpi=150); print('ok')
