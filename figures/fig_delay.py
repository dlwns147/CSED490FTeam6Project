# How delay hurts and what fixes it: deployed policy (rn50sp), random belt, strict lift. n=50 per point.
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,GRAY,BLUE,ORANGE='#222','#666','#8a8a8a','#0072B2','#E69F00'
def rate(pats):
    R=[r for p in pats for f in glob.glob(f'/SSD/dl_imp_vla/rt/{p}_t*.json') for r in json.load(open(f))['rows']]
    return (100*np.mean([r['ok'] for r in R]),len(R)) if R else (None,0)
fig,axs=plt.subplots(1,2,figsize=(11,3.9),sharey=True)
for ax,v in zip(axs,(0,5)):
    plain=[(d,rate([f'g11/rn50sp_d{d}_v{v}' if d<=4 else f'g13/rn50sp_d{d}_v{v}'])[0]) for d in (1,2,4,6,8,12)]+[(16,0.0)]
    pin=[(d,rate([f'g20/inp_d{d}_v{v}' if d<=4 else f'g19/inp_d{d}_v{v}'])[0]) for d in (2,4,6,8,12)]
    sy=rate([f'g19/sync_d12_v{v}'])[0]
    ax.axvspan(0.5,3.3,color='#eef4fa',zorder=0); ax.text(1.9,4,'every Hailo\nencoder',ha='center',fontsize=8,color=BLUE)
    ax.plot(*zip(*plain),color=GRAY,marker='o',lw=2,label='keep executing the old plan')
    ax.plot(*zip(*[p for p in pin if p[1] is not None]),color=BLUE,marker='s',lw=2,label='same, new plan pinned to the actions run meanwhile')
    ax.scatter([12],[sy],color=ORANGE,marker='D',s=70,zorder=5,label='stop and think (arm holds still)')
    ax.annotate(f'{sy:.0f}%',(12,sy),(12.6,sy),fontsize=9,color=ORANGE,va='center')
    ax.set(xlabel='delay (control steps of 50 ms)',xticks=[1,2,4,6,8,12,16],title=('still object' if v==0 else '5 cm/s, random belt'),ylim=(0,100))
    ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e8e8e8',lw=.6); ax.set_axisbelow(True)
axs[0].set_ylabel('success (%)'); axs[0].legend(frameon=False,fontsize=8,loc='lower left',bbox_to_anchor=(0,0.12))
axs[1].text(16.3,8,'16-step plan arrives\nwith nothing left to run',fontsize=7,color=MUTE,ha='right')
fig.suptitle('Delay hurts through the arm\'s own motion, not the object\'s: holding still while thinking rescues a 600 ms delay',fontsize=10,color=INK)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/delay.png',dpi=150); print('ok')
