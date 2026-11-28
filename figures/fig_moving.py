# Moving objects, current setup (scene seeds 1000-4000, belt-collision episodes excluded): SmolVLA at zero latency (its own setting),
# the recipe (si2), the adopted round-3 head (si3v), the recipe with zero latency, and the recipe when the belt lets go of a gripped bowl.
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE='#222','#666'; R='/SSD/dl_imp_vla/rt/'
def pool(pats):
    k=n=0
    for p in pats:
        for f in glob.glob(R+p):
            for x in json.load(open(f))['rows']:
                if x['t_lift'] is not None and x['t_lift']<30: continue
                k+=x['ok']; n+=1
    p=k/max(n,1); return 100*p,100*1.96*np.sqrt(p*(1-p)/max(n,1)),n
cells=[('still','tri_v0'),('5 cm/s\nback-and-forth','tri_v5'),('10 cm/s\nrandom','rand_v10')]
rows=[('SmolVLA, 605M, zero latency, replans every step','#9a9a9a',lambda c:[f'g67/*_{c}_*.json']),
      ('ours (recipe), board delay 100 ms','#56B4E9',lambda c:[f'g60/ff0_{c}_*.json'] if c!='tri_v0' else ['g68b/_tri_v0_*.json']),
      ('ours + self-imitation round 3 (adopted)','#009E73',lambda c:[f'g69/_{c}_*.json']),
      ('ours (recipe), zero latency','#CC79A7',lambda c:[f'g63/d0_{c}_*.json'] if c!='tri_v5' else []),
      ('ours (recipe), belt lets go of a gripped bowl','#E69F00',lambda c:[f'g70/grel0.06_{c}_*.json'] if c!='tri_v0' else [])]
fig,ax=plt.subplots(figsize=(10,4.2)); w=.16
for j,(nm,col,src) in enumerate(rows):
    for i,(lab,c) in enumerate(cells):
        s=src(c)
        if not s: continue
        m,e,n=pool(s); x=i+(j-2)*w
        ax.bar(x,m,w-.025,color=col,label=nm if (i==0 or (j==4 and i==1)) else None); ax.errorbar(x,m,yerr=e,color=INK,lw=.7,capsize=1.5); ax.text(x,m+e+1.5,f'{m:.0f}',ha='center',fontsize=7.5,color=INK)
ax.set(xticks=range(3),xticklabels=[l for l,_ in cells],ylim=(0,115),ylabel='success (%)',title='Moving objects: ours beats 605M-parameter SmolVLA even at zero latency; latency does not limit 10 cm/s')
ax.legend(frameon=False,fontsize=7.5,ncol=2,loc='upper right'); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#eeeeee'); ax.set_axisbelow(True)
fig.text(0.01,0.01,'LIBERO-Spatial, scene seeds 1000-4000, 3 training seeds (ours), ~400-600 episodes per bar (SmolVLA ~140-200); bars: 95% binomial interval. Belt-release bar is an upper bound (release at the close command).',fontsize=6.5,color=MUTE)
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/moving.png',dpi=150); print('ok')
