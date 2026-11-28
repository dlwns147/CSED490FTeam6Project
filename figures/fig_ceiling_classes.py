# Spatial ceiling by episode class. Release belt 10 cm/s, belt seeds 5000-8000, n = 200 per policy, no exclusion overall.
# Normal-class success = cmp.py per_arm (belt-collision / early-lift episodes excluded per arm); collision class = (successes overall - successes normal) / rest.
# My computation, 2026-11-25 09:45 UTC, from g132 g194 g136 g195 g141 g144 g192 g185 g188 g169 g183 g190 g127. Descriptive, not pre-registered.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; P='#CC79A7'; O='#E69F00'; G='#888'; B='#0072B2'
D=[('demo (7×7)',98,142,10,58,G,'^'),('demo (14×14 l3)',55,141,4,59,G,'v'),
   ('round 1 (7×7)',110,139,9,61,Gr,'o'),('round 1 (14×14 l3)',115,142,11,58,Gr,'o'),('round 2',118,143,9,57,Gr,'o'),
   ('round 3, π0.5',111,140,11,60,Gr,'o'),('round 3, OFT',117,144,11,56,Gr,'o'),('takeover',117,141,10,59,Gr,'o'),
   ('up-weight fails',120,143,7,57,Gr,'o'),('6× head',113,142,8,58,Gr,'o'),
   ('TurboVLA, 0 latency',118,143,12,57,B,'s'),('OFT, 0 latency',104,144,10,56,O,'D'),('π0.5, 0 latency',129,143,18,57,P,'*')]
fig,(a,b)=plt.subplots(1,2,figsize=(13,5),gridspec_kw={'width_ratios':[1.3,1]})
X=np.linspace(30,100,50)
for tot in [40,50,60,70,80]:
    Y=(tot-0.71*X)/0.29; a.plot(X,Y,color='#ddd',lw=1,zorder=0)
    xt=(tot-0.29*2)/0.71
    if 30<xt<97: a.text(xt+.6,2,f'{tot}% overall',fontsize=7,color='#aaa',rotation=-66,ha='left',va='center')
for n,sn,k,sc,kc,c,m in D:
    x=100*sn/k; y=100*sc/kc
    a.plot(x,y,m,color=c,ms=13 if m=='*' else 8,mec='white',zorder=3)
lab={'π0.5, 0 latency':(1,1.2),'OFT, 0 latency':(1,-2.2),'TurboVLA, 0 latency':(1.2,.6),'demo (7×7)':(-7,1.4),'demo (14×14 l3)':(1,1)}
for n,sn,k,sc,kc,c,m in D:
    if n in lab: dx,dy=lab[n]; a.text(100*sn/k+dx,100*sc/kc+dy,n,fontsize=8)
a.add_patch(plt.Rectangle((78.5,11.5),6,10,fill=False,ec=Gr,ls='--',lw=1.2))
a.text(78.5,10.8,'8 DAgger heads\n(2 interfaces, 2 teachers)',fontsize=8,color=Gr,ha='left',va='top')
a.set(xlim=(35,95),ylim=(0,40),xlabel='success % in normal episodes (n ≈ 142)',ylabel='success % in belt-collision episodes (n ≈ 58)',
      title='(a) Every Pi-sized head lands on one spot; π0.5 is better in both classes')
# (b) gap to pi0.5 split
heads=[d for d in D if d[5]==Gr]
gn=np.mean([100*d[1]/d[2] for d in heads]); gc=np.mean([100*d[3]/d[4] for d in heads])
pn,pc=100*129/143,100*18/57
parts=[0.71*(pn-gn),0.29*(pc-gc)]
b.bar([0],[parts[0]],.5,color=Gr,label=f'normal episodes: 0.71 × ({pn:.1f} − {gn:.1f})')
b.bar([0],[parts[1]],.5,bottom=[parts[0]],color=P,label=f'collision episodes: 0.29 × ({pc:.1f} − {gc:.1f})')
b.text(0,parts[0]/2,f'{parts[0]:.1f}',ha='center',color='white',weight='bold'); b.text(0,parts[0]+parts[1]/2,f'{parts[1]:.1f}',ha='center',color='white',weight='bold')
b.text(0,sum(parts)+.4,f'gap {sum(parts):.1f} points\n(π0.5 73.5 vs. mean DAgger head)',ha='center',fontsize=8.5)
b.set(xlim=(-.8,1.8),ylim=(0,14),xticks=[],ylabel='points of overall success',title='(b) Most of the gap to π0.5 is in normal episodes')
b.legend(fontsize=8,frameon=False,loc='upper right')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.set_axisbelow(True)
a.grid(color='#f3f3f3')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/ceiling_classes.png',dpi=150); print('ok',gn,gc,parts)
