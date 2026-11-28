# LIBERO-Goal replication (rules fixed before data, g198 pre-registration). Release belt 10 cm/s, belt seeds 5000-8000, 20 episodes per task;
# tasks 0 and 7 have fixture targets and cannot move (10 cm/s: 8 tasks, n = 160). pi0.5 g198 (zero latency, E5); demo g199 and DAgger r2 g205 (async d2, E8);
# TurboVLA CPU (sync d24, E12) / zero latency and SmolVLA (zero latency) g206. Per-task counts: my computation from json rows. Overall diffs: cmp.py.
# Made 2026-11-25 18:45 UTC; dagger2 + baselines added 21:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; P='#CC79A7'; G='#888'; O='#E69F00'; Y='#56B4E9'
T=[1,2,3,4,5,6,8,9]
S=[('π0.5 (3.6B, zero latency)',[19,1,17,20,11,20,18,0],P),('ours, DAgger r2 (on-board delay)',[19,0,15,20,14,19,17,0],Gr),
   ('TurboVLA on Pi CPU',[19,0,16,18,7,16,16,0],O),('ours, demo-only',[13,3,14,14,6,15,16,0],G)]
names={1:'1',2:'2 wine bottle\non rack',3:'3',4:'4',5:'5',6:'6',8:'8',9:'9 wine bottle\non cabinet'}
fig,(a,b)=plt.subplots(1,2,figsize=(15,4.9),gridspec_kw={'width_ratios':[2.1,1.3]})
x=np.arange(len(T)); w=.2
for k,(n,v,c) in enumerate(S):
    xs=x+(k-1.5)*w; a.bar(xs,[5*u for u in v],w-.03,color=c,label=n)
    for xi,u in zip(xs,v): a.text(xi,5*u+1.5,f'{u}',ha='center',fontsize=6.5)
a.set(xticks=x,ylim=(0,118),ylabel='success % at 10 cm/s (of 20 episodes)',title='(a) By task at 10 cm/s (numbers: successes of 20)')
a.set_xticklabels([names[t] for t in T],fontsize=8); a.legend(fontsize=7.5,frameon=False,loc='upper left',ncol=4)
for i in (1,7): a.axvspan(i-.5,i+.5,color='#fde0dd',zorder=0)
R=[('π0.5',66.2,P,'−1.2\n[−8.1, +6.9]'),('ours\nDAgger',65.0,Gr,''),('TurboVLA\nCPU',57.5,O,'+7.5\n[−0.6, +15.0]'),('TurboVLA\nNPU est.',56.9,O,'+8.1\n[−0.6, +18.1]'),
   ('TurboVLA\n0 latency',55.6,'#f3c97a','+9.4\n[+1.3, +16.9]'),('ours\ndemo',50.6,G,'+14.4\n[+5.0, +24.4]'),('SmolVLA\n0 latency',40.0,Y,'+25.0\n[+15.0, +36.2]')]
for i,(n,v,c,d) in enumerate(R):
    b.bar(i,v,.7,color=c); b.text(i,v+1.2,f'{v:.1f}',ha='center',fontsize=8)
    if d: b.text(i,4,d.replace(', ',',\n'),ha='center',va='bottom',fontsize=7,weight='bold',color='white' if c not in ('#f3c97a',) else '#222')
b.axhline(65.0,color=Gr,ls=':',lw=1)
b.set(xticks=range(len(R)),ylim=(0,95),title='(b) Overall at 10 cm/s, n = 160\n(in bars: ours DAgger − this, 95% CI)')
b.set_xticklabels([r[0] for r in R],fontsize=7.2)
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y'); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('goal_tasks.png',dpi=150); print('ok')
