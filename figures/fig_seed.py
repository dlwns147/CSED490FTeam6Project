# Dec 1 2026 18:50 UTC. P-SEED (g340 seeds 13001/13002 vs g338 original seed 0): BCall Spatial in sim, Q-Pi39 fresh panel, 210 unseen LIBERO-Plus variants, 30 per family; overall = family-weighted. QUEUE 17:27.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
fams=['Overall','Background','Camera','Language','Light','Layout','Robot start','Sensor noise']
v={'original (seed 0)':[82.9,80.0,83.3,70.0,100,90.0,63.3,93.3],'seed 13001':[81.0,73.3,73.3,70.0,100,93.3,70.0,86.7],'seed 13002':[82.4,90.0,80.0,76.7,100,93.3,70.0,66.7]}
cols=['#0072B2','#E69F00','#009E73']; mk=['o','s','D']
fig,a=plt.subplots(figsize=(8.6,3.5)); x=np.arange(len(fams))
M=np.array(list(v.values()))
for i in x: a.plot([i,i],[M[:,i].min(),M[:,i].max()],color='#ccc',lw=6,solid_capstyle='round',zorder=1)
for k,(n,vals) in enumerate(v.items()): a.scatter(x+(k-1)*.12,vals,color=cols[k],marker=mk[k],s=34,zorder=3,label=n,edgecolor='white',lw=.8)
for i in x: a.text(i,M[:,i].min()-4,f'{np.ptp(M[:,i]):.0f} pt',ha='center',va='top',fontsize=8.5,color='#c0392b' if np.ptp(M[:,i])>15 else '#555',weight='bold' if np.ptp(M[:,i])>15 or i==0 else None)
a.axvline(.5,color='#999',lw=.8,ls=':')
a.set(xticks=x,ylim=(50,104),ylabel='success, % (simulation)',title='Same recipe, three training seeds: overall moves 2 points, single families up to 27')
a.set_xticklabels(fams,fontsize=8.5); a.legend(fontsize=8,loc='lower left',frameon=False,ncol=3)
a.text(7.45,51,'210 fresh Spatial variants, 30 per family',fontsize=7.5,color='#777',ha='right')
a.spines[['top','right']].set_visible(False); plt.tight_layout(); plt.savefig('seed_spread.png',dpi=150); print('ok')
