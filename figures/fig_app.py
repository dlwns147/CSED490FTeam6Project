# P-APP (g262): appearance-perturbation DAgger (pi0.5 labels on even-id LIBERO-Plus Sensor-Noise + Background tasks) vs equal-data clean round,
# held-out odd-id tasks, 30 per (suite, category), 1 episode each. Spatial +36.7 [+25,+48.3], Object +13.3 [+1.7,+25] (task bootstrap, verified).
# Failure counts of 60 (QUEUE 21:28): Spatial no_lift 18 -> 2, after-lift 15 -> 9; Object no_lift 8 -> 1, after-lift 8 -> 7; misses ~0. Made 2026-11-28 21:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; G='#999'
R=[('Spatial · sensor noise',26.7,76.7),('Spatial · background',63.3,86.7),('Object · sensor noise',70.0,76.7),('Object · background',76.7,96.7)]
fig,(a,b)=plt.subplots(1,2,figsize=(12,3.4),gridspec_kw={'width_ratios':[1.3,1]})
for i,(n,c,v) in enumerate(R[::-1]):
    a.plot([c,v],[i,i],color='#ccc',lw=3,zorder=1); a.scatter([c],[i],color=G,s=70,zorder=2,label='clean round' if i==3 else None)
    a.scatter([v],[i],color=Gr,s=70,zorder=2,label='+ appearance round' if i==3 else None); a.text(v+2,i,f'+{v-c:.0f}',va='center',fontsize=9,weight='bold',color=Gr)
a.set(xlim=(0,110),yticks=range(4),xlabel='success % on held-out official tasks',title='(a) Training under noise / background, tested on unseen tasks')
a.set_yticklabels([r[0] for r in R[::-1]],fontsize=9); a.legend(frameon=False,fontsize=8.5,loc='lower left')
F=[('Spatial\nclean',18,15),('Spatial\n+ app',2,9),('Object\nclean',8,8),('Object\n+ app',1,7)]
for i,(n,nl,al) in enumerate(F):
    b.bar(i,nl,.6,color='#D55E00',label='closed but failed to lift' if i==0 else None); b.bar(i,al,.6,bottom=nl,color='#E69F00',label='failed after the lift' if i==0 else None)
    b.text(i,nl+al+.6,f'{nl+al}',ha='center',fontsize=9)
b.set(xticks=range(4),ylim=(0,38),ylabel='failed episodes of 60',title='(b) What it removes: failed lifts'); b.set_xticklabels([f[0] for f in F],fontsize=8.5)
b.legend(frameon=False,fontsize=8.5)
for x in (a,b): x.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/app.png',dpi=150); print('ok')
