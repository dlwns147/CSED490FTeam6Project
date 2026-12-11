# Dec 1 2026 18:50 UTC. Identity chain. (a) P-GRID descriptive split (g344 dev+decision, deployed student x4dn3 float 7x7x64, mask-pooled linear 2AFC): both >=20 px visible 0.94 (n=49) vs one barely visible 0.57 (n=136); post hoc (Codex r17). P-SEL COND C 0.10, BLIND 0.01 (g342). Board P-XINST 1/20.
# (b) P-USE development replay (g345, sim float, 22 qualifying frames): mean action shift and control-adjusted projection toward the named object's new slot, QUEUE 18:22.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
B='#0072B2'; Or='#E69F00'; G='#bbb'
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,3.8),gridspec_kw={'width_ratios':[1,1.25]})
lab=['camera map tells A from B\n(both clearly visible, n = 49)','same, one object\nbarely visible (n = 136)','head-style readout finds\nthe named object (switch rate)','Pi: lifted object switches\nwith the name (20 pairs)']
val=[94,57,10,5]; col=[B,G,Or,Or]
y=np.arange(4)[::-1]; a.barh(y,val,color=col,height=.6,edgecolor='white')
for yy,vv in zip(y,val): a.text(vv+1.5,yy,f'{vv}%',va='center',fontsize=9,weight='bold',color='#333')
a.axvline(50,color='#999',ls=':',lw=1); a.text(51,1.5,'coin flip, for the\ntop two rows',fontsize=7.5,color='#777',va='center')
a.set(yticks=y,xlim=(0,112),xlabel='%',title='(a) Visible objects are told apart (sim, post hoc);\nthe name barely steers what is picked')
a.set_yticklabels(lab,fontsize=8); a.spines[['top','right']].set_visible(False)
rows=['new head\noriginal','new head\nswapped','old head\noriginal','old head\nswapped']
shift=[.0077,.0097,.0113,.0139]; ctrl=[.0049,.0058,.0050,.0051]
proj=[-.0003,-.0019,-.0029,-.0004]; lo=[-.0033,-.0057,-.0063,-.0022]; hi=[.0021,.0005,-.0001,.0008]
x=np.arange(4); w=.26
b.bar(x-w,shift,w,color=B,label='reach changes when A and B swap cells')
b.bar(x,ctrl,w,color=G,label='… when two background cells swap (control)')
b.errorbar(x+w,proj,yerr=[np.array(proj)-lo,np.array(hi)-proj],fmt='o',color=Or,capsize=3,label='part of the change aimed at the named object [95% CI]')
b.axhline(0,color='#555',lw=.8)
b.set(xticks=x,ylabel='action units (first 8 planned steps)',title='(b) Swap the objects\' features: the reach moves,\nbut not toward the named object (sim, 22 frames)')
b.set_xticklabels(rows,fontsize=8); b.legend(fontsize=7.3,loc='upper left',frameon=False); b.set_ylim(-.008,.022)
b.spines[['top','right']].set_visible(False); plt.tight_layout(); plt.savefig('identity.png',dpi=150); print('ok')
