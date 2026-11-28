# (a) B1 (QUEUE 15:05): best Pi-deployable policy, Spatial, release belt 10 cm/s, belt seeds 5000-8000, 40 clusters, n = 200 per bar, no exclusion,
#     each policy at its own Pi-feasible latency. dagger2 g141 (47.5 ms, async d2 E8); si3v g121; TurboVLA-CPU g121 (1.18 s, sync d24 E12); MINERVA g121 (d2, its execution);
#     SmolVLA g123 at ZERO latency (upper bound; ~30 s per decision on the Pi). Reference, not Pi-feasible: pi0.5 g127 (0 latency), g129 (1.2 s pause).
# (b) g179 physically rendered motion blur (exposure T, 5 sub-frames over interpolated sim states): dagger2 vs dagger2cam (trained on Gaussian blur 1.5 px + noise 2%).
#     40 ms: in progress, not plotted. Made 2026-11-24 15:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; B='#0072B2'; P='#CC79A7'; V='#D55E00'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(14,4.8),gridspec_kw={'width_ratios':[1.4,1]})
R=[('ours: DAgger head (47.5 ms; 12M head + 9.5M encoder)',63.5,None,Gr),('ours: shipped si3v (47.5 ms)',58.0,'+5.5 [+0.5, +10.5]',B),('TurboVLA 216M, CPU only (1.18 s)',60.0,'+3.5 [−3.0, +10.0]',G),
   ('MINERVA 0.54M (its own execution)',55.0,'+8.5 [+4.0, +13.0]',G),('SmolVLA 450M at 0 latency (~30 s on Pi)',37.5,'+26.0 [+18.5, +34.0]',G),
   ('π0.5 3.6B, 1.2 s pause (not on Pi)',67.5,'−4.0 [−10.5, +2.5]',P),('π0.5 3.6B, 0 latency (not on Pi)',73.5,'−10.0 [−16.5, −4.0]',P)]
R=R[::-1]
for i,(n,v,d,c) in enumerate(R):
    a.barh(i,v,.68,color=c,alpha=1 if c!=P else .55,hatch='//' if c==P else '',edgecolor='white')
    lo,hi=wil(v); a.plot([v-lo,v+hi],[i,i],color='#333',lw=1); a.text(v+hi+1,i,f'{v:.1f}',va='center',fontsize=8.5)
    a.text(118,i,d if d else '(reference)',va='center',ha='right',fontsize=8,weight='bold' if d else None,color='#222')
a.axhline(1.5,color='#bbb',ls='--',lw=1)
a.text(118,len(R)-.35,'DAgger head − policy',ha='right',fontsize=8,color='#555')
a.set(yticks=range(len(R)),xlim=(0,119),ylim=(-.6,len(R)-.1),xlabel='success % at 10 cm/s (no exclusion, n = 200)',title='(a) Spatial 10 cm/s: ahead of MINERVA / SmolVLA, tied with TurboVLA-CPU')
a.set_yticklabels([r[0] for r in R],fontsize=8)
T=[0,10,20]; mm=[0,1,2]
b.plot(T,[63.5,61.5,59.0],'-o',color=Gr,ms=8,lw=2,mec='white',label='DAgger r2 (clean training)')
b.plot(T,[61.0,61.5,60.5],'-s',color=V,ms=8,lw=2,mec='white',label='+ Gaussian-blur camera round')
for x,y,s in [(10,61.5,'−2.0 [−7.0, +3.0]'),(20,59.0,'−4.5 [−9.5, 0.0]')]: b.text(x,y-4,s,ha='center',fontsize=8,color=Gr)
b.text(20,64.5,'cam − plain\n+0.0 (39 / 40)',ha='center',fontsize=8,color=V)
b.axhline(26,color=Gr,ls=':',lw=1.2); b.text(-1.5,22.5,'plain head under the 1.5 px Gaussian stress test: 26.0',fontsize=8,color=Gr)
b.set(xticks=T,xlim=(-2,24),ylim=(20,72),xlabel='exposure time (ms); bowl travel during exposure: 0 / 1 / 2 mm',ylabel='success % (n = 200)',title='(b) Physical motion blur: small, gradual cost')
b.text(23.5,40,'40 ms\npending',ha='right',fontsize=8,color='#777')
b.legend(fontsize=8,frameon=False,loc='center left',bbox_to_anchor=(0,.42))
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='x' if ax is a else 'y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/baselines_blur.png',dpi=150); print('ok')
