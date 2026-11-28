# Official harder benchmarks, simulation, 1 episode per task, no exclusion. Made 2026-11-28 12:50 UTC; complete data 15:45 UTC.
# (a) LIBERO-Plus g256 (420 sampled tasks, 60 per category): ours (dagger2, deployment delay 2), TurboVLA and pi0.5 (delay 0, benchmark protocol).
#     overall ours 47.1, TurboVLA 46.0, pi0.5 84.5; ours-turbo +1.2 [-4.6,+7.0]; ours-pi0.5 -37.4 [-42.4,-31.9] (task bootstrap).
#     Board marker: Q-Pi19 g257 trend 92/120 tasks, board 53.3 vs sim 47.8 same tasks.
# (b) P-BENCH-IC g261 vs g256: ours with the base instruction vs the official suffix-tagged one, 360 tasks, +13.1 [+8.1,+17.8].
# (c) LIBERO-PRO g258 complete, 40 tasks x 3 init per perturbation, all three policies: ours 38.3, TurboVLA 37.5, pi0.5 52.3; ours-turbo +0.8 [-3.3,+4.8].
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; O='#E69F00'; P='#CC79A7'; G='#bbb'
C=[('Sensor\nnoise',21.7,31.7,90.0),('Back-\nground',40.0,51.7,93.3),('Layout',41.7,46.7,81.7),('Camera',31.7,26.7,68.3),
   ('Light',68.3,60.0,98.3),('Language',68.3,66.7,90.0),('Robot\ninit',58.3,38.3,70.0)]
fig,ax=plt.subplots(1,3,figsize=(16,4.3),gridspec_kw={'width_ratios':[1.9,1.2,1.1]})
a=ax[0]; w=.27
for i,(n,o,t,p) in enumerate(C):
    for j,(v,c,l) in enumerate([(o,Gr,'ours (2-step delay)'),(t,O,'TurboVLA (no delay)'),(p,P,'π0.5 (no delay)')]):
        a.bar(i+(j-1)*w,v,w-.02,color=c,label=l if i==0 else None); a.text(i+(j-1)*w,v+1.2,f'{v:.0f}',ha='center',fontsize=7.5)
a.set(xticks=range(len(C)),ylim=(0,122),ylabel='success %',title='(a) LIBERO-Plus: ours 47 ≈ TurboVLA 46 ≪ π0.5 85')
a.set_xticklabels([c[0] for c in C],fontsize=8.5); a.legend(frameon=False,fontsize=8,ncol=3,loc='upper left',bbox_to_anchor=(0,1.02))
a.text(6.45,103,'sorted by gap to π0.5 →',ha='right',fontsize=7.5,color='#777')
b=ax[1]; I=[('Robot\ninit',58.3,81.7),('Camera',31.7,48.3),('Sensor\nnoise',21.7,36.7),('Back-\nground',40.0,53.3),('Light',68.3,76.7),('Layout',41.7,43.3)]
for i,(n,s,bs) in enumerate(I):
    b.plot([i,i],[s,bs],color=G,lw=2.5,zorder=1); b.scatter([i],[s],color='#777',s=55,zorder=2,label='official tagged instruction' if i==0 else None)
    b.scatter([i],[bs],color=Gr,s=55,zorder=2,label='same task, plain instruction' if i==0 else None); b.text(i+.12,bs,f'+{bs-s:.0f}',fontsize=8.5,va='center')
b.set(xticks=range(len(I)),ylim=(0,100),title='(b) ours: the tag in the instruction costs 13 points'); b.set_xticklabels([x[0] for x in I],fontsize=8.5)
b.legend(frameon=False,fontsize=8,loc='upper right')
c=ax[2]; Q=[('reworded\ninstruction',80.0,77.5,95.0),('new object\nlooks',67.5,63.3,87.5),('positions\nswapped',0.8,5.0,22.5),('new task',5.0,4.2,4.2)]
for i,(n,o,t,p) in enumerate(Q):
    for j,(v,cl) in enumerate([(o,Gr),(t,O),(p,P)]):
        c.bar(i+(j-1)*w,v,w-.02,color=cl); c.text(i+(j-1)*w,v+1.2,f'{v:.0f}',ha='center',fontsize=7.5)
c.set(xticks=range(4),ylim=(0,108),title='(c) LIBERO-PRO: 38 ≈ 38 < π0.5 52'); c.set_xticklabels([q[0] for q in Q],fontsize=8)
for s in ax: s.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/benchmarks.png',dpi=150); print('ok')
