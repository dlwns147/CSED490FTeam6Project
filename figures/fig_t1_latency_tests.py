# T1 / T1b / T2. Updated 2026-11-23 00:45 UTC. No exclusion, Wilson 95% bars, labels = paired cluster-bootstrap diffs.
# (a) pi0.5 grasping, 10 cm/s, sync 0/100/200 ms: standard g130, release g127 (0) + g130 (100/200); all 40/40.
# (b) ours placing on a moving plate: 10 cm/s g131 final; 20 cm/s g133 (38/40).
# (c) T2, 10 cm/s release belt, async d2: our head on Spatial demos with our / pi0.5 features (g132, 38-39/40),
#     + pi0.5 DAgger labels round 1 (g136, final 40/40; panel (c) finalised 2026-11-23 09:45 UTC); references si3v 58.0 (g121), pi0.5 73.5 (g127).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
B='#0072B2'; O='#E69F00'; P='#CC79A7'; G='#777'
fig,(a,b,c)=plt.subplots(1,3,figsize=(13.5,4.3),gridspec_kw={'width_ratios':[1.1,1,1]})
def line(ax,x,y,n,col,m,l,ls='-',mfc=None):
    ax.plot(x,y,ls,color=col,marker=m,ms=7,mfc=mfc or col,mec=col,mew=1.4,lw=1.8,label=l)
    for xi,yi,ni in zip(x,y,n): lo,hi=wil(yi,ni); ax.plot([xi,xi],[yi-lo,yi+hi],color=col,lw=1,alpha=.45)
line(a,[0,100,200],[64.5,57.5,56.0],[200]*3,O,'s','standard belt (keeps pushing held bowl)')
line(a,[0,100,200],[73.5,70.0,69.0],[200]*3,B,'o','release belt')
a.text(205,56.0,' −8.5',fontsize=8,va='center',color=O); a.text(205,69.0,' −4.5',fontsize=8,va='center',color=B)
a.text(250,79,'artefact share at 200 ms\n(diff.-in-diff.): +4.0 [−4.5, +12.5]\nrule for "artefact": > 10',fontsize=8,ha='right',color='#333')
a.text(100,92.5,'VLALagBench grasp, 0.1 m/s: 86.5 → 74.0 at 100 ms',fontsize=7.5,color=G,ha='center')
a.set(xlim=(-25,260),ylim=(40,95),xticks=[0,100,200],xlabel='decision latency (ms), stop-and-think',ylabel='success % (no exclusion)',title='(a) T1: π0.5 grasping a moving bowl, 10 cm/s')
line(b,[0.1,0.4,1.2],[82.5,80.5,84.5],[200]*3,B,'o','plate 10 cm/s (40/40)')
line(b,[0.1,1.2],[84.2,84.7],[190,190],B,'o','plate 20 cm/s (38/40)',ls='--',mfc='white')
b.text(0.65,95,'0.1 s − 1.2 s:  10 cm/s −2.0 [−6.0, +2.0]\n                  20 cm/s −0.5 [−3.7, +2.6]',fontsize=8,ha='center',color=B)
b.set(xlim=(0,1.4),ylim=(60,100),xticks=[0.1,0.4,1.2],xlabel='pause per decision (s)',title='(b) T1b: ours placing onto a moving plate')
lab=['our features\n(demos)','π0.5 features\n(demos)','our features\n+ π0.5 DAgger']; y=[54.0,51.5,59.5]; n=[200,200,200]
col=[B,P,'#009E73']
for i,(yy,nn) in enumerate(zip(y,n)):
    c.bar(i,yy,width=.6,color=col[i],alpha=.85 if i<2 else .5,edgecolor=col[i],hatch=None if i<2 else '//')
    lo,hi=wil(yy,nn); c.plot([i,i],[yy-lo,yy+hi],color='#333',lw=1)
c.axhline(73.5,color=P,ls=':',lw=1.4); c.text(2.45,74.3,'π0.5 itself 73.5',fontsize=7.5,color=P,ha='right')
c.axhline(58.0,color=G,ls=':',lw=1.2); c.text(-0.45,58.6,'ours deployed (si3v) 58.0',fontsize=7.5,color=G,ha='left')
c.text(1,42,'vs. ours: −2.5\n[−8.5, +3.5]',fontsize=7.5,ha='center',color='white'); c.text(2,42,'vs. ours: +5.5\n[−1.0, +12.0]',fontsize=7.5,ha='center',color='#222')
c.set(xticks=range(3),ylim=(40,80),xlim=(-0.5,2.5),title='(c) T2: π0.5\'s lead: vision or actions?'); c.set_xticklabels(lab,fontsize=8)
for ax in (a,b,c): ax.grid(color='#eee',axis='y'); ax.spines[['top','right']].set_visible(False)
for ax in (a,b): ax.legend(fontsize=7.5,loc='lower left',frameon=False)
fig.suptitle('Latency costs π0.5 ~4-5 points even on the fair belt, ours ~0, even with a moving plate; π0.5\'s vision doesn\'t help our head, its labels might',fontsize=10)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/t1_latency_tests.png',dpi=150); print('ok')
