# Dec 2 2026 06:50 UTC (+ pi0.5 teacher g360, sim, zero delay, verified 91.9 [88.1, 95.2], board-teacher -10.0 [-15.7, -4.8]). Earlier: 03:50 UTC. Q-Pi39 (g339 board vs g338 float sim, BCall Spatial, 210 fresh LIBERO-Plus Spatial variants, 30/family). QUEUE 02:29. Counts verified from result files.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
fams=['Light','Layout','Background','Camera','Sensor noise','Language','Robot start']
board=[29,26,25,25,25,22,20]; sim=[30,27,24,25,28,21,19]; tea=[30,29,30,24,26,29,25]
Gr='#009E73'; B='#0072B2'
fig,(a,b)=plt.subplots(1,2,figsize=(11.2,4.3),gridspec_kw={'width_ratios':[1.6,1]})
y=np.arange(len(fams))[::-1]
for yy,bo,si in zip(y,board,sim):
    a.plot([si/30*100,bo/30*100],[yy,yy],color='#ccc',lw=3,zorder=1)
a.scatter(np.array(sim)/30*100,y,color=B,s=40,label='simulation (float)',zorder=3)
a.scatter(np.array(board)/30*100,y,color=Gr,s=40,marker='D',label='real Pi (int8 NPU + CPU)',zorder=3)
a.scatter(np.array(tea)/30*100,y,color='#E69F00',s=70,marker='|',lw=2.2,label='π0.5 teacher (sim, no delay)',zorder=2)
for yy,bo,si,te in zip(y,board,sim,tea): a.text(102,yy,f'Pi {bo} · sim {si} · π0.5 {te}',va='center',fontsize=7.6,color='#555')
a.set(yticks=y,xticks=[60,70,80,90,100],xlim=(55,124),xlabel='success, % (30 fresh tasks per family)',title='(a) Per family: the Pi tracks simulation;\nthe teacher gap is largest in language, robot start, background')
a.set_yticklabels(fams,fontsize=8.5); a.legend(fontsize=7.6,frameon=False,loc='upper center',bbox_to_anchor=(0.5,-0.2),ncol=3); a.spines[['top','right']].set_visible(False)
vals=[(84.8,None,None,'old panel, Pi\n(178 / 210)','#999'),(82.9,77.6,87.6,'fresh, sim','#0072B2'),(81.9,76.7,86.7,'fresh, Pi','#009E73'),(91.9,88.1,95.2,'fresh, π0.5\nteacher (sim)','#E69F00')]
for i,(v,lo,hi,l,c) in enumerate(vals):
    b.errorbar([i],[v],yerr=None if lo is None else [[v-lo],[hi-v]],fmt='o' if i else 's',color=c,capsize=4,ms=7); b.text(i+.12,v,f'{v}',va='center',fontsize=8.5)
b.axhline(79.76,color='#c0392b',ls='--',lw=1); b.text(3.45,79.0,'pass floor 79.8',fontsize=7.8,color='#c0392b',ha='right',va='top')
b.set(xticks=range(4),xlim=(-.5,3.6),ylim=(70,97),ylabel='family-weighted success, %',title='(b) Fresh panel: inconclusive vs. the floor,\nPi − sim −1.0 [−5.7, +3.8]')
b.set_xticklabels([v[3] for v in vals],fontsize=8); b.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('replication.png',dpi=150); print('ok')
