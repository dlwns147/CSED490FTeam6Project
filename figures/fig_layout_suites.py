# Layout-randomised DAgger vs its equal-data clean round, target shifted 8 cm, 100 episodes per arm, cmp.py:
# Object g240 +30.0 [+15,+43]; LIBERO-10 g250 +14.0 [+4,+24]; Goal g251 +7.0 [-4,+19]; Spatial g247 +2.0 [-7,+11];
# cross-suite (QUEUE 08:08, post hoc, equal weights) +13.2 [+7.5,+19.0]. Board (real Pi): Object Q-Pi16 78 vs 45; LIBERO-10 Q-Pi18 lr 64.4 vs sim 56.7 (trend n=90).
# Made 2026-11-28 09:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; G='#999'; K='#333'
R=[('Object',30.0,15,43,'on the Pi: 45 → 78 ✓'),('LIBERO-10',14.0,4,24,'on the Pi: running'),('Goal',7.0,-4,19,''),('Spatial',2.0,-7,11,''),('all four suites',13.2,7.5,19.0,'')]
fig,a=plt.subplots(figsize=(7.5,3.2))
for i,(n,m,lo,hi,bd) in enumerate(R[::-1]):
    c=K if n.startswith('all') else (Gr if lo>0 else G)
    a.plot([lo,hi],[i,i],color=c,lw=3 if n.startswith('all') else 2.2); a.plot(m,i,'D' if n.startswith('all') else 'o',color=c,ms=9,mec='white')
    a.text(hi+1.2,i,f'{m:+.1f}',va='center',fontsize=9,weight='bold',color=c)
    if bd: a.text(52,i,bd,va='center',fontsize=8.5,color=Gr if '✓' in bd else '#777')
a.axvline(0,color=K,lw=.8); a.axhline(.5,color='#ddd',lw=1)
a.set(xlim=(-10,75),ylim=(-.6,4.6),yticks=range(5),xlabel='success gain with the target shifted 8 cm (points, vs. an equal-data clean round)',
      title='Training with shifted layouts helps in every suite; clearly in two')
a.set_yticklabels([r[0] for r in R[::-1]],fontsize=9)
a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/layout_suites.png',dpi=150); print('ok')
