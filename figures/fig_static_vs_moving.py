# Static LIBERO-Spatial rank vs. moving-object rank (release belt 10 cm/s, belt seeds 5000-8000, n = 200 per point, no exclusion).
# still: pi0.5 g126 (99.0), OFT g190 (97.0), ours dagger2 g141 tri (99.0); TurboVLA still from an older batch (g95, stop-and-think d7, 90.0) -> hollow.
# 10 cm/s: pi0.5 g127 (73.5, 0 latency), OFT g190 (57.0, 0 latency), TurboVLA g183 (65.0, 0 latency), ours g141 (63.5, at its real ~0.1 s delay).
# (b) ours - each at 10 cm/s, paired cluster bootstrap (cmp.py, verified 03:40 UTC Nov 25). Made 2026-11-25 03:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; O='#E69F00'; P='#CC79A7'; B='#0072B2'
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.8),gridspec_kw={'width_ratios':[1.1,1]})
L=[('π0.5 (3.6B, 0 latency)',99.0,73.5,P,True),('OpenVLA-OFT (7.5B, 0 latency)',97.0,57.0,B,True),('TurboVLA (216M, 0 latency)',90.0,65.0,O,False),('ours (21M, on-board delay)',99.0,63.5,Gr,True)]
dy={'π0.5 (3.6B, 0 latency)':(1.2,0),'OpenVLA-OFT (7.5B, 0 latency)':(-1.2,0),'TurboVLA (216M, 0 latency)':(0,1.5),'ours (21M, on-board delay)':(0.2,-1.2)}
for n,s,m,c,full in L:
    a.plot([0,1],[s,m],'-',color=c,lw=2.5)
    a.plot(0,s,'o',ms=10,color=c if full else 'white',mec=c,mew=2); a.plot(1,m,'o',ms=10,color=c,mec='white')
    d0,d1=dy[n]; lab={'π0.5 (3.6B, 0 latency)':'99.0 (π0.5, ours)','ours (21M, on-board delay)':None}.get(n,f'{s:.1f}')
    if lab: a.text(-.06,s+(0 if 'ours' in lab else d0),lab,ha='right',va='center',fontsize=8.5)
    a.text(1.06,m+d1,f'{m:.1f}  {n}',va='center',fontsize=8.5,color='#222')
a.set(xlim=(-.75,2.1),ylim=(50,104),xticks=[0,1],ylabel='success % (no exclusion, n = 200)',title='(a) Static rank does not predict moving rank')
a.set_xticklabels(['still bowls\n(standard LIBERO)','release belt\n10 cm/s'])
a.text(0.02,51.5,'hollow: older batch (g95, 0.35 s delay)',fontsize=7.5,color='#555')
R=[('π0.5 (not on Pi)',-10.0,-16.5,-4.0,P),('TurboVLA, 0 latency',-1.5,-7.5,4.0,O),('OpenVLA-OFT, 0 latency',6.5,1.0,12.0,B)]
for i,(n,mm,lo,hi,c) in enumerate(R[::-1]):
    b.plot([lo,hi],[i,i],color=c,lw=2.5); b.plot(mm,i,'o',color=c,ms=9,mec='white'); b.text(mm,i+.18,f'{mm:+.1f} [{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=8.5)
b.axvline(0,color='#333',lw=.8)
b.set_yticks(range(3)); b.set_yticklabels([r[0] for r in R[::-1]],fontsize=9); b.set_ylim(-.5,2.6)
b.set(xlim=(-20,16),xlabel='ours − baseline (points, Spatial 10 cm/s)',title='(b) Ours vs. big models given free inference')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y' if ax is a else 'x'); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/static_vs_moving.png',dpi=150); print('ok')
