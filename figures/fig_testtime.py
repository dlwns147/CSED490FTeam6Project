# Every decision-time method tried on the Spatial DAgger round-2 head (g141, 63.5), release belt 10 cm/s, no exclusion, n = 200 per arm,
# paired cluster bootstrap vs. the head alone (cmp.py, verified). Hybrid Pi <-> pi0.5: g207 (u-trigger 32%, aligned every call), g208 (fixed 32%, CI from cmp.py 07:57),
# g209 (every call, arm held 150 ms; zero delay). Best-of-K with a perfect pi0.5-matching selector (oracle): g212 K4 / K16. pi0.5 server-only: g127 (0 ms), g130 (100 ms).
# Made 2026-11-26 07:57 UTC; DART row (g217 dag2dart vs g141, cmp.py) added 12:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P='#CC79A7'; B='#0072B2'; O='#E69F00'
R=[('call π0.5 on 32% of decisions, uncertainty trigger',-2.0,-6.5,2.5,P),
   ('call π0.5 on 32%, fixed schedule (VLA-ULAP)',-1.5,-7.5,4.0,P),
   ('call π0.5 at every decision, arm held 150 ms',3.5,-3.0,10.5,P),
   ('call π0.5 at every decision, zero delay',2.5,-4.0,9.0,P),
   ('best of 4 own plans, perfect selector (oracle)',1.5,-2.5,5.5,B),
   ('best of 16 own plans, perfect selector (oracle)',-1.5,-5.5,2.5,B),
   ('training: DART-style noisy DAgger round (g217)',0.5,-5.0,6.0,'#E69F00')]
fig,a=plt.subplots(figsize=(9,4.3))
for i,(n,m,lo,hi,c) in enumerate(R[::-1]):
    if lo is not None: a.plot([lo,hi],[i,i],color=c,lw=2.2); t=f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]'
    else: t=f'{m:+.1f}'
    a.plot(m,i,'o',color=c,ms=9,mec='white'); a.text(m,i+.22,t,ha='center',fontsize=8)
a.axvline(0,color='#333',lw=.8)
a.axvline(10.0,color=P,ls=':',lw=1.4); a.text(10.15,4.6,'π0.5 alone,\n0 ms\n(+10.0)',color=P,fontsize=8,ha='left')
a.axvline(6.5,color=P,ls='--',lw=1); a.text(6.65,.3,'π0.5 server,\n100 ms\n(+6.5)',color=P,fontsize=8,ha='left')
a.set_yticks(range(len(R))); a.set_yticklabels([r[0] for r in R[::-1]],fontsize=8.5); a.set_ylim(-.6,len(R)-.2)
a.set(xlim=(-8,13),xlabel='method − head alone (points, Spatial 10 cm/s; head alone = 63.5)',
      title='Nothing lifts the Spatial head (all CIs include 0)')
a.spines[['top','right']].set_visible(False); a.grid(color='#eee',axis='x')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/testtime.png',dpi=150); print('ok')
