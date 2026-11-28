# Camera realism (camfx = 1.5 px Gaussian blur + 2% pixel noise, applied inside our encoder only), Spatial, release belt 10 cm/s, async d2, E8,
# belt seeds 5000-8000, n = 200 per bar, no exclusion, paired cluster bootstrap (40 clusters). Clean: g147 demo, g141 dagger2, g121 si3v s0.
# camfx: g173 (demo, dagger2), g174 (si3v). nfe: g173b. Made 2026-11-24 06:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; B='#0072B2'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.6),gridspec_kw={'width_ratios':[1.35,1]})
H=[('demo-only head',54.0,12.0,'−42.0 [−51.5, −32.5]',G),('DAgger r2 head',63.5,26.0,'−37.5 [−47.5, −28.0]',Gr),('shipped si3v\n(noise-trained encoder)',58.0,29.0,'−29.0 [−37.0, −21.0]',B)]
x=np.arange(3); w=.38
for i,(n,c0,c1,d,col) in enumerate(H):
    for dx,v,al,hatch in [(-w/2,c0,1,''),(w/2,c1,.45,'//')]:
        a.bar(i+dx,v,w-.04,color=col,alpha=al,hatch=hatch,edgecolor='white')
        lo,hi=wil(v); a.plot([i+dx]*2,[v-lo,v+hi],color='#333',lw=1); a.text(i+dx,v+hi+1.2,f'{v:.1f}',ha='center',fontsize=8.5)
    a.text(i,88,d,ha='center',fontsize=8.5,weight='bold',color='white',bbox=dict(fc='#333',ec='none'))
from matplotlib.patches import Patch
hd=[Patch(fc='#777',label='clean simulated frames'),Patch(fc='#ccc',hatch='//',ec='white',label='1.5 px blur + 2% pixel noise')]
a.set(xticks=x,ylim=(0,98),ylabel='success % at 10 cm/s (no exclusion)',title='(a) Every head loses 29-42 points to a mildly degraded camera')
a.set_xticklabels([h[0] for h in H],fontsize=8.5); a.legend(handles=hd,fontsize=8,frameon=False,loc='upper right',bbox_to_anchor=(1,.86))
R=[('DAgger − demo, both degraded (g173a)',14.0,4.0,24.0,Gr),('si3v − DAgger, both degraded (g174)',3.0,-6.0,12.0,B),
   ('DAgger + own rollouts − DAgger, clean (g172)',-1.0,-5.0,2.5,G),('2 flow steps − 4 (35 vs 47.5 ms), clean (g173b)',-3.5,-9.0,2.0,G)]
for i,(n,m,lo,hi,c) in enumerate(R[::-1]):
    b.plot([lo,hi],[i,i],color=c,lw=2); b.plot(m,i,'o',color=c,ms=9,mec='white'); b.text(m,i+.22,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=8)
b.axvline(0,color='#333',lw=.8)
b.set_ylim(-.5,len(R)-.3); b.set_yticks(range(len(R))); b.set_yticklabels([r[0] for r in R[::-1]],fontsize=8)
b.set(xlim=(-12,27),xlabel='difference (points, Spatial 10 cm/s)',title='(b) The DAgger gain survives the camera')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y' if ax is a else 'x')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/camera.png',dpi=150); print('ok')
