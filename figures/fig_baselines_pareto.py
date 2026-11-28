# Baselines as success vs. time per decision on the Pi (log x). Release belt 10 cm/s, belt seeds 5000-8000 (reused test seeds), 40 clusters, n = 200, no exclusion.
# Spatial: ours g141 / demo-only g147 / si3v g121; TurboVLA-CPU g121 (1.18 s, sync d24 E12); TurboVLA-NPU g182 (~0.35 s, hypothetical: its vision did not compile for the Hailo, d7);
#   MINERVA g121 (run at our delay d2, its own execution); SmolVLA g123 evaluated at ZERO latency although it needs ~30 s per decision on the Pi; pi0.5 g127 (not Pi-feasible).
# Object: ours g162 / demo-only g150a; TurboVLA-NPU, TurboVLA-CPU, SmolVLA (zero latency) g182; MINERVA invalid (Spatial-only checkpoint, 0%).
# Dashed orange line: TurboVLA at ZERO latency (g183, sync d0, E12) = its skill with free inference.
# MINERVA is plotted at 0.1 s (= delay d2 x 50 ms control step): it was run at our delay; its own Pi time was not measured.
# Made 2026-11-24 18:40 UTC; g182 complete + g183 added 21:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#777'; B='#0072B2'; P='#CC79A7'; O='#E69F00'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,axs=plt.subplots(1,2,figsize=(13,4.9),sharey=True)
# entries: name, x, y, colour, marker, filled, diff label, (label x factor, label dy, ha)
S={'Spatial':[('ours: DAgger head',0.0475,63.5,Gr,'o',True,None,(1.15,3.5,'left')),('ours: demo-only head',0.0475,54.0,Gr,'o',False,None,(0.82,-2.5,'right')),('ours: shipped si3v',0.0475,58.0,B,'s',True,None,(0.82,1.5,'right')),
   ('MINERVA (run at our delay)',0.1,55.0,G,'^',True,'+8.5 [+4.0, +13.0]',(1.15,-6,'left')),('TurboVLA, NPU (hypothetical)',0.35,64.5,O,'D',False,'−1.0 [−7.0, +4.5]',(0.8,8,'left')),
   ('TurboVLA, CPU',1.18,60.0,O,'D',True,'+3.5 [−3.0, +10.0]',(1.15,-7,'left')),('SmolVLA, scored at 0 latency',30,37.5,G,'v',True,'+26.0 [+18.5, +34.0]',(0.6,3,'right'))],
   'Object':[('ours: DAgger head',0.0475,85.0,Gr,'o',True,None,(1.15,2,'left')),('ours: demo-only head',0.0475,61.5,Gr,'o',False,None,(1.15,-3,'left')),
   ('TurboVLA, NPU (hypothetical)',0.35,70.5,O,'D',False,'+14.5 [+7.5, +22.0]',(1.15,-5,'left')),('TurboVLA, CPU',1.18,56.5,O,'D',True,'+28.5 [+20.5, +37.0]',(1.15,-3,'left')),('SmolVLA, scored at 0 latency',30,58.5,G,'v',True,'+26.5 [+18.5, +34.5]',(1.6,-14,'right'))]}
REF={'Spatial':73.5,'Object':80.0}; T0={'Spatial':(65.0,'−1.5 [−7.5, +4.0]'),'Object':(73.0,'+12.0 [+5.5, +18.5]')}
for ax,(suite,L) in zip(axs,S.items()):
    ax.axhline(REF[suite],color=P,ls=':',lw=1.3); ax.text(0.008,REF[suite]+1.5,f'π0.5 (0 latency, not on Pi): {REF[suite]:.1f}',fontsize=7.5,color=P)
    t,dd=T0[suite]; ax.axhline(t,color=O,ls='--',lw=1.1,alpha=.8); tx,ha0=(55,'right'); sep='\n'; ax.text(tx,t+0.8,f'TurboVLA at 0 latency (g183): {t:.1f}{sep}DAgger − this {dd}',fontsize=7.3,color='#8a5a00',ha=ha0,va='bottom')
    for n,x,y,c,m,fill,d,(fx,dy,ha) in L:
        lo,hi=wil(y); ax.plot([x,x],[y-lo,y+hi],color=c,lw=1,alpha=.6)
        ax.plot(x,y,m,ms=10,color=c if fill else 'white',mec=c,mew=2)
        ax.text(x*fx,y+dy,n+(f'\nDAgger − this: {d}' if d else ''),fontsize=7.3,ha=ha,va='center',color='#222')
    if suite=='Object': ax.text(0.06,8,'MINERVA: invalid here (its checkpoint is Spatial-only; 0%)',fontsize=7.5,color='#555')
    if suite=='Spatial': ax.annotate('',xy=(30,30),xytext=(30,36),arrowprops=dict(arrowstyle='->',color=G)); ax.text(26,27,'real Pi latency\nwould only lower it',fontsize=7,ha='right',color='#555')
    ax.set_xscale('log'); ax.set(xlim=(0.007,60),ylim=(0,95),xlabel='time per decision on the Pi (s, log); hollow = not a pre-registered rule arm',title=f'({"ab"[list(S).index(suite)]}) {suite}, 10 cm/s')
    ax.set_xticks([0.05,0.1,0.35,1.18,5,30]); ax.set_xticklabels(['0.05','0.1','0.35','1.18','5','30'])
    ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee')
axs[0].set_ylabel('success % (no exclusion, n = 200)')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/baselines_pareto.png',dpi=150); print('ok')
