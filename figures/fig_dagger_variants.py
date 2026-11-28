# Six principled attempts to lift the DAgger head (and break the Spatial tie with TurboVLA), Nov 24 20:05 - 23:55 UTC.
# (a) variant - dagger2 (same suite), release belt 10 cm/s, belt seeds 5000-8000, n = 200 per arm, no exclusion, paired cluster bootstrap (cmp.py, verified 00:40 UTC Nov 25).
#     3rd round g144 vs g141; takeover g185; 3-head ensemble g186; outcome filter (succ-only) g187; class balance g188. Object refs g162.
# (b) g184 takeover collection (400 episodes, belt 0/5/10, seeds 71000-74000), split by trigger; my computation from dagger_tk1/*.json.
# Made 2026-11-25 00:45 UTC; g192 (M1, OFT-labelled 3rd round) row added 06:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; V='#D55E00'; G='#888'; P='#CC79A7'
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.8),gridspec_kw={'width_ratios':[1.35,1]})
R=[('3rd DAgger round (g144)',(-2.5,-8.5,3.0),None),
   ('3rd round labelled by OpenVLA-OFT (g192)',(0.5,-4.0,5.0),None),
   ('π0.5 takes over stalled episodes, TILDE (g185)',(0.0,-4.5,4.5),None),
   ('average 3 seed heads\' plans (g186)',(-3.0,-8.0,2.0),(-3.5,-7.5,0.5)),
   ('keep only successful episodes (g187)',(-5.0,-9.5,-0.5),(-7.5,-12.5,-2.5)),
   ('up-weight failed episodes (g188)',(0.0,-3.5,4.0),(1.0,-3.0,5.0))]
for i,(n,s,o) in enumerate(R[::-1]):
    for d,c,off,lab in [(s,Gr,.13,'Spatial'),(o,V,-.13,'Object')]:
        if d is None: continue
        m,lo,hi=d; a.plot([lo,hi],[i+off]*2,color=c,lw=2); a.plot(m,i+off,'o',color=c,ms=8,mec='white',label=lab if i==2 else None)
        a.text(hi+.4,i+off,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',va='center',fontsize=7.8)
a.axvline(0,color='#333',lw=.8)
a.set_yticks(range(len(R))); a.set_yticklabels([r[0] for r in R[::-1]],fontsize=8.5); a.set_ylim(-.6,len(R)-.4)
a.set(xlim=(-14,12),xlabel='variant − plain DAgger head (points, 10 cm/s)',title='(a) Nothing beats plain DAgger, with either teacher')
a.legend(fontsize=8,frameon=False,loc='lower left')
# (b) takeover funnel
cats=['not lifted by\nstep 97','lifted, not placed\nby step 143']; tk=[8,63]; rec=[4,10]
x=np.arange(2)
b.bar(x,tk,.55,color='#ddd',label='π0.5 took over')
b.bar(x,rec,.55,color=P,label='π0.5 recovered')
for xi,t,r in zip(x,tk,rec): b.text(xi,t+1.2,f'{r} / {t} = {100*r/t:.0f}%',ha='center',fontsize=9,weight='bold')
b.text(.5,52,'400 student episodes → 71 taken over (17.8%)\n→ 14 recovered (19.7%)\nepisode cap 282 steps: ≥ 136 steps left after\nthe late trigger (a whole successful episode takes ~75)',ha='center',fontsize=8,color='#333')
b.set_xticks(x); b.set_xticklabels(cats,fontsize=8.5)
b.set(ylim=(0,72),ylabel='episodes (g184 collection)',title='(b) π0.5 rarely rescues the student\'s stuck states')
b.legend(fontsize=8,frameon=False,loc='upper left')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='x' if ax is a else 'y'); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/dagger_variants.png',dpi=150); print('ok')
