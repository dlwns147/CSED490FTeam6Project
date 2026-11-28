# Deployment on the Pi. (a) P-S / P-Q: Spatial 10 cm/s success (n = 200, no exclusion) vs. head time on the Pi 5 CPU (deployed NumPy head, 1 sample, nfe 4, 1 thread, 60 runs; QUEUE 21:55).
#     Float: g225 w256 / w512, g141 w1024. Fake-int8 (g227) plotted at the float CPU time (an int8 NPU head time is not measured yet). Differences vs. w1024 float: cmp.py, verified 00:40 UTC.
# (b, c) Q-Pi6: 30 min on the real Pi 5 + Hailo-8L, data rt_gate/analysis/qpi6 (board decision = Hailo encode + CPU head, cols 2 + 4; 30 s rolling median and p99); vcgencmd log every 5 s.
# Made 2026-11-27 00:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np, re
Gr='#009E73'; B='#0072B2'; O='#E69F00'; G='#888'; V='#D55E00'
D='/NAS/SJ/POSTECH/dl_imp/project/rt_gate/analysis/qpi6/'
fig=plt.figure(figsize=(15,4.6)); gs=fig.add_gridspec(2,2,width_ratios=[1,1.25],hspace=.45)
a=fig.add_subplot(gs[:,0]); b=fig.add_subplot(gs[0,1]); c=fig.add_subplot(gs[1,1],sharex=b)
ms=[3.29,5.44,13.45]; fl=[59.5,61.5,63.5]; q8=[None,62.5,60.5]; lab=['w 256\n0.6 M','w 512\n2.2 M','w 1024 (shipped)\n8.7 M']
d=['−4.0 [−10.0, +1.5]','−2.0 [−6.5, +2.5]','reference']
a.plot(ms,fl,'o-',color=Gr,ms=9,lw=2,mec='white',label='float head')
a.plot(ms[1:],q8[1:],'s',color=B,mfc='white',mew=2,ms=9,label='fake-int8 head (g227)')
for x,y,l,dd in zip(ms,fl,lab,d): a.text(x,53.2,l,ha='center',fontsize=8); a.text(x,y-1.0,dd,ha='center',fontsize=7.5,weight='bold',va='top')
a.annotate('int8 +1.0 [−4.5, +6.0]\n(vs. w 512 float)',xy=(5.44,62.8),xytext=(6.5,65.6),fontsize=7.5,color=B,arrowprops=dict(arrowstyle='->',color=B)); a.text(13.45*1.1,60.5,'int8 −3.0\n[−8.0, +2.0]',fontsize=7.5,color=B,va='center')
a.axhspan(60.5,63.5,color='#eee',zorder=0); a.text(2.5,63.7,'within −3 of the shipped head',fontsize=7.5,color='#555')
a.set(xscale='log',xlim=(2.4,30),ylim=(52,68),xticks=[3,5,10,20],xlabel='head time on the Pi 5 CPU (ms, log)',ylabel='Spatial success %, 10 cm/s',
      title='(a) Knee at w 512: 4× fewer parameters, 2.5× faster,\nwithin the margin; int8 costs ≤ 3 points')
a.set_xticklabels(['3','5','10','20']); a.legend(fontsize=8,frameon=False,loc='upper left',bbox_to_anchor=(0,1))
t0=None
for p,col,nm in [('A',Gr,'A: one decision / 400 ms'),('B',V,'B: back-to-back')]:
    r=np.load(D+f'qpi6_{p}.npy'); t0=t0 or r[0,0]; t=(r[:,0]-t0)/60; y=r[:,2]+r[:,4]
    bins=np.arange(t[0],t[-1],.5); md=[np.median(y[(t>=s)&(t<s+.5)]) for s in bins]; p99=[np.percentile(y[(t>=s)&(t<s+.5)],99) for s in bins]
    b.plot(bins+.25,md,color=col,lw=2,label=nm+' (median)'); b.plot(bins+.25,p99,color=col,lw=1,ls=':')
b.text(1,61,'dotted: p99',fontsize=7.5,color='#555'); b.set(ylim=(30,70),ylabel='board decision (ms)',title='(b, c) 30 min on the real board: decision time flat, no throttling (Q-Pi6)')
b.legend(fontsize=7.5,frameon=False,loc='lower right',ncol=2)
T=[];C=[];F=[]
for l in open(D+'qpi6_thermal.log'):
    m=re.match(r"(\d+) temp=([\d.]+).*frequency\(0\)=(\d+).*fan=(\d+)",l)
    if m: T.append((int(m[1])-t0)/60); C.append(float(m[2])); F.append(int(m[4]))
c.plot(T,C,color=O,lw=2); c.set(ylim=(40,70),ylabel='SoC °C',xlabel='minutes')
fo=next(i for i,f in enumerate(F) if f>0); c.annotate('fan on',xy=(T[fo],C[fo]),xytext=(T[fo]+2,44),fontsize=7.5,arrowprops=dict(arrowstyle='->',color='#555'))
c.text(T[-1],C[-1]+1.5,f'max {max(C):.1f} °C, throttle 0x0',ha='right',fontsize=7.5)
for ax in (a,b,c): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee')
plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/deploy_frontier.png',dpi=150,bbox_inches='tight'); print('ok')
