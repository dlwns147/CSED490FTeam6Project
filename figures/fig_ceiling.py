# Dec 2 2026 09:47 UTC. E-0012 (QUEUE 07:32): named first lift per cell, nominal-A success; 50 episodes per cell.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
cells=['0A\n(name = usual\nobject)','0B\n(swapped)','1A\n(swapped,\nhardest)','1B\n(name = usual\nobject)','normal task\nsuccess']
arms=[('our deployed head',[98,10,0,60,100],'#999'),('expert direction + our head\'s grasp',[100,64,84,100,2],'#009E73'),('expert direction + expert grasp\n(matched-speed control)',[0,2,0,0,0],'#555')]
fig,ax=plt.subplots(figsize=(9.6,3.6)); x=np.arange(5); w=.26
for i,(l,v,c) in enumerate(arms):
    ax.bar(x+(i-1)*w,v,w,color=c,label=l)
    for xx,vv in zip(x,v): ax.text(xx+(i-1)*w,vv+2,str(vv),ha='center',fontsize=7.5)
ax.axvline(3.5,color='#ccc',lw=1)
ax.set(xticks=x,ylim=(0,140),ylabel='% episodes',title='Ceiling test (sim, no training): with the right direction our head grasps the named object\n(cols 1-4: first object lifted is the named one) — but then never carries it to the basket (col 5)')
ax.set_xticklabels(cells,fontsize=8); ax.legend(fontsize=7.5,frameon=False,loc='upper center',ncol=3,bbox_to_anchor=(.45,1.02)); ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('ceiling.png',dpi=150); print('ok')
