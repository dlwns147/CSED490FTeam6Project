# Dec 2 2026 12:47 UTC. Q-Pi40 partial: board TurboVLA (g359) vs board ours (g339), 189/210 fresh Spatial cells. Paired family-stratified bootstrap: ours-Turbo +1.6 [-4.2, +7.4].
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
f=['Language','Camera','Background','Layout','Light','Robot start','Sensor noise']; n=[30]*7
tu=[29,17,26,27,28,18,21]; ou=[22,25,25,26,29,20,25]
fig,ax=plt.subplots(figsize=(7.6,3.9)); y=np.arange(len(f))[::-1]
for yy,a,b,nn in zip(y,tu,ou,n):
    ax.plot([a/nn*100,b/nn*100],[yy,yy],color='#ccc',lw=3,zorder=1); ax.text(103,yy,f'ours {b} · Turbo {a} / {nn}',va='center',fontsize=7.8,color='#555')
ax.scatter(np.array(ou)/np.array(n)*100,y,color='#009E73',marker='D',s=40,label='ours, 12M (Pi)',zorder=3)
ax.scatter(np.array(tu)/np.array(n)*100,y,color='#CC79A7',s=40,label='TurboVLA, 216M (Pi)',zorder=3)
ax.set(yticks=y,xticks=[50,60,70,80,90,100],xlim=(50,128),xlabel='success, % (fresh LIBERO-Plus Spatial, on the Pi)',
       title='Ours vs. TurboVLA on the Pi, all 210 tasks: 81.9 vs. 79.0,\n+2.9 [−2.9, +8.6] = competitive. TurboVLA wins language, we win camera')
ax.set_yticklabels(f,fontsize=8.5); ax.legend(fontsize=7.8,frameon=False,loc='upper center',bbox_to_anchor=(.42,-.2),ncol=2); ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('turbo_pi.png',dpi=150); print('ok')
