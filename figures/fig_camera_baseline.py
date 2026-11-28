# Camera line, closed 2026-11-25 17:08 UTC. Spatial, release belt 10 cm/s, belt seeds 5000-8000 (reused test seeds), n = 200 per bar, no exclusion, Wilson bars;
# differences by paired cluster bootstrap (cmp.py, verified 18:45 UTC). Degradation applied to every policy's input (incl. remote TurboVLA, zero latency).
# (a) training degradation camfx (blur 1.5 px + noise 0.02): TurboVLA g197; plain DAgger g173; privileged round seed 0 g176, seed 1 g202; feature augmentation g203.
# (b) held-out degradation B (blur 1.0 px + brightness x0.7): TurboVLA g201; plain g178; privileged g178; augmentation g204.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; B='#0072B2'; P='#CC79A7'; O='#E69F00'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,axs=plt.subplots(1,2,figsize=(13,4.9),sharey=True,gridspec_kw={'width_ratios':[5,4]})
PA=[('TurboVLA\n(216M, 0 latency)',45.5,B,None),('ours,\nplain DAgger',26.0,Gr,'−19.5 [−29.5, −10.0]'),('+ privileged\nround (seed 0)',62.0,P,'+16.5 [+10.0, +23.0]'),('+ privileged\nround (seed 1)',59.0,P,'+13.5 [+6.5, +20.5]'),('+ feature\naugmentation',60.0,O,'+14.5 [+8.5, +21.0]')]
PB=[('TurboVLA\n(216M, 0 latency)',58.5,B,None),('ours,\nplain DAgger',50.0,Gr,'−8.5 [−15.5, −2.0]'),('+ privileged\nround',60.0,P,'+1.5 [−4.0, +7.0]'),('+ feature\naugmentation',61.5,O,'+3.0 [−3.0, +9.0]')]
for ax,D,t,clean in [(axs[0],PA,'(a) The degradation the heads were trained on (blur 1.5 px + noise)',65.0),(axs[1],PB,'(b) A held-out degradation (blur 1.0 px + 30% darker)',65.0)]:
    for i,(n,v,c,d) in enumerate(D):
        ax.bar(i,v,.62,color=c); lo,hi=wil(v); ax.plot([i,i],[v-lo,v+hi],color='#333',lw=1); ax.text(i,v+hi+1,f'{v:.1f}',ha='center',fontsize=8.5)
        if d: ax.text(i,v+hi+5.5,d,ha='center',fontsize=7.6,weight='bold',color='#333')
    ax.axhline(D[0][1],color=B,ls=':',lw=1.2); ax.text(.5,D[0][1]-3.5,'TurboVLA',color=B,fontsize=8,ha='center')
    ax.set_xticks(range(len(D))); ax.set_xticklabels([d[0] for d in D],fontsize=8.5); ax.set_title(t,fontsize=10.5)
    ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y'); ax.set_axisbelow(True)
axs[0].set(ylim=(0,90),ylabel='Spatial success % at 10 cm/s, degraded camera')
axs[1].text(1.5,85,'bold: ours − TurboVLA, paired 95% CI',ha='center',fontsize=8,color='#555')
fig.suptitle('Training on degraded inputs beats TurboVLA only on the degradation it saw; privileged labels add nothing over augmentation',fontsize=11)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/camera_baseline.png',dpi=150); print('ok')
