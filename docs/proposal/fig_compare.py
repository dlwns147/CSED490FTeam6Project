# Proposal Fig 2: ours vs. VLAs on moving-object tasks (release belt 10 cm/s, no exclusion), simulation with each model's Pi constraint:
#  ours = DAgger head (sim; g141/g162/g205/g216), diamond = same head on the real Pi (g156+g219, g167, g210, g221).
#  TurboVLA = 1.18 s per decision (its Pi CPU time); SmolVLA = zero latency (generous: 30 s on the Pi); pi0.5 = GPU server, 100 ms round trip (g130/g211); LIBERO-10 pi0.5 only at zero latency (g213, hollow).
#  Baseline values = ours - (ours - baseline) from cmp.py verdicts (pi_progress_261113.md section 3). Made 2026-11-27.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; P='#CC79A7'; G='#888'; Gl='#BBBBBB'
S=['Object','LIBERO-10','Goal','Spatial']
ours=[85.0,68.5,65.0,63.5]; board=[83,69,65,61.5]
turbo=[85-28.5,68.5-16.5,65-7.5,63.5-3.5]; smol=[85-26.5,68.5-42.5,65-25.0,63.5-26.0]; pi=[82.0,75.5,65.0,70.0]
fig,(a,b)=plt.subplots(1,2,figsize=(10.5,3.1),gridspec_kw={'width_ratios':[1.5,1]})
x=np.arange(4); w=.2
A=[('ours 21M (simulated, Pi timing)',ours,Gr),('TurboVLA 216M, Pi CPU (1.2 s)',turbo,G),('SmolVLA 450M, no delay',smol,Gl),('π0.5 3.6B, GPU server (100 ms)',pi,P)]
for k,(n,v,c) in enumerate(A):
    xs=x+(k-1.5)*w
    for i,(xi,vi) in enumerate(zip(xs,v)):
        hollow=(c==P and i==1)
        a.bar(xi,vi,w-.02,color='white' if hollow else c,edgecolor=c,hatch='///' if hollow else None,label=n if i==0 else None,lw=1)
        (a.text(xi,vi-9,f'{vi:g}',ha='center',fontsize=6.5,color='white',weight='bold') if c==Gr else a.text(xi,vi+1.5,f'{vi:.0f}',ha='center',fontsize=6.5))
a.plot(x-1.5*w,board,'D',color='#111',mec='white',ms=5,label='ours measured on the real board')
a.set(xticks=x,ylim=(0,122),yticks=[0,20,40,60,80,100],ylabel='success % (belt 10 cm/s)',title='(a) Task success (objects moving at 10 cm/s)')
a.set_xticklabels(S,fontsize=8.5); a.legend(fontsize=6.5,frameon=False,loc='upper center',ncol=3,columnspacing=.8); a.text(1+1.5*w,84,'no\ndelay',ha='center',fontsize=6,color=P)
L=[('SmolVLA 450M, Pi CPU',30000,Gl),('TurboVLA 216M, Pi CPU',1180,G),('π0.5 3.6B, GPU server',71,P),('ours 21M, Pi 5 + Hailo-8L',47.0,Gr),('ours, 4× smaller head',32.4,'#7FCFB5')]
for i,(n,v,c) in enumerate(L[::-1]):
    b.barh(i,v,color=c,height=.6); b.text(v*1.15,i,f'{v/1000:.2f} s' if v>=1000 else f'{v:g} ms',va='center',fontsize=8)
b.set(xscale='log',xlim=(10,2e5),yticks=range(5),xlabel='time per decision (log scale)',title='(b) Time per decision')
b.set_yticklabels([l[0] for l in L[::-1]],fontsize=8)
for z in (a,b): z.spines[['top','right']].set_visible(False)
a.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('fig2_compare.png',dpi=200,bbox_inches='tight'); print('ok')
