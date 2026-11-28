# Every attempt to raise 10 cm/s success, change vs. the recipe it modified (points, 95% CI). Sources: QUEUE.md / this report
# (g60 co-motion, g72 round 4, g75 grip filter, g85/g87 PPO replications, g82 faster gripper retrained, S1-S6 2026-11-21).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=[('aim ahead / co-motion with true belt velocity (g60)','aim',-2.6,-8.0,2.7),
   ('self-imitation round 4, speed curriculum (g72)','data',-3.5,-9.1,1.8),
   ('self-imitation, rim-grip successes only (g75)','data',-2.1,-7.1,2.9),
   ('PPO with value baseline, replication 1 (g85)','RL',-6.0,-13.9,1.4),
   ('PPO, replication 2 (g87)','RL',0.2,-7.4,7.6),
   ('4× faster gripper + retrained policy (g82)','hardware',-6.3,-11.6,-0.9),
   ('privileged close gate: hold late closes (S2 m1)','timing',-1.1,-6.2,3.9),
   ('privileged close gate: force on-time close (S2 m2)','timing',1.5,-8.0,10.9),
   ('retry reflex after an empty close (S6)','recovery',-1.1,-11.0,8.9)]
C={'aim':'#0072B2','data':'#009E73','RL':'#CC79A7','hardware':'#E69F00','timing':'#D55E00','recovery':'#56B4E9'}
fig,ax=plt.subplots(figsize=(8.6,4.2))
ax.axvspan(4,13,color='#eef7f2'); ax.text(8.5,-.55,'zone needed to adopt (≥ +4 / +5)',ha='center',fontsize=7.5,color='#009E73')
ax.axvline(0,color='#555',lw=.9)
for i,(lab,fam,m,lo,hi) in enumerate(R):
    y=len(R)-1-i; c=C[fam]; ax.plot([lo,hi],[y,y],color=c,lw=2.2,solid_capstyle='round'); ax.plot(m,y,'o',color=c,ms=7,mec='white',mew=1.4)
    ax.text(hi+0.4,y,f'{m:+.1f}',va='center',fontsize=7.5,color='#333')
ax.set_yticks(range(len(R))); ax.set_yticklabels([f'{r[0]}  [{r[1]}]' for r in R][::-1],fontsize=8)
ax.set(xlim=(-15,13),ylim=(-.8,len(R)-.4),xlabel='Δ success at 10 cm/s vs. the recipe it modified (points)')
ax.grid(axis='x',color='#eee'); ax.spines[['top','right','left']].set_visible(False); ax.tick_params(left=False)
fig.suptitle('10 cm/s: nine fixes from six families, none reaches the adopt zone',fontsize=10.5)
plt.tight_layout(); plt.savefig('fix10.png',dpi=150); print('ok')
