# (a) Q-Pi9a: TurboVLA fully on the real Pi 5 CPU (g230) vs. our policy on the board (g167), Object 10 cm/s, same cells, n = 100 each; cmp.py +30.0 [+20.0, +41.0].
#     Median steps to success: TurboVLA 501 (QUEUE 10:49), ours ~145 (QUEUE). (b) P-HD (g231): harder motion, simulation with board-measured timing (ours async d2 E8; TurboVLA NPU timing d7 = 0.34 s); 200 episodes per point.
#     Base 10 cm/s: ours g141 / g162, TurboVLA-NPU g182/g183. Verified 2026-11-27 12:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#777'; P='#CC79A7'
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,3.6),gridspec_kw={'width_ratios':[0.8,1,1]})
a.bar([0,1],[83,53],.6,color=[Gr,G]); [a.text(i,v+2,f'{v}%',ha='center',fontsize=10,weight='bold') for i,v in enumerate([83,53])]
a.text(0,8,'~145 steps\nto succeed',ha='center',color='white',fontsize=8); a.text(1,8,'501 steps\nto succeed',ha='center',color='white',fontsize=8)
a.set(xticks=[0,1],ylim=(0,100),ylabel='success % (Object, 10 cm/s)',title='(a) Both on the real Pi: +30.0 [+20, +41]'); a.set_xticklabels(['ours\n32-47 ms','TurboVLA\nPi CPU, 1.2 s'])
X=[0,1,2]; lab=['10 cm/s','20 cm/s','20 cm/s,\n4× flips']
for ax,t,o,tv,pi in [(b,'(b) Spatial: harder motion',[63.5,57.0,56.5],[64.5,53.0,55.0],[None,61.5,None]),(c,'(c) Object: harder motion',[85.0,73.0,71.5],[70.5,58.5,58.5],None)]:
    ax.plot(X,o,'o-',color=Gr,lw=2.5,ms=8,mec='white',label='ours')
    ax.plot(X,tv,'s-',color=G,lw=2,ms=7,mec='white',label='TurboVLA (NPU timing 0.34 s)')
    for x,v in zip(X,o): ax.text(x,v+2,f'{v:g}',ha='center',fontsize=8,color=Gr)
    for x,v in zip(X,tv): ax.text(x,v-5,f'{v:g}',ha='center',fontsize=8,color='#444')
    if pi: ax.plot(1,61.5,'D',color=P,ms=7,label='π0.5 (GPU, no delay)')
    ax.set(xticks=X,ylim=(40,95),title=t); ax.set_xticklabels(lab,fontsize=8.5); ax.legend(fontsize=7.5,frameon=False,loc='upper right')
b.text(1.5,45,'gap at 20 cm/s: +4.0 / +1.5 (n.s.)',ha='center',fontsize=8)
c.text(1.5,45,'gap at 20 cm/s: +14.5* / +13.0*',ha='center',fontsize=8,weight='bold')
for ax in (a,b,c): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/board_hard.png',dpi=150); print('ok')
