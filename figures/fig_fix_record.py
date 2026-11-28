# Perturbation DAgger (pi0.5 labels the student's perturbed states) vs. its equal-data clean round, all in simulation, cmp.py / paired bootstrap:
# viewpoint 30 deg: Spatial g229 pv30 vs d330 +32.0 [+16,+47]; LIBERO-10 g255 vpcam30 vs d3cam30 +46.0 [+30,+62].
# layout 8 cm: Object g240 +30.0 [+15,+43]; LIBERO-10 g250 +14.0 [+4,+24]; Goal g251 +7.0 [-4,+19]; Spatial g247 +2.0 [-7,+11].
# jump 6 cm: Object g242 +19.0 [+11,+27.5].
# Official LIBERO-Plus Camera (g259, 60 tasks, task bootstrap): Spatial pv vs d3 +11.7 [-1.7,+25.0] (complete); LIBERO-10 vp vs d3 trend n=16/60.
# 13:08-13:32 UTC: L10 camera +18.3 [+5,+31.7]; Object layout -10.0 [-23.3,+3.3]; L10 layout -5.0 [-16.7,+6.7] (QUEUE). Q-Pi18 board +18.0 [+8,+29].
# Board marks: Q-Pi10 camera Spatial 79->94, Q-Pi16 layout Object 45->78, Q-Pi17 jump Object 86. Made 2026-11-28 12:50 UTC; official rows added 15:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; G='#999'; K='#333'; B='#0072B2'
R=[('Camera turned 30°','Spatial',32.0,16,47,'Pi ✓'),('','LIBERO-10',46.0,30,62,''),
   ('Object moved 8 cm','Object',30.0,15,43,'Pi ✓'),('','LIBERO-10',14.0,4,24,'Pi ✓'),('','Goal',7.0,-4,19,''),('','Spatial',2.0,-7,11,''),
   ('Sudden 6 cm jump','Object',19.0,11,27.5,'Pi ✓'),
   ('Official LIBERO-Plus camera','Spatial',11.7,-1.7,25.0,''),('','LIBERO-10',18.3,5.0,31.7,''),
   ('Official LIBERO-Plus layout','Object',-10.0,-23.3,3.3,''),('','LIBERO-10',-5.0,-16.7,6.7,'')]
fig,a=plt.subplots(figsize=(8.2,5.6)); n=len(R)
for i,(grp,s,m,lo,hi,bd) in enumerate(R):
    y=n-1-i; off=y<=3; c=(B if lo>0 else ('#D55E00' if m<0 else '#88B8DA')) if off else (Gr if lo>0 else G)
    a.plot([lo,hi],[y,y],color=c,lw=2.4); a.plot(m,y,'s' if off else 'o',color=c,ms=9,mec='white')
    a.text(hi+1.5,y,f'{m:+.0f}' if m==int(m) else f'{m:+.1f}',va='center',fontsize=9,weight='bold',color=c)
    if bd: a.text(76,y,bd,va='center',fontsize=8.5,color=Gr if '✓' in bd else '#777')
    if grp: a.text(-50,y+.42,grp,fontsize=8.5,weight='bold',color=K)
a.axvline(0,color=K,lw=.8)
for y in [8.5,4.5,3.5,1.5]: a.axhline(y,color='#e5e5e5',lw=1)
a.set(xlim=(-26,84),ylim=(-.6,n-.2),yticks=range(n),xlabel='success gain vs. an equal-data clean round (points)',
      title='Gain from training under each perturbation (green: our tests; blue / red: official)')
a.set_yticklabels([r[1] for r in R][::-1],fontsize=9)
a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/fix_record.png',dpi=150); print('ok')
