# P-H0 / P-H1 uncertainty-triggered Pi <-> pi0.5 hybrid (QUEUE 19:38-21:31 UTC Nov 25). Spatial, dagger2 head (t2_ours_dagger2.pt).
# (a) Offline: hybrid_probe.py, 57,678 held-out r3 states / 400 episodes; AUROC for predicting top-quartile disagreement e with pi0.5's label.
# (b) Closed loop, release belt 10 cm/s, n = 200, no exclusion: g141 dagger2 alone, g207 H-u (q 0.32) and H-all (q 1), g208 H-fixed partial (13/40 jobs, trend only),
#     pi0.5 alone g127 (zero latency, E5), TurboVLA zero latency g183. Diffs: cmp.py. (c) Pi 5 board timing of the numpy flow head, 1 BLAS thread, median of 30.
# Made 2026-11-25 21:45 UTC; g208 complete and g209 (hold / zero delay, always-call) added 2026-11-26 00:38 UTC.
# pi0.5 server-only sync E5 at 100 / 200 ms (g130) and 1.2 s (g129) added 2026-11-26 03:40 UTC (QUEUE 00:39 correction; unseeded server noise).
# 'acts i-j' = which of pi0.5's plan indices run per call (my reading of rt_eval_exp.py: the next student plan lands 8 steps after the decision).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; P='#CC79A7'; G='#888'; O='#E69F00'; B='#0072B2'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b,c)=plt.subplots(1,3,figsize=(19,5),gridspec_kw={'width_ratios':[1.0,1.9,.9]})
A=[('flow-sample spread u\n(16 samples)',.922,.913,.931,B),('time in episode',.801,None,None,G),('gripper open/closed',.566,None,None,G),('random',.5,None,None,'#ccc')]
for i,(n,v,lo,hi,col) in enumerate(A):
    a.barh(len(A)-1-i,v,color=col,height=.6); a.text(v+.01,len(A)-1-i,f'{v:.3f}',va='center',fontsize=8.5)
a.errorbar(.922,3,xerr=[[.009],[.009]],color='#222',capsize=3)
a.axvline(.65,color='#333',ls='--',lw=.9); a.text(.655,3.45,'rule ≥ 0.65',fontsize=7.5)
a.text(.66,.55,'u within successful eps 0.933\nwithin failed eps 0.857\nfirst 20 steps only 0.930\ntime-stratified 0.886',fontsize=7.5,color=B,va='top')
a.set(yticks=range(len(A)),xlim=(.45,1.0),xlabel='AUROC for "π0.5 would act differently"\n(top-quartile ‖head − π0.5‖, held-out states)',title='(a) Offline: the head knows when it\ndisagrees with π0.5 (P-H0, supported)')
a.set_yticklabels([x[0] for x in A[::-1]],fontsize=8)
R=[('our head\nalone',63.5,Gr,None,''),('u-trigger',61.5,B,'−2.0',''),('ULAP fixed\nschedule',62.0,B,'−1.5',''),('random',62.0,B,'−1.5',''),
   ('aligned\n150 ms late',62.5,'#56B4E9','−1.0','acts 3-7'),('hold arm\n150 ms',67.0,'#56B4E9','+3.5','acts 0-4'),('zero\ndelay',66.0,'#56B4E9','+2.5','acts 0-7'),
   ('π0.5 alone\n0 ms',73.5,P,None,'acts 0-4'),('100 ms',70.0,P,None,''),('200 ms',69.0,P,None,''),('1.2 s',67.5,P,None,''),('TurboVLA\n0 latency',65.0,O,None,'')]
X=[0,1.3,2.3,3.3,4.6,5.6,6.6,7.9,8.9,9.9,10.9,12.2]
for x,(n,v,col,d,ex) in zip(X,R):
    b.bar(x,v,.8,color=col); lo,hi=wil(v); b.plot([x,x],[v-lo,v+hi],color='#333',lw=1); b.text(x,v+hi+1,f'{v:.1f}',ha='center',fontsize=8)
    if d: b.text(x,29,d,ha='center',fontsize=8,weight='bold',color='white')
    if ex: b.text(x,36,ex,ha='center',fontsize=6.6,color='white' if col!='#56B4E9' else '#123',rotation=90,va='bottom')
b.axhline(63.5,color=Gr,ls=':',lw=1)
b.text(2.3,84,'call π0.5 on 32% of decisions\n(g207 / g208)',ha='center',fontsize=7.5,color='#333'); b.text(5.6,84,'call π0.5 at every decision\n(g207 / g209)',ha='center',fontsize=7.5,color='#333'); b.text(9.4,84,'π0.5 server only, stop-and-think\n(g127, g130, g129)',ha='center',fontsize=7.5,color='#333')
b.set(xticks=X,ylim=(25,92),ylabel='success % at 10 cm/s (Spatial, no exclusion)',title='(b) Closed loop: no trigger beats a fixed schedule; calling π0.5 every time adds ≤ 3.5,\nabout what server-only π0.5 gives at that pause (bold: − head alone, all n.s.)')
b.set_xticklabels([r[0] for r in R],fontsize=7)
ns=[1,4,8,16]; ms=[13.6,39.2,49.9,70.2]; au={4:.899,8:.916,16:.922}
T=[45+m-13.6 for m in ms]
c.plot(ns,T,'o-',color=B,ms=8,mec='white',lw=2)
for n_,t in zip(ns,T): c.text(n_+(.0 if n_<16 else -.2),t-(14 if n_ in (4,8) else (-4 if n_==1 else -6)),f'{t:.0f} ms'+(f'\nAUROC {au[n_]:.3f}' if n_ in au else ''),ha='center',fontsize=7.8,va='bottom' if n_ not in (4,8) else 'top')
c.axhline(100,color='#D55E00',ls='--',lw=1); c.text(8.5,102,'2-step budget (100 ms) assumed in simulation',ha='center',fontsize=7.5,color='#D55E00',va='bottom')
c.axhline(45,color=G,ls=':',lw=1); c.text(16.4,47,'decision without trigger',ha='right',fontsize=7.5,color=G)
c.set(xticks=ns,xlim=(-.5,17),ylim=(30,125),xlabel='flow samples for u (measured on Pi 5)',ylabel='decision time with trigger (ms)',title='(c) Board cost: 16 samples break the\ndelay budget; 4 keep most of the signal')
for ax in (a,b,c): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='x' if ax is a else 'y'); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('hybrid.png',dpi=150); print('ok')
