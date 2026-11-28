# P-JD (g234, 200 episodes/arm) and P-PRO (g238, 100 episodes/arm; controls = g234 ghost arms): success with the disturbance (bar) vs. without (tick), still objects.
# TurboVLA = NPU timing (d7, 0.34 s). Memorisation index (Object, first close nearer the old position): QUEUE 16:43 / 17:40. Made 2026-11-27 18:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#777'; P='#CC79A7'
pol=[('ours (32 ms)',Gr),('TurboVLA (0.34 s)',G),('π0.5 (GPU)',P)]
J={'Spatial':([99.0,88.0,98.5],[57.5,59.0,67.0]),'Object':([99.0,96.0,97.0],[62.0,59.0,84.0])}
S={'Spatial':([99.0,86.0,98.0],[50.0,51.0,65.0]),'Object':([100.0,97.0,96.0],[48.0,55.0,78.0])}
fig,axs=plt.subplots(1,3,figsize=(13,3.6),gridspec_kw={'width_ratios':[1,1,.75]})
for ax,D,t in [(axs[0],J,'(a) Target jumps 6 cm mid-reach'),(axs[1],S,'(b) Target starts 8 cm away from usual')]:
    for si,(s,(c,p)) in enumerate(D.items()):
        for k,((n,col),cv,pv) in enumerate(zip(pol,c,p)):
            x=si+(k-1)*.27
            ax.bar(x,pv,.24,color=col,label=n if si==0 else None); ax.plot([x-.12,x+.12],[cv,cv],color='#111',lw=2)
            ax.text(x,pv-7,f'{pv:g}',ha='center',fontsize=7.5,color='white',weight='bold'); ax.text(x,cv+1.5,f'−{cv-pv:g}',ha='center',fontsize=7.5)
    ax.set(xticks=[0,1],ylim=(0,112),title=t,ylabel='success %'); ax.set_xticklabels(list(D)); ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
axs[0].plot([],[],color='#111',lw=2,label='same policy, no disturbance'); fig.legend(*axs[0].get_legend_handles_labels(),fontsize=8.5,frameon=False,loc='upper center',ncol=4,bbox_to_anchor=(0.4,1.0))
m=[64,35,6]
axs[2].bar(range(3),m,.6,color=[c for _,c in pol])
for i,v in enumerate(m): axs[2].text(i,v+2,f'{v}%',ha='center',fontsize=9,weight='bold')
axs[2].set(xticks=range(3),ylim=(0,80),title='(c) Reaches for the OLD position\n(Object, first close)',ylabel='% of episodes'); axs[2].set_xticklabels(['ours','TurboVLA','π0.5'])
axs[2].spines[['top','right']].set_visible(False)
plt.tight_layout(rect=(0,0,1,0.92)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/disturb.png',dpi=150); print('ok')
