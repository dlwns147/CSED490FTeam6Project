# (a) Q-Pi7 / Q-Pi8 on the real Pi 5 + Hailo-8L: w 512 vs. shipped w 1024 head. Success: Spatial 10 cm/s, same 40 cells, n = 200 each (g226 vs. g156+g219 pooled; cmp.py +0.0 [-5.5, +5.5], verified 03:40 UTC).
#     Decision time / two-step share: board logs (QUEUE 02:08). Energy: PMIC sum I x V, SoC only, Hailo card excluded, back-to-back stress client (QUEUE 02:20).
# (b) P-VP0 (g228): third-person camera orbited by theta about the look-at point, still bowls (g141 tri cells, seeds 5000/6000), n = 100 per point; pi0.5 zero latency sync E5.
#     Drops vs. theta = 0: cmp.py. pi0.5 at 30 deg = 96 (QUEUE 03:56). Made 2026-11-27 03:45 UTC; completed 06:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; P='#CC79A7'; L='#7FCFB5'
fig=plt.figure(figsize=(15,4.5)); gs=fig.add_gridspec(1,6,width_ratios=[1,1,1,1,.25,2.6],wspace=.55)
M=[('success %\n(board, n = 200)',61.5,61.5,'{:.1f}','+0.0 [−5.5, +5.5]'),('median decision\n(ms)',47.0,32.4,'{:.1f}','−31%'),
   ('decisions taking\ntwo 50 ms steps (%)',25.7,0.0,'{:.1f}','all within one step'),('SoC energy per\ndecision (J)',0.555,0.421,'{:.3f}','−24%')]
for i,(t,a1,a2,f,d) in enumerate(M):
    ax=fig.add_subplot(gs[0,i]); ax.bar([0,1],[a1,a2],.7,color=[G,Gr])
    top=max(a1,a2) or 1
    for x,v in zip([0,1],[a1,a2]): ax.text(x,v+top*.02,f.format(v),ha='center',fontsize=8.5)
    ax.set(xticks=[0,1],ylim=(0,top*1.3),title=t); ax.set_xticklabels(['w 1024\n(shipped)','w 512'],fontsize=8)
    ax.text(.5,top*1.17,d,ha='center',fontsize=8,weight='bold'); ax.spines[['top','right']].set_visible(False); ax.title.set_fontsize(9)
fig.text(.33,1.04,'(a) On the real board the 4× smaller head is as good,\na third faster and a quarter cheaper (Q-Pi7, Q-Pi8)',ha='center',fontsize=10.5)
b=fig.add_subplot(gs[0,5])
th=[0,10,20,30]; st=[98,92,83,60]; pi=[99,99,99,96]
b.plot(th,st,'o-',color=Gr,lw=2,ms=8,mec='white',label='our DAgger head (21M, on-board)'); b.plot(th,pi,'s-',color=P,lw=2,ms=8,mec='white',label='π0.5 (3.6B), zero latency')
for x,y,d in zip(th[1:],st[1:],['−6.0 [−12.0, +0.0]','−15.0 [−24.0, −6.0]','−38.0 [−51.0, −25.0]']): b.text(x+.6,y-1,d,fontsize=8,weight='bold',va='top')
b.set(xticks=th,xlim=(-2,40),ylim=(50,104),xlabel='camera orbit θ (degrees)',ylabel='success % (still bowls, simulation)',title='(b) A moved camera breaks the student,\nnot the teacher (P-VP0: rule not met)')
b.set_xticklabels(['0°','10°','20°','30°']); b.legend(fontsize=8,frameon=False,loc='lower left'); b.spines[['top','right']].set_visible(False); b.grid(color='#eee')
plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/w512_viewpoint.png',dpi=150,bbox_inches='tight'); print('ok')
