# DAgger (2 rounds, pi0.5 labels) vs demo-only head on Spatial across belt speed. Release belt, async d2, E8, no exclusion, n = 200 per point, belt seeds 5000-8000.
# still: g141 tri / g132 tri; 5 and 15 cm/s: g166; 10 cm/s: g141 / g147. Paired cluster bootstrap (40 clusters). DAgger collected at {0, 5, 10} cm/s.
# Made 2026-11-24 00:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.3),gridspec_kw={'width_ratios':[1.2,1]})
v=[0,5,10,15]; demo=[92.0,68.0,54.0,47.0]; dag=[99.0,83.5,63.5,61.5]
a.axvspan(12.5,16.5,color='#f3f3f3'); a.text(14.5,96,'speed never seen\nin DAgger collection',ha='center',fontsize=8,color='#555')
a.plot(v,dag,'-o',color=Gr,lw=2,ms=8,mec='white',label='DAgger 2 rounds (π0.5 labels)')
a.plot(v,demo,'-^',color=G,lw=2,ms=8,mec='white',label='demo-only head')
for x,y1,y2 in zip(v,dag,demo): a.text(x+.35,y1+1.2,f'{y1:.1f}',fontsize=8); a.text(x+.35,y2-3.5,f'{y2:.1f}',fontsize=8)
a.set(xlim=(-1,16.5),ylim=(40,104),xticks=v,xlabel='belt speed (cm/s)',ylabel='success % (no exclusion)',title='(a) Spatial: the DAgger head is better at every speed')
a.legend(fontsize=8,frameon=False,loc='lower left')
d=[(7.0,1.5,14.0),(15.5,9.5,21.0),(9.5,3.5,15.5),(14.5,7.0,22.0)]
for i,(m,lo,hi) in enumerate(d):
    b.bar(i,m,.55,color=Gr,alpha=.85 if i!=2 else .5); b.plot([i,i],[lo,hi],color='#333',lw=1.2); b.text(i,hi+.7,f'{m:+.1f}\n[{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=8)
b.axhline(0,color='#333',lw=.8)
b.set(xticks=range(4),ylim=(0,28),ylabel='DAgger − demo (points)',title='(b) The gain at 10 cm/s is the smallest moving-belt gain')
b.set_xticklabels(['still','5 cm/s','10 cm/s\n(development)','15 cm/s\n(unseen)'])
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/speed_scope.png',dpi=150); print('ok')
