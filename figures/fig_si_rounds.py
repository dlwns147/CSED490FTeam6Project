# Later self-imitation rounds on the final student: change vs. the previous head, 3 seeds, paired bootstrap 95% CI.
# Numbers from QUEUE.md (Q13 g68, Q14 g69, Q17 g72, Q19 g75). g75 5 cm/s CI was not reported (point only).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=[('round 3, all speeds (g68)',      (6.3,3.0,9.7),  (-6.2,-11.7,-1.0),'dropped'),
   ('round 3, ≤ 7.5 cm/s only (g69)', (5.0,1.9,8.2),  (-0.8,-6.8,5.2),  'ADOPTED'),
   ('round 4, speed curriculum (g72)',(2.7,0.1,5.4),  (-3.5,-9.1,1.8),  'dropped'),
   ('round 4, rim-grip filter (g75)', (-1.3,None,None),(-2.1,-7.1,2.9), 'dropped')]
fig,axs=plt.subplots(1,2,figsize=(10,3.9),sharey=True)
for ax,k,title in [(axs[0],1,'5 cm/s back-and-forth'),(axs[1],2,'10 cm/s random')]:
    ax.axvspan(-3,4,color='#f2f2f2',zorder=0); ax.axvline(0,color='#999',lw=.8)
    ax.axvline(4,color='#009E73',ls='--',lw=1); ax.axvline(-3,color='#D55E00',ls='--',lw=1)
    for i,r in enumerate(R):
        m,lo,hi=r[k]; y=len(R)-1-i; c='#0072B2' if r[3]=='ADOPTED' else '#888'
        if lo is not None: ax.plot([lo,hi],[y,y],color=c,lw=2.2,solid_capstyle='round')
        ax.plot(m,y,'o',color=c,ms=8,mec='white',mew=1.5); ax.text(m,y+.18,f'{m:+.1f}',ha='center',va='bottom',fontsize=8,color='#222')
    ax.set(title=title,xlim=(-13,11),ylim=(-.9,3.7),xlabel='Δ success vs. previous head (points)')
    ax.spines[['top','right','left']].set_visible(False); ax.tick_params(left=False)
axs[0].set_yticks(range(len(R))); axs[0].set_yticklabels([f'{r[0]}  [{r[3]}]' for r in R][::-1],fontsize=8.5)
[(a.text(4.3,-.75,'adopt ≥ +4',color='#009E73',fontsize=7.5),a.text(-3.3,-.75,'fail < −3',color='#D55E00',fontsize=7.5,ha='right')) for a in axs]
fig.suptitle('Self-imitation stops at round 3: no later round reaches the +4 needed, and 10 cm/s never improves',fontsize=10.5)
plt.tight_layout(w_pad=2.5); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/si_rounds.png',dpi=150); print('ok')
