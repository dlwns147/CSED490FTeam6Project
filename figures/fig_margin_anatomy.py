# Where our margin over TurboVLA comes from. Release belt 10 cm/s, belt seeds 5000-8000 (reused test seeds), 40 clusters, n = 200, no exclusion.
# (a) TurboVLA under three deployments: zero latency g183 (sync d0, E12), NPU estimate g182 (~0.35 s, d7, hypothetical), CPU g121 / g182 (1.18 s, d24).
#     Ours: g141 (Spatial dagger2), g162 (Object dagger2). Differences = paired cluster bootstrap (cmp.py, verified 21:40 UTC).
# (b) Success by episode class (Spatial), the other session's decomposition (QUEUE 19:59 UTC): "collision" = early-lift / belt pushes the bowl
#     into another object (58 of 200 episodes). Descriptive, not pre-registered. Made 2026-11-24 21:48 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Patch
Gr='#009E73'; G='#999'; O='#E69F00'; P='#CC79A7'
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.8),gridspec_kw={'width_ratios':[1.2,1]})
dep=['0 s\n(free)','0.35 s\n(NPU est.)','1.18 s\n(Pi CPU)']
T={'Spatial':[65.0,64.5,60.0],'Object':[73.0,70.5,56.5]}; OURS={'Spatial':63.5,'Object':85.0}
x=np.arange(3)
for k,(suite,v) in enumerate(T.items()):
    xs=x+k*3.6
    a.bar(xs,v,.78,color=O)
    for xi,vi in zip(xs,v): a.text(xi,vi-6,f'{vi:.1f}',ha='center',fontsize=8.5,color='white',weight='bold')
    a.hlines(OURS[suite],xs[0]-.5,xs[-1]+.5,color=Gr,lw=2.5); a.text(xs[0]-.45,OURS[suite]+1.5,f'ours {OURS[suite]:.1f} (47.5 ms)',color=Gr,fontsize=8.5,weight='bold')
    a.text(xs[1],-0.17,suite,ha='center',fontsize=10,weight='bold',transform=a.get_xaxis_transform())
# Object brackets
xo=x+3.6
a.annotate('',xy=(xo[2]+.55,73.0),xytext=(xo[2]+.55,85.0),arrowprops=dict(arrowstyle='<->',color='#333'))
a.text(xo[2]+.65,79,'skill +12.0\n[+5.5, +18.5]',va='center',fontsize=8)
a.annotate('',xy=(xo[2]+.55,56.5),xytext=(xo[2]+.55,73.0),arrowprops=dict(arrowstyle='<->',color='#333'))
a.hlines(73.0,xo[0]-.4,xo[2]+.6,color='#333',lw=.8,ls=':')
a.text(xo[2]+.65,64.5,'latency\n+16.5',va='center',fontsize=8)
a.text(1,88,'tie at every deployment:\nours − TurboVLA −1.5 / −1.0 / +3.5\n(all CIs span 0)',ha='center',fontsize=8)
a.set_xticks(np.r_[x,x+3.6]); a.set_xticklabels(dep*2,fontsize=8)
a.set(ylim=(0,100),xlim=(-.6,7.6),ylabel='success % (no exclusion, n = 200)',title='(a) TurboVLA (216M) at each deployment vs. ours (21M)')
b_cls=['normal episodes\n(142 of 200)','early-lift / collision\n(58 of 200)']
pol=[('demo-only (ours)',[69.0,17.2],G),('DAgger r2 (ours)',[82.5,15.8],Gr),('TurboVLA, 0 latency',[82.5,21.1],O),('π0.5 (not on Pi)',[90.2,31.6],P)]
w=.2
for i,(n,v,c) in enumerate(pol):
    xs=np.arange(2)+(i-1.5)*w
    b.bar(xs,v,w-.03,color=c,label=n)
    for xi,vi in zip(xs,v): b.text(xi,vi+1,f'{vi:.1f}',ha='center',fontsize=8)
b.set_xticks([0,1]); b.set_xticklabels(b_cls,fontsize=8.5)
b.set(ylim=(0,100),ylabel='success % within class',title='(b) Spatial: DAgger lifts normal episodes, not collisions')
b.legend(fontsize=8,frameon=False,loc='upper right')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y'); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/margin_anatomy.png',dpi=150); print('ok')
