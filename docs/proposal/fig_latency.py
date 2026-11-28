# Proposal Fig 2: the latency cost of a big model on the Pi, and ours. Release belt 10 cm/s, no exclusion, simulation (ours also on the real board: diamonds).
# TurboVLA (216M) with no delay vs. at its Pi CPU time (1.18 s): g183/g182 (Object), g220 (LIBERO-10), g206 (Goal), g183/g121 (Spatial); cmp.py verified 2026-11-27 06:20 UTC.
# Ours: DAgger head g162 / g216 / g205 / g141; board g167 / g221 / g210 / g156+g219.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#777'; P='#CC79A7'
S=['Object','LIBERO-10','Goal','Spatial']
t0=[73.0,62.0,55.6,65.0]; tc=[56.5,52.0,57.5,60.0]; d=['−16.5*','−10.0*','+1.9','−5.0']
ours=[85.0,68.5,65.0,63.5]; board=[83,69,65,61.5]
fig,(a,b)=plt.subplots(1,2,figsize=(10.5,3.2),gridspec_kw={'width_ratios':[1.45,1]})
x=np.arange(4); w=.26
a.bar(x-w,t0,w-.03,color='white',edgecolor=G,hatch='///',label='TurboVLA 216M, if it had no delay')
a.bar(x,tc,w-.03,color=G,label='TurboVLA at its real Pi speed (1.2 s)')
a.bar(x+w,ours,w-.03,color=Gr,label='ours (32-47 ms on the Pi)')
a.plot(x+w,board,'D',color='#111',mec='white',ms=5,label='ours measured on the real board')
for i in range(4):
    a.text(x[i]-w,t0[i]+1.5,f'{t0[i]:g}',ha='center',fontsize=7); a.text(x[i],tc[i]+1.5,f'{tc[i]:g}',ha='center',fontsize=7)
    a.text(x[i]+w,ours[i]-9,f'{ours[i]:g}',ha='center',fontsize=7,color='white',weight='bold')
    a.text(x[i]-w/2,max(t0[i],tc[i])+8,d[i],ha='center',fontsize=8,weight='bold',color='#333')
a.set(xticks=x,ylim=(0,118),yticks=[0,20,40,60,80,100],ylabel='success % (objects moving 10 cm/s)',title='(a) A slow model loses success; a fast one keeps it')
a.set_xticklabels(S,fontsize=8.5); a.legend(fontsize=6.8,frameon=False,loc='upper center',ncol=2)
L=[('π0.5 3.6B: does not fit (GPU only)',None,P),('SmolVLA 450M, Pi CPU',30000,'#BBB'),('TurboVLA 216M, Pi CPU',1180,G),('ours, 21M version',47.0,Gr),('ours, 4× smaller head',32.4,'#7FCFB5')]
for i,(n,v,c) in enumerate(L[::-1]):
    if v: b.barh(i,v,color=c,height=.6); b.text(v*1.15,i,f'{v/1000:.2f} s' if v>=1000 else f'{v:g} ms',va='center',fontsize=8)
    else: b.text(60,i,'cannot run on the Pi',va='center',fontsize=8,color=P)
b.axvline(50,color='#333',ls=':',lw=1); b.text(52,4.45,'50 ms control step',fontsize=7)
b.set(xscale='log',xlim=(10,2e5),ylim=(-.5,4.7),yticks=range(5),xlabel='time per decision on the Pi (log scale)',title='(b) Time per decision')
b.set_yticklabels([l[0] for l in L[::-1]],fontsize=8)
for z in (a,b): z.spines[['top','right']].set_visible(False)
a.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('fig2_latency.png',dpi=200,bbox_inches='tight'); print('ok')
