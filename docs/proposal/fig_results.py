# Proposal results, all measured on the real Pi 5 + Hailo-8L (hardware-in-the-loop), cmp.py-verified.
# (a) Q-Pi9a: Object 10 cm/s, both on the Pi: ours 83 vs TurboVLA (Pi CPU, 1.18 s) 53, +30.0 [+20,+41]. pi0.5 does not fit; SmolVLA 30 s/decision.
# (b) PI_RESULTS.md: DAgger vs demo-only on the Pi Spatial 52.0->61.5, Object 63.0->83.0, Goal 44.2->65.0, LIBERO-10 52.0->69.0; Q-Pi10 camera 30deg 79->94; Q-Pi16 object moved 8 cm 45->78.
# (c) ours on the Pi, belt 10 vs 20 cm/s with direction flips, same cells: Spatial 58 -> 62 (Q-Pi11), Object 83 -> 76. Board results only; baselines CPU-only. Made 2026-11-28.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#777'; B='#0072B2'; P='#CC79A7'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b,c)=plt.subplots(1,3,figsize=(11,3.1),gridspec_kw={'width_ratios':[1.15,2.6,.01],'wspace':.42})
X=[('π0.5\n3.6B',None,'does not\nfit'),('SmolVLA\n30 s',None,'too slow\nto run'),('TurboVLA\n1.2 s',53,G),('ours\n32 ms',83,Gr)]
for i,(n,v,col) in enumerate(X):
    if v is None: a.text(i,8,col,ha='center',va='bottom',fontsize=7,color='#888'); continue
    a.bar(i,v,.62,color=col); lo,hi=wil(v,100); a.plot([i,i],[v-lo,v+hi],color='#333',lw=1); a.text(i,v+hi+2,f'{v}',ha='center',fontsize=9,weight='bold')
a.plot([2,2,3,3],[96,99,99,96],color='#333',lw=1); a.text(2.5,101,'+30',ha='center',fontsize=9,weight='bold')
a.set(xticks=range(4),ylim=(0,110),xlim=(-.55,3.5),ylabel='success % on the real Pi',title='(a) On the Pi (Object, moving);\nbaselines on its CPU')
a.set_xticklabels([x[0] for x in X],fontsize=6.8)
# (b) simulation example, Object task 5 (put the can in the basket), seed 6001, init0 6, belt rand 10 cm/s (+-5 cm, random flips), each at its Pi delay
#     (ours async d2 = 32-47 ms; TurboVLA sync d24 = 1.2 s Pi CPU). Same episode as g182/g162 sc6000_t5 ep1; re-rendered 2026-11-28 with demo/make_demo.py
#     (frames every 2 steps = 0.1 s): ours lifts at step 66 (3.3 s), succeeds at 127; TurboVLA never lifts (closest 1.6 cm), episode ends at 856.
#     Can x offset (px, template-tracked): turbo frame 90 -> -14 (about -5 cm), 140 -> -6; ~2.6 px per cm.
D='/NAS/SJ/POSTECH/dl_imp/project/demo/'
FO=np.load(D+'libero_object_t5_s6001_v10_ours.npz')['fr']; FT=np.load(D+'libero_object_t5_s6001_v10_turbo_cpu.npz')['fr']
b.axis('off'); fig.delaxes(c)
gs=b.get_subplotspec().subgridspec(2,4,wspace=.04,hspace=.22)
Y=(70,190); X=(105,225); cx,cy=159-X[0],169-Y[0]
rows=[('ours\n32 ms',Gr,FO,[(0,'0 s','',0),(15,'1.5 s','reaching',0),(33,'3.3 s','lifted ✓',None),(63,'6.3 s','in basket ✓',None)]),
      ('Turbo-\nVLA\n1.2 s',G,FT,[(0,'0 s','',0),(15,'1.5 s','first decision',0),(90,'9 s','arrives; can moved',-14),(140,'14 s','misses ✗',-6)])]
for r,(n,col,F,S) in enumerate(rows):
    for k,(i,t,tx,dx) in enumerate(S):
        ax_=fig.add_subplot(gs[r,k]); ax_.imshow(F[i][Y[0]:Y[1],X[0]:X[1]]); ax_.set_xticks([]); ax_.set_yticks([])
        for sp in ax_.spines.values(): sp.set_color(col); sp.set_linewidth(1.5)
        ax_.plot([cx-14,cx+14],[cy,cy],color='#FFD700',lw=2.2,solid_capstyle='butt'); ax_.plot([cx-14,cx-14],[cy-3,cy+3],color='#FFD700',lw=2.2); ax_.plot([cx+14,cx+14],[cy-3,cy+3],color='#FFD700',lw=2.2)
        if dx is not None: ax_.plot(cx+dx,cy+6,'^',color='#FFD700',ms=8,mec='black',mew=.7)
        ax_.set_title(t,fontsize=8,pad=2)
        if k==0: ax_.set_ylabel(n,fontsize=8.5,color=col,weight='bold',rotation=0,ha='right',va='center')
        if tx: ax_.text(.03,.95,tx,va='top',transform=ax_.transAxes,fontsize=7,color='white',weight='bold',bbox=dict(fc=col,ec='none',pad=1.2))
b.set_title('(b) Example in simulation, each at its Pi delay: put the can in the basket\n(yellow bar: the can slides ±5 cm at 10 cm/s; ▲ where the can is)',fontsize=9.5,pad=26)
a.spines[['top','right']].set_visible(False)
plt.savefig('fig_results.png',dpi=200,bbox_inches='tight'); print('ok')
