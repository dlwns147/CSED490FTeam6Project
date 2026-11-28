# P-V2 (g223): action-level (token) DAgger vs. velocity-field (logit-level, FastOPD-style) distillation at equal teacher states, Spatial 10 cm/s, n = 200 per arm, no exclusion.
# (a) rules, cmp.py verified 21:40 UTC. (b) failure phases, % of all episodes (QUEUE 21:11 / 21:17). (c) P-L0 clue: hand x relative to the bowl over the last 10 steps before the first close,
#     moving valid episodes (QUEUE 21:31): student fails close before finishing the x approach. Made 2026-11-26 21:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; P='#CC79A7'; B='#0072B2'; O='#E69F00'
fig,(a,b,c)=plt.subplots(1,3,figsize=(15,4.3),gridspec_kw={'width_ratios':[1.1,1,1]})
R=[('velocity only − token only (rule a)',0.5,-5.0,6.0),('token + velocity − token only (rule b)',4.0,-2.5,11.0)]
for i,(n,m,lo,hi) in enumerate(R[::-1]):
    a.plot([lo,hi],[i,i],color=G,lw=2.5); a.plot(m,i,'o',color='#333',ms=9,mec='white'); a.text(m,i+.15,f'{m:+.1f} [{lo:+.1f}, {hi:+.1f}]',ha='center',fontsize=9)
a.axvline(0,color='#333',lw=.8); a.set_yticks([0,1]); a.set_yticklabels([r[0] for r in R[::-1]],fontsize=8.5); a.set_ylim(-.5,1.6)
a.set(xlim=(-8,14),xlabel='success difference (points)',title='(a) Velocity-level distillation:\nno gain (both rules NO-GO)')
arms=['token\n58.5%','velocity\n59.0%','both\n62.5%']; nc=[25.5,22.5,25.5]; dr=[15.0,11.5,9.5]
x=np.arange(3)
b.bar(x,nc,.6,color=O,label='never closes on the bowl'); b.bar(x,dr,.6,bottom=nc,color=B,label='drops after the close')
for xi,u,d in zip(x,nc,dr): b.text(xi,u/2,f'{u:.1f}',ha='center',color='white',weight='bold',fontsize=9); b.text(xi,u+d/2,f'{d:.1f}',ha='center',color='white',weight='bold',fontsize=9)
b.set(xticks=x,ylim=(0,48),ylabel='% of all episodes',title='(b) Failures move between phases;\nmisses stay ~25%')
b.set_xticklabels(arms); b.legend(fontsize=8,frameon=False,loc='upper right')
L=[('student\nsuccess',-2.51,Gr),('student\nfailure',-1.74,Gr),('π0.5\nsuccess',-2.91,P),('π0.5\nfailure',-3.05,P)]
for i,(n,v,col) in enumerate(L):
    c.bar(i,v,.6,color=col,alpha=1 if 'success' in n else .45,hatch=None if 'success' in n else '//',edgecolor='white')
    c.text(i,v-.15,f'{v:.2f}',ha='center',va='top',fontsize=9)
c.set(xticks=range(4),ylim=(-3.8,0),ylabel='hand x travel rel. bowl,\nlast 10 steps (cm)',title='(c) Student failures close ~0.8 cm\nshort of their x approach')
c.set_xticklabels([l[0] for l in L],fontsize=8.5)
for ax in (a,b,c): ax.spines[['top','right']].set_visible(False)
a.grid(color='#eee',axis='x'); b.grid(color='#eee',axis='y'); c.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/pv2_velocity.png',dpi=150); print('ok')
