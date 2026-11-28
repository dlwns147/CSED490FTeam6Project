# Scoreboard: ours - baseline (success points) at 5 cm/s back-and-forth and 10 cm/s random, 95% cluster-bootstrap CI.
# Sources: g67 (SmolVLA), Q30/g88 (MINERVA), g90s (TurboVLA CPU, point only), g69+g94 vs g107 (TurboVLA official stats d7, 8 belt
# seeds pooled; release-belt row = g117p verdict 2026-11-22 03:40 UTC, computed 2026-11-21 16:00 UTC with rt_gate/analysis/compare.py, per-arm exclusion), g91 vs g107 (ours without SI).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
B='#0072B2'; G='#888888'
R=[('SmolVLA (605M), instant inference',            (26.1,17.9,33.7),(24.3,13.2,35.5),B),
   ('MINERVA (0.54M), board delay',                  (21.9,14.2,29.9),(13.6,5.4,21.7),B),
   ('TurboVLA (216M), CPU only, 1.18 s',             (14.6,None,None),(39.9,None,None),B),
   ('TurboVLA, vision on NPU, ≈0.35 s (8 belt seeds)',(7.7,0.0,15.9),  (11.7,2.9,20.3),B),
   ('same, release belt (no belt artefact)',          (None,None,None),(-7.4,-13.3,-1.8),'#D55E00'),
   ('same, but ours WITHOUT self-imitation',         (-4.0,-13.3,5.5),(-0.2,-12.6,12.1),G)]
fig,axs=plt.subplots(1,2,figsize=(10.5,4.1),sharey=True)
for ax,k,title in [(axs[0],1,'5 cm/s back-and-forth'),(axs[1],2,'10 cm/s random')]:
    ax.axvline(0,color='#555',lw=.9)
    for i,r in enumerate(R):
        m,lo,hi=r[k]; y=len(R)-1-i; c=r[3]
        if m is None: ax.text(0.5,y,'not run',fontsize=8,color='#777',va='center'); continue
        if lo is not None: ax.plot([lo,hi],[y,y],color=c,lw=2.2,solid_capstyle='round')
        ax.plot(m,y,'o' if lo is not None else 'D',color=c,ms=8,mec='white',mew=1.5)
        ax.text(min(m,37),y+.2,f'{m:+.1f}',ha='center',va='bottom',fontsize=8,color='#222')
    ax.set(title=title,xlim=(-16,44),ylim=(-.7,5.7),xlabel='ours − baseline (success points)')
    ax.grid(axis='x',color='#eee'); ax.spines[['top','right','left']].set_visible(False); ax.tick_params(left=False)
axs[0].set_yticks(range(len(R))); axs[0].set_yticklabels([r[0] for r in R][::-1],fontsize=8.5)
fig.text(0.99,0.02,'◆ = point estimate only (no interval)',fontsize=7.5,color='#555',ha='right')
fig.suptitle('Clear wins against slow or weak rivals; no advantage against a fairly deployed TurboVLA once the belt artefact is removed',fontsize=10.5)
plt.tight_layout(w_pad=2.5); plt.savefig('scoreboard.png',dpi=150); print('ok')
