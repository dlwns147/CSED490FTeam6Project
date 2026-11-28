# Belt rule decides the headline: ours - rival (success points), standard belt (grey, point) vs release belt (blue, 95% cluster CI).
# Release belt = belt lets go once the gripper is closing within 6 cm of the object (rt_eval_exp.py --grel 0.06).
# pi0.5 row: g127 (verdict 15:09 UTC), release belt only. Sources: SmolVLA std g67, release g123 (fresh seeds, verdict 10:37 UTC); SI gain std g91, release g125 (si3v s0 vs no-SI, verdict 12:31 UTC); MINERVA std Q30/g88, release g121 final (verdict 08:57 UTC); TurboVLA CPU std g90s, release g121 final (verdict 08:57 UTC);
# TurboVLA NPU std g107, release g117p (no exclusion). g121 = interim, computed 2026-11-22 06:40 UTC with compare.py (no exclusion, its rule).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
B='#0072B2'; G='#9a9a9a'
R=[('π0.5 (3.6B), zero latency (can\'t run on the Pi)',(None,(-11.5,-19.0,-4.5),''),(None,(-15.5,-22.0,-9.5),'')),
   ('SmolVLA (605M), 30 s → instant',        (26.1,(16.5,9.5,23.5),''),      (24.3,(20.5,13.0,28.5),'')),
   ('MINERVA (0.54M), 0.1 s',                (21.9,(12.0,6.0,18.5),''),  (13.6,(3.0,-1.5,7.5),'')),
   ('TurboVLA (216M), CPU only, 1.18 s',     (14.6,(3.5,-4.5,12.0),''), (39.9,(-2.0,-10.0,6.0),'')),
   ('TurboVLA, vision on NPU, ≈0.35 s',      (7.7,None,''),                   (11.7,(-5.8,-11.2,-0.3),'')),
   ('self-imitation gain (ours vs. ours w/o SI)',(10.1,(8.5,2.5,15.0),''),     (11.0,(7.0,2.0,12.0),''))]
fig,axs=plt.subplots(1,2,figsize=(10.5,4.7),sharey=True)
for ax,k,title in [(axs[0],1,'5 cm/s back-and-forth'),(axs[1],2,'10 cm/s random')]:
    ax.axvline(0,color='#555',lw=.9)
    for i,r in enumerate(R):
        y=len(R)-1-i; s,rel,tag=r[k]
        if s is not None: ax.plot(s,y,'o',color=G,ms=8,mec='white',mew=1.5)
        if rel is None: ax.text(s+2,y,'release: not run',fontsize=7.5,color='#777',va='center'); continue
        m,lo,hi=rel; interim=bool(tag)
        if s is not None: ax.annotate('',xy=(m,y),xytext=(s,y),arrowprops=dict(arrowstyle='->',color='#bbb',lw=1))
        ax.plot([lo,hi],[y-.18,y-.18],color=B,lw=2.2,alpha=.5 if interim else 1,solid_capstyle='round')
        ax.plot(m,y-.18,'o',color=B,ms=8,mec='white',mew=1.5,alpha=.6 if interim else 1)
        ax.text(m,y+.08,f'{m:+.1f}'+(f'  (interim {tag})' if interim else ''),ha='center',va='bottom',fontsize=7.5,color='#222')
    ax.set(title=title,xlim=(-25,44),ylim=(-.7,5.6),xlabel='ours − rival (success points)')
    ax.grid(axis='x',color='#eee'); ax.spines[['top','right','left']].set_visible(False); ax.tick_params(left=False)
axs[0].set_yticks(range(len(R))); axs[0].set_yticklabels([r[0] for r in R][::-1],fontsize=8.5)
axs[1].plot([],[],'o',color=G,label='standard belt (drags a gripped bowl)'); axs[1].plot([],[],'o',color=B,label='release belt, 95% CI (pale = interim)')
fig.legend(*axs[1].get_legend_handles_labels(),fontsize=8,loc='lower center',ncol=2,frameon=False)
fig.suptitle('Release belt: ours beats SmolVLA and self-imitation helps; π0.5 (3.6B) beats ours by 11-16 points',fontsize=10.5)
plt.tight_layout(w_pad=2.5,rect=(0,0.07,1,1)); plt.savefig('belt_rule.png',dpi=150); print('ok')
