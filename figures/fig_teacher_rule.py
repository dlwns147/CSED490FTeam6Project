# When does perturbation DAgger work? x = pi0.5 minus our dagger2 head under the perturbation (screen definition, P-TR);
# y = gain of the perturbation round over the equal-data clean round (cmp.py). Hollow = screened, stage-2 result pending.
# Points: viewpoint Spatial 30deg (pi0.5 96 vs 60; P-VP1 +32.0), layout Object (78 vs 48; P-LR +30.0), jump Object (84 vs 62; P-DD +19.0 DiD),
# layout Spatial (65 vs 50; P-LR-Sp +2.0 [-7,+11]); screens g249: LIBERO-10 73 vs 47 (+26), Goal 68 vs 56 (+12). pi0.5 memorisation index in labels.
# Made 2026-11-28 03:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; O='#D55E00'
fig,a=plt.subplots(figsize=(7,4.4))
D=[('camera 30°\n(Spatial)',36,32,16,47,Gr),('layout\n(Object, mem 6%)',30,30,15,43,Gr),('jump\n(Object)',22,19,11,28,Gr),('layout\n(Spatial, mem 46%)',15,2,-7,11,O)]
for n,x,y,lo,hi,c in D:
    a.plot([x,x],[lo,hi],color=c,lw=2,alpha=.6); a.plot(x,y,'o',color=c,ms=10,mec='white'); a.text(x+1,y,n,fontsize=8.5,va='center')
for n,x in [('LIBERO-10\n(mem 27%)',26),('Goal\n(mem 40%)',12)]:
    a.axvline(x,color='#777',ls=':',lw=1); a.plot(x,-12,'^',color='#777',mfc='white',ms=9,mew=1.5); a.text(x,-17,n,ha='center',va='top',fontsize=8.5,color='#555')
a.axhline(0,color='#333',lw=.8); a.plot([5,45],[5,45],ls='--',color='#bbb',lw=1); a.text(44.5,38,'gain = headroom',fontsize=8,color='#999',ha='right')
a.set(xlim=(5,45),ylim=(-24,52),xlabel='teacher − student under the perturbation (points)',ylabel='gain from the perturbed round (points)',
      title='Gain ≈ teacher headroom, except Spatial layout')
a.text(44,-22,'dotted: screened, result pending',ha='right',fontsize=8,color='#555')
a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/teacher_rule.png',dpi=150); print('ok')
