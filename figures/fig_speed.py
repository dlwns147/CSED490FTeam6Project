# Success vs. belt speed at the two latencies: SmolVLA at its real Pi latency (30 s, holding still while thinking) vs. our final recipe (~35 ms).
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,GREEN,GRAY='#222','#666','#009E73','#8a8a8a'
def r(pats):
    R=[x for p in pats for f in glob.glob(f'/SSD/dl_imp_vla/rt/{p}') for x in json.load(open(f))['rows']]
    C=[x for x in R if not (x['t_lift'] is not None and x['t_lift']<30)]; k=sum(x['ok'] for x in C); n=len(C); p=k/max(n,1)
    return 100*p,100*1.96*np.sqrt(p*(1-p)/max(n,1))
ours=[(0,['g44/x4dn3si_n0_tri_v0_s1000_t*.json']),(1,['g47/final_v1_t*.json']),(2.5,['g47/final_v2.5_t*.json']),(5,['g44/x4dn3si_n0_rand_v5_s1000_t*.json']),(10,['g44/x4dn3si_n0_rand_v10_s1000_t*.json'])]
smol=[(0,['g47/smol_d606_v0_t*.json']),(1,['g47/smol_d606_v1_t*.json']),(2.5,['g47/smol_d606_v2.5_t*.json']),(5,['g9/smolvla_E50_d606_rand_v5_t*.json'])]
fig,ax=plt.subplots(figsize=(7.5,4))
for pts,col,lab in [(ours,GREEN,'our final recipe on the Hailo-8L (~35 ms per decision)'),(smol,GRAY,'SmolVLA at its real Pi latency (30 s per decision)')]:
    v=[p[0] for p in pts]; m=[r(p[1]) for p in pts]
    ax.errorbar(v,[x[0] for x in m],yerr=[x[1] for x in m],color=col,lw=2.2,marker='o',ms=7,capsize=3,label=lab)
    for x,(y,e) in zip(v,m): ax.text(x+0.15,y+2.5,f'{y:.0f}',fontsize=8,color=INK)
ax.set(xlabel='belt speed (cm/s)',ylabel='success (%)',ylim=(0,105),xticks=[0,1,2.5,5,10],title='The speed trade-off only bites for slow models')
ax.legend(frameon=False,fontsize=8.5,loc='upper right'); ax.spines[['top','right']].set_visible(False); ax.grid(color='#e8e8e8',lw=.6); ax.set_axisbelow(True)
fig.text(0.01,0.01,'Random belt, delay set by each policy\'s measured Pi time; 95% CI; belt-collision episodes excluded; SmolVLA at 5 cm/s from the earlier run',fontsize=6.5,color=MUTE)
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/speed.png',dpi=150); print('ok')
