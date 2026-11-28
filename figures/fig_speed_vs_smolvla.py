# Success vs belt speed at real Pi latency: our final recipe (34 ms/decision) vs SmolVLA (30 s/decision, arm holds still while thinking).
# Ours: 0/5/10 cm/s = 3-seed simulation means; 1 and 2.5 cm/s = g47 (n=50). SmolVLA: g47 (0/1/2.5, n=45-50) and g9 (5 cm/s random belt, n=50).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,GREEN,ORANGE='#222','#666','#009E73','#E69F00'
ours=[(0,92),(1,98),(2.5,86),(5,69),(10,47)]; smol=[(0,44),(1,34),(2.5,14),(5,2)]
fig,ax=plt.subplots(figsize=(7,3.8))
ax.plot(*zip(*ours),color=GREEN,marker='o',lw=2.2,label='ours on the Pi: 34 ms per decision')
ax.plot(*zip(*smol),color=ORANGE,marker='s',lw=2.2,label='SmolVLA on the Pi: 30 s per decision')
for x,y in ours: ax.text(x,y+3,f'{y}',ha='center',fontsize=8,color=GREEN)
for x,y in smol: ax.text(x,y-7,f'{y}',ha='center',fontsize=8,color=ORANGE)
ax.annotate('even at 1 cm/s the object drifts\nseveral cm during each 30 s decision',(1,34),(3.2,40),fontsize=8,color=MUTE,arrowprops=dict(arrowstyle='->',color=MUTE,lw=.8))
ax.set(xlabel='belt speed (cm/s)',ylabel='success (%)',ylim=(-12,108),xticks=[0,1,2.5,5,10],title='Speed decides: a 30 s policy fails even on a crawling belt')
ax.legend(frameon=False,fontsize=8.5,loc='upper right'); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e8e8e8',lw=.6)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/speed_vs_smolvla.png',dpi=150); print('ok')
