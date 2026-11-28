# Execution interval E (actions executed from each 16-step plan before replanning). Release belt 10 cm/s, async d2, no exclusion, belt seeds 5000-8000.
# (a) Spatial dagger3: g144 (E8), g154 (E5), g160 (E3, E6); demo-only g147 / g157; si3v g121 / g159; stitched labels g161. pi0.5 g127 (native E5).
# (b) E5 - E8 by head and suite, paired cluster bootstrap: g157, g159, g154, g156 (real Pi, dagger2, n = 100), g165 (Object dagger2).
# + g168 (dagger2 Spatial E5). Made 2026-11-24 03:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
B='#0072B2'; P='#CC79A7'; Gr='#009E73'; G='#888'; O='#E69F00'; V='#D55E00'
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.6),gridspec_kw={'width_ratios':[1.25,1]})
a.axvspan(.5,5.5,color=P,alpha=.07); a.text(3.9,85.5,"π0.5 executes only actions 1-5\nof each plan it is queried for",ha='center',fontsize=8,color=P)
L=[('DAgger round 3 (π0.5 labels)',[3,5,6,8],[68.5,68.5,62.0,61.0],Gr,'o','-'),
   ('same data, stitched labels (g161)',[5,8],[64.0,63.5],O,'D','--'),
   ('shipped si3v (self-imitation)',[5,8],[56.0,58.0],B,'s','-'),
   ('demo-only head',[5,8],[54.5,54.0],G,'^','-')]
for n,x,y,c,m,ls in L:
    a.plot(x,y,ls,color=c,marker=m,ms=8,lw=2,label=n,mec='white')
    for xi,yi in zip(x,y): a.text(xi+.15,yi+(-2.4 if c==G else .8),f'{yi:.1f}',fontsize=8,color='#222')
a.annotate('',xy=(6,62.4),xytext=(5,68.2),arrowprops=dict(arrowstyle='->',color='#333'))
a.text(5.6,67.3,'cliff: −6.5\n[−11.5, −2.0]',fontsize=8,weight='bold')
a.axhline(73.5,color=P,ls=':',lw=1.4); a.text(8.6,73.9,'π0.5 73.5',color=P,fontsize=8,ha='right')
a.set(xlim=(2.3,8.7),ylim=(50,90),xticks=[3,5,6,8],xlabel='actions executed per plan (E)',ylabel='success % at 10 cm/s (no exclusion)',
      title='(a) Spatial: the distilled head drops after π0.5\'s horizon')
a.legend(fontsize=7.5,frameon=False,loc='lower left')
R=[('Spatial, demo-only',.5,-5,6,G),('Spatial, si3v (consistency prediction ≥ +4)',-2,-6.5,2,B),('Spatial, DAgger r3',7.5,3,12.5,Gr),
   ('Spatial, DAgger r2 (g168)',0.0,-5.5,5.5,Gr),('Spatial, DAgger r2 on the real Pi',7.0,-1,16,Gr),('Object, DAgger r2',-5.5,-10,-.5,V)]
for i,(n,m,lo,hi,c) in enumerate(R[::-1]):
    b.plot([lo,hi],[i,i],color=c,lw=2); b.plot(m,i,'o',color=c,ms=9,mec='white'); b.text(m,i+.22,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',va='bottom',fontsize=8,ha='center')
b.axvline(0,color='#333',lw=.8)
b.set_ylim(-.5,len(R)-.3); b.set_yticks(range(len(R))); b.set_yticklabels([r[0] for r in R[::-1]],fontsize=8)
b.set(xlim=(-12,18),xlabel='E5 − E8 (points, 10 cm/s)',title='(b) …but the gain shows for one head only')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/exec_interval.png',dpi=150); print('ok')
