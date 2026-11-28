# Results measured on the real Pi 5 + Hailo-8L (hardware-in-the-loop: board runs encoder + head, simulator streams frames). Release belt 10 cm/s, E8, nfe 4, no exclusion.
# (a) Board: Spatial g156 (20 clusters x 5, n = 100; second half g219 running), Object g167 (n = 100), Goal g210 (24 x 5, n = 120). Small ticks: same heads in simulation on the same cells.
#     Gains: paired cluster bootstrap (QUEUE verdicts). (b) Real Pi -> GS11 round trip for one pi0.5 decision (384.5 KB payload, SSH reverse tunnel, 200 requests; QUEUE 11:57),
#     vs. the on-board decision time (median 46.6 ms over 6,175 decisions, g210). Made 2026-11-26 12:40 UTC; LIBERO-10 g221 (Q-Pi4, n = 100) and the idle-GPU RTT (QUEUE 21:17) added 21:40 UTC; Spatial pooled g156 + g219 (n = 200, QUEUE 15:45) 18:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; P='#CC79A7'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(14.5,4.6),gridspec_kw={'width_ratios':[1.3,1]})
S=[('Object',63,83,60,88,100,'+20.0 [+9.0, +32.0]*'),('LIBERO-10',52.0,69.0,51.0,61.0,100,'+17.0 [+3.0, +30.0]*'),('Goal',44.2,65.0,49.2,66.7,120,'+20.8 [+11.7, +31.7]*'),('Spatial',52.0,61.5,54.0,63.5,200,'+9.5 [+3.5, +16.0]*')]
x=np.arange(4); w=.36
for i,(n,d,g,ds,gs,nn,lab) in enumerate(S):
    for dx,v,vs,c,l in [(-w/2,d,ds,G,'demo-only head'),(w/2,g,gs,Gr,'DAgger head (π0.5 labels)')]:
        lo,hi=wil(v,nn); a.bar(i+dx,v,w-.04,color=c,label=l if i==0 else None); a.plot([i+dx]*2,[v-lo,v+hi],color='#333',lw=1)
        a.plot(i+dx,vs,'_',color='#111',ms=16,mew=2,label='same head in simulation, same cells' if (i==0 and c==Gr) else None)
        a.text(i+dx,v/2,f'{v:.0f}' if v==int(v) and nn==100 and n!='LIBERO-10' else f'{v:.1f}',ha='center',color='white',fontsize=9,weight='bold')
    a.text(i,97,lab,ha='center',fontsize=8.5,weight='bold')
a.set(xticks=x,ylim=(0,104),ylabel='success % on the real board, 10 cm/s',title='(a) On the real Pi 5 + Hailo-8L: the DAgger gain holds on all four suites')
a.set_xticklabels([s[0] for s in S]); a.legend(fontsize=7.5,frameon=False,loc='upper right',bbox_to_anchor=(1,.93))
b.barh([2],[46.6],color=Gr,height=.5); b.text(48,2,'on board: 46.6 ms per decision (median)',va='center',fontsize=8.5)
b.barh([1],[60.3],color=P,height=.5,label='server compute'); b.barh([1],[10.5],left=60.3,color='#555',height=.5,label='network + serialisation')
b.text(74,1,'server π0.5, median 71.1 ms',va='center',fontsize=8.5)
for v,l in [(71.1,'median'),(84.4,'p90'),(276.2,'p99')]:
    b.axvline(v,color=P,ls=':',lw=1.2); b.text(v+(-2 if l=='median' else 2),2.55,l,color=P,fontsize=8,ha='right' if l=='median' else 'left')
b.text(190,.25,'measured Pi → GS11 round trip, idle GPU\n(re-measured 21:17; earlier 97 / 188 ms was a shared GPU)',fontsize=7.5,ha='center',color='#333')
b.set(yticks=[],xlim=(0,300),ylim=(-.1,2.8),xlabel='ms per decision',title='(b) Real link: median 71 ms, p90 84 ms\n(between the 0 and 100 ms test points)')
b.legend(fontsize=7.5,frameon=False,loc='lower left')
for ax in (a,b): ax.spines[['top','right']].set_visible(False)
a.grid(color='#eee',axis='y'); b.grid(color='#eee',axis='x')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/pi_results.png',dpi=150); print('ok')
