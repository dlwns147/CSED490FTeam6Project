# Privileged camera distillation (dagger2cam: one DAgger round driven under blur 1.5 px + noise 2%, pi0.5 labels the CLEAN frames).
# Spatial, release belt 10 cm/s, async d2, E8, belt seeds 5000-8000, n = 200 per bar, no exclusion, paired cluster bootstrap (40 clusters).
# clean: g141 dagger2, g144 dagger3, g176 dagger2cam. 1.5px+2%: g173, g177, g176. A = 0.75 px + 4% noise, B = 1.0 px + brightness x0.7: g178 (unseen in training).
# Made 2026-11-24 09:38 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Patch
Gr='#009E73'; O='#E69F00'; V='#D55E00'; G='#888'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.8),gridspec_kw={'width_ratios':[1.3,1]})
C=['clean','blur 1.5 px\n+ noise 2%\n(trained on)','A: blur 0.75 px\n+ noise 4%\n(unseen)','B: blur 1.0 px\n+ dark ×0.7\n(unseen)']
S=[('DAgger r2 (clean training)',[63.5,26.0,61.0,50.0],Gr),('DAgger r3 (clean 3rd round)',[61.0,13.5,None,None],G),('DAgger r2 + privileged camera round',[61.0,62.0,62.0,60.0],V)]
w=.27
for j,(n,v,c) in enumerate(S):
    for i,y in enumerate(v):
        if y is None: continue
        xx=i+(j-1)*w; a.bar(xx,y,w-.03,color=c)
        lo,hi=wil(y); a.plot([xx]*2,[y-lo,y+hi],color='#333',lw=1); a.text(xx,y+hi+1,f'{y:.0f}' if y==int(y) else f'{y:.1f}',ha='center',fontsize=7.5)
a.axvspan(.5,1.5,color='#f3f3f3',zorder=0)
a.set(xticks=range(4),ylim=(0,92),ylabel='success % at 10 cm/s (no exclusion)',title='(a) One privileged round restores the clean level')
a.set_xticklabels(C,fontsize=8); a.legend(handles=[Patch(fc=c,label=n) for n,_,c in S],fontsize=8,frameon=False,loc='upper right',ncol=1,bbox_to_anchor=(1,1.02))
R=[('privileged − r2, trained degradation (g176)',36.0,26.5,45.5,V),('privileged − clean r3, same (g177)',48.5,39.0,58.0,V),
   ('privileged − r2, unseen B (g178)',10.0,3.5,17.0,V),('privileged − r2, unseen A (g178)',1.0,-4.5,7.0,G),
   ('privileged − r2, clean (no harm ≥ −3)',-2.5,-7.5,2.5,G),('clean r3 − r2 under blur (my computation)',-12.5,-19.5,-6.0,G)]
for i,(n,m,lo,hi,c) in enumerate(R[::-1]):
    b.plot([lo,hi],[i,i],color=c,lw=2); b.plot(m,i,'o',color=c,ms=9,mec='white'); b.text(m,i+.22,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=8)
b.axvline(0,color='#333',lw=.8)
b.set_ylim(-.5,len(R)-.3); b.set_yticks(range(len(R))); b.set_yticklabels([r[0] for r in R[::-1]],fontsize=8)
b.set(xlim=(-25,62),xlabel='difference (points, Spatial 10 cm/s)',title='(b) The gain is from degraded-frame training')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y' if ax is a else 'x')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/camera_fix.png',dpi=150); print('ok')
