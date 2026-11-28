# LIBERO-10 (long-horizon, 4th suite), steps (1)-(2). Release belt 10 cm/s (rand) and still (tri v0), belt seeds 5000-8000, 20 episodes per task, n = 200, no exclusion.
# pi0.5 g213 (sync E5, zero latency); our demo-only head g214 (async d2, E8). Per-task counts: my computation from the json rows. Overall difference: cmp.py (verified).
# + DAgger round-2 head g216 (added 15:40 UTC). Made 2026-11-26 09:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
P='#CC79A7'; G='#888'
pm=[18,20,15,18,19,0,19,16,15,11]; dm=[15,15,15,13,9,0,13,7,11,11]
ps=[18,20,19,20,20,20,17,19,14,18]; ds=[19,20,20,19,10,20,14,15,16,18]; gm=[15,19,16,13,14,0,20,15,9,16]; Gr='#009E73'
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.4),gridspec_kw={'width_ratios':[2.2,1]})
x=np.arange(10); w=.28
a.bar(x-w,np.array(pm)*5,w-.03,color=P,label='π0.5 (3.6B), zero latency')
a.bar(x,np.array(dm)*5,w-.03,color=G,label='our demo-only head')
a.bar(x+w,np.array(gm)*5,w-.03,color=Gr,label='our DAgger head (π0.5 labels)')
a.annotate('book → caddy:\ncloses 7-8 cm\nabove the thin\nmoving book\n(0% for all)',xy=(5,3),xytext=(5,20),ha='center',fontsize=7.5,bbox=dict(fc='white',ec='none',alpha=.9),arrowprops=dict(arrowstyle='->',color='#333'))
a.set(xticks=x,ylim=(0,112),xlabel='LIBERO-10 task',ylabel='success % at 10 cm/s (20 episodes per bar)',title='(a) Per task at 10 cm/s (Pi delay for our heads)')
a.legend(fontsize=7.5,frameon=False,loc='upper center',ncol=3,bbox_to_anchor=(.5,1.0))
for i,(n,s,m,c) in enumerate([('π0.5',92.5,75.5,P),('demo head',85.5,54.5,G),('DAgger head',94.0,68.5,Gr)]):
    b.plot([0,1],[s,m],'o-',color=c,lw=2.2,ms=9,mec='white'); b.text(1.06,m,f'{n} {m:.1f}',va='center',fontsize=8.5); b.text(-.06,s+(1 if n=='DAgger head' else -1 if n=='π0.5' else 0),f'{s:.1f}',va='center',ha='right',fontsize=8.5)
b.text(.38,48,'DAgger − demo\n+14.0 [+5.0, +23.0]\nvs. π0.5 −7.0 [−14.5, +0.5]',ha='center',fontsize=8.5,weight='bold')
b.axhline(85,color=P,ls=':',lw=1); b.text(1.55,86,'π0.5 gate ≥ 85 (passed)',color=P,fontsize=7.5,ha='right')
b.set(xticks=[0,1],xlim=(-.4,1.6),ylim=(45,100),title='(b) Still → moving belt (n = 200)'); b.set_xticklabels(['still','10 cm/s'])
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/libero10.png',dpi=150); print('ok')
