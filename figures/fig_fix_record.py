# Perturbation DAgger (pi0.5 labels the student's perturbed states) vs. its equal-data clean round, all in simulation, cmp.py / paired bootstrap:
# viewpoint 30 deg: Spatial g229 +32.0 [+16,+47]; LIBERO-10 g255 +46.0 [+30,+62]. layout 8 cm: Object g240 +30.0; LIBERO-10 g250 +14.0; Goal g251 +7.0; Spatial g247 +2.0.
# jump 6 cm: Object g242 +19.0 [+11,+27.5]. Official LIBERO-Plus camera g259: Spatial +11.7 [-1.7,+25]; L10 +18.3 [+5,+31.7]; layout Object -10.0, L10 -5.0.
# P-APP g262 held-out odd-id noise+background: Spatial +36.7 [+25,+48.3], Object +13.3 [+1.7,+25].
# Nov 29 00:40 UTC: P-APP-X g267 (app heads on LIBERO-PRO object): Spatial -2.0 [-12,+6], Object -2.0 [-6,0] (QUEUE 23:52);
#   P-SWAP g265 official LIBERO-PRO Object swap sw vs d3: 0.0 vs 2.0, -2.0 [-6,0] (10 tasks, task bootstrap, complete for Object).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; G='#999'; K='#333'; B='#0072B2'; Rd='#D55E00'; LB='#88B8DA'
# (group, suite, mean, lo, hi, board mark, kind) kind: in=same-family sim, off=official benchmark, app=P-APP, x=cross-generator / identity
R=[('Camera turned 30°','Spatial',32.0,16,47,'Pi ✓','in'),('','LIBERO-10',46.0,30,62,'Pi ✓ (61 = sim)','in'),
   ('Object moved 8 cm','Object',30.0,15,43,'Pi ✓','in'),('','LIBERO-10',14.0,4,24,'Pi ✓','in'),('','Goal',7.0,-4,19,'','in'),('','Spatial',2.0,-7,11,'','in'),
   ('Sudden 6 cm jump','Object',19.0,11,27.5,'Pi ✓','in'),
   ('Official LIBERO-Plus camera','Spatial',11.7,-1.7,25.0,'','off'),('','LIBERO-10',18.3,5.0,31.7,'','off'),
   ('Official LIBERO-Plus layout (adds distractors)','Object',-10.0,-23.3,3.3,'','off'),('','LIBERO-10',-5.0,-16.7,6.7,'','off'),
   ('LIBERO-Plus noise + background (P-APP, unseen tasks)','Spatial',36.7,25.0,48.3,'no harm ✓','app'),('','Object',13.3,1.7,25.0,'no harm ✓','app'),
   ('Same P-APP heads on LIBERO-PRO new objects','Spatial',-2.0,-12,6,'','x'),('','Object',-2.0,-6,0,'','x'),
   ('Swap DAgger on official LIBERO-PRO swap (P-SWAP)','Object',-2.0,-6,0,'','x')]
fig,a=plt.subplots(figsize=(8.4,7.4)); n=len(R)
for i,(grp,s,m,lo,hi,bd,k) in enumerate(R):
    y=n-1-i
    if k=='in': c=Gr if lo>0 else G; mk='o'
    elif k=='off': c=B if lo>0 else (Rd if m<0 else LB); mk='s'
    elif k=='app': c=Gr; mk='D'
    else: c=Rd; mk='X'
    a.plot([lo,hi],[y,y],color=c,lw=2.4); a.plot(m,y,mk,color=c,ms=9,mec='white')
    a.text(hi+1.5,y,f'{m:+.0f}' if m==int(m) else f'{m:+.1f}',va='center',fontsize=9,weight='bold',color=c)
    if bd: a.text(70,y,bd,va='center',fontsize=8.5,color=Gr)
    if grp: a.text(-50,y+.42,grp,fontsize=8.5,weight='bold',color=K)
a.axvline(0,color=K,lw=.8)
for y in [13.5,9.5,8.5,6.5,4.5,2.5,0.5]: a.axhline(y,color='#e5e5e5',lw=1)
a.set(xlim=(-26,92),ylim=(-.6,n-.2),yticks=range(n),xlabel='success gain vs. an equal-data clean round (points)',
      title='Gain from training under each perturbation\n(green: same family · blue/red: official tasks · ✕: other generator / object identity)')
a.set_yticklabels([r[1] for r in R][::-1],fontsize=9)
a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/fix_record.png',dpi=150); print('ok')
