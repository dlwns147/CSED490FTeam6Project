# Success vs. belt speed (random belt) under both belt rules: ours (si3v, 3 seeds) vs. SmolVLA at zero latency (every-step replanning).
# Standard belt = the bowl is pushed until 3 cm up; release belt = the belt lets go once the gripper closes near the bowl (--grel 0.06).
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/SSD/dl_imp_vla/rt/'; INK,MUTE='#222','#666'
def pool(pats):
    k=n=0
    for p in pats:
        for f in glob.glob(R+p):
            for x in json.load(open(f))['rows']:
                if x['t_lift'] is not None and x['t_lift']<30: continue
                k+=x['ok']; n+=1
    p_=k/max(n,1); return 100*p_,100*1.96*np.sqrt(p_*(1-p_)/max(n,1))
S={'ours, release belt':('#009E73','-',{0:['g69/_tri_v0_*.json'],2.5:['g83a/*_rand_v2.5_*.json'],5:['g83a/*_rand_v5_*.json'],7.5:['g83a/*_rand_v7.5_*.json'],10:['g73a/*_rand_v10_*.json']}),
   'ours, standard belt':('#009E73','none',{0:['g69/_tri_v0_*.json'],10:['g69/_rand_v10_*.json']}),
   'SmolVLA (605M), zero latency, release belt':('#9a9a9a','-',{0:['g67/*_tri_v0_*.json'],2.5:['g83b/*_rand_v2.5_*.json'],5:['g83b/*_rand_v5_*.json'],7.5:['g83b/*_rand_v7.5_*.json'],10:['g73b/*_rand_v10_*.json']}),
   'SmolVLA, zero latency, standard belt':('#9a9a9a','none',{0:['g67/*_tri_v0_*.json'],10:['g67/*_rand_v10_*.json']})}
fig,ax=plt.subplots(figsize=(8.5,4.6))
for nm,(c,ls,D) in S.items():
    xs=sorted(D); M=[pool(D[x]) for x in xs]
    ax.errorbar(xs,[m for m,_ in M],yerr=[e for _,e in M],color=c,ls=ls,marker='o' if ls!='none' else 's',mfc='white' if ls=='none' else c,ms=7,lw=2,capsize=2,label=nm)
    for x,(m,_) in zip(xs,M): ax.text(x+0.15,m+1.5,f'{m:.0f}',fontsize=8,color=INK)
ax.set(xlabel='belt speed (cm/s; 0 = still)',ylabel='success (%)',ylim=(0,100),xticks=[0,2.5,5,7.5,10],title='Ours leads by 23-28 points at every speed, under either belt rule')
ax.legend(frameon=False,fontsize=8,loc='lower left'); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#eeeeee'); ax.set_axisbelow(True)
fig.text(0.01,0.01,'LIBERO-Spatial, scene seeds 1000-4000, ~400-600 episodes per point (SmolVLA ~140-200); 95% binomial intervals. Hollow squares: standard belt (measured at 0 and 10 only).',fontsize=6.5,color=MUTE)
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/belt_curve.png',dpi=150); print('ok')
