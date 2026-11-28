# Two teachers, one plateau, and the interface probe. Spatial, release belt 10 cm/s, belt seeds 5000-8000 (reused test seeds), n = 200, no exclusion.
# (a) Student (our 12M head, async d2, E8) by DAgger round: demo g132 (54.0), r1 g136 (59.5), r2 g141 (63.5), r3 pi0.5 labels g144 (61.0), r3 OFT labels g192 (64.0).
#     Teachers' own success at zero latency on the same belt: pi0.5 g127 73.5, OFT g190 57.0; TurboVLA zero latency g183 65.0.
#     g192 - g144 +3.0 [-2.0, +8.0] (M1 rule: not supported); g192 - g190 +7.0 [+1.5, +12.5] (post hoc, my computation).
# (b) g194 interface probe: 14x14 rn50l3 demo head 29.5 vs 7x7 x4 demo head 54.0, -24.5 [-32.5, -16.5]; l3 DAgger r1 (g195) 63.0 vs x4 r1 (g136) 59.5: +3.5 [-3.0, +10.5]. Updated 09:45 UTC.
# Made 2026-11-25 06:45 UTC; all values verified with cmp.py.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; P='#CC79A7'; O='#E69F00'; G='#888'; B='#0072B2'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.8),gridspec_kw={'width_ratios':[1.4,1]})
x=[0,1,2]; y=[54.0,59.5,63.5]
a.plot(x,y,'-o',color=Gr,lw=2,ms=8,mec='white',label='rounds 1-2: π0.5 labels')
for xi,yi in zip(x,y): a.text(xi+.12,yi-2.2,f'{yi:.1f}',ha='center',fontsize=8.5)
for yi,c,lab,dx in [(61.0,P,'round 3: π0.5 labels  61.0',-.08),(64.0,O,'round 3: OFT labels  64.0',.08)]:
    a.plot([2,3+dx],[63.5,yi],'--',color=c,lw=1.6); a.plot(3+dx,yi,'o',color=c,ms=9,mec='white')
    lo,hi=wil(yi); a.plot([3+dx]*2,[yi-lo,yi+hi],color=c,lw=1)
    a.text(3.2,yi,lab,va='center',fontsize=8.5,color='#222')
for yi,c,lab in [(73.5,P,'π0.5 itself (3.6B, zero latency) 73.5'),(57.0,O,'OFT itself (7.5B, zero latency) 57.0'),(65.0,G,'TurboVLA, zero latency 65.0')]:
    a.axhline(yi,color=c,ls=':',lw=1.3); a.text(4.85,yi+.4,lab,fontsize=7.8,color='#444',va='bottom',ha='right')
a.text(3.25,50.5,'OFT round − π0.5 round:\n+3.0 [−2.0, +8.0]  (rule: not supported)\nstudent − OFT itself: +7.0 [+1.5, +12.5]\n(post hoc, my computation)',fontsize=8,va='top')
a.set(xlim=(-.2,4.9),ylim=(42,78),xticks=[0,1,2,3],ylabel='Spatial success % at 10 cm/s (no exclusion)',
      title='(a) Teachers 16.5 points apart give the same student (~62-64)')
a.set_xticklabels(['demos only','+ round 1','+ round 2','+ round 3'])
# (b) interface probe
lab=['7 × 7 × 64\n(deployed, rn50x4)','14 × 14 × 64\n(rn50 layer 3)']
d=[54.0,29.5]; r1=[59.5,None]; xx=np.arange(2); w=.36
for xi,v in zip(xx-w/2,d):
    b.bar(xi,v,w-.04,color=G); lo,hi=wil(v); b.plot([xi]*2,[v-lo,v+hi],color='#333',lw=1); b.text(xi,v+hi+1,f'{v:.1f}',ha='center',fontsize=8.5)
b.bar(xx[0]+w/2,59.5,w-.04,color=Gr); lo,hi=wil(59.5); b.plot([xx[0]+w/2]*2,[59.5-lo,59.5+hi],color='#333',lw=1); b.text(xx[0]+w/2,59.5+hi+1,'59.5',ha='center',fontsize=8.5)
b.bar(xx[1]+w/2,63.0,w-.04,color=Gr); lo,hi=wil(63.0); b.plot([xx[1]+w/2]*2,[63-lo,63+hi],color='#333',lw=1); b.text(xx[1]+w/2,63+hi+1,'63.0',ha='center',fontsize=8.5)
b.text(.5,84,'after 1 round: +3.5 [−3.0, +10.5] (rule: not supported)\nthe weak start (−24.5) is erased',ha='center',fontsize=8)
b.bar(0,0,color=G,label='demos only'); b.bar(0,0,color=Gr,label='+ 1 DAgger round (π0.5)')
b.set_xticks(xx); b.set_xticklabels(lab,fontsize=8.5)
b.set(ylim=(0,92),ylabel='Spatial success % at 10 cm/s',title='(b) Interface probe: different start, same end')
b.legend(fontsize=8,frameon=False,loc='upper center',bbox_to_anchor=(.5,.86),ncol=2)
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y'); ax.set_axisbelow(True)
a.legend(fontsize=8,frameon=False,loc='lower right')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/teacher_saturation.png',dpi=150); print('ok')
