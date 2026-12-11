# Dec 2 2026 06:50 UTC. Identity line after the history-boundary fix (E-0009 / E-0010), sim, Object.
# (a) C_plan layout 0 / 1 (P-REACH): early expert-only legacy E-0003 0.52/0.44 -> fixed E-0009 seed0 0.86/0.84;
#     P-MIX legacy (g356) 0.34/0.10 -> fixed E-0010 0.85/0.81; rho1 fixed (E-0010) 0.07/0.00. Expert 1.00/0.96.
# (b) crossed episodes, share of steps heading toward the named object per 8-step window (gate2_trajectories.txt):
#     E-0010 results + E-0005 (P-PHASE) results.
# (c) closed loop C (both names lifted right) vs nominal-A success: E-0010 gate2_p_mix.txt, E-0005 gate2_p_mix.txt, QUEUE 02:27 (P-MIX legacy, no CI logged).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#999'; B='#0072B2'; O='#E69F00'; R='#c0392b'
fig,(a,b,c)=plt.subplots(1,3,figsize=(14.2,4.1),gridspec_kw={'width_ratios':[1.15,1.1,1]})
# (a)
rec=['expert data only,\ndecision frames\nweighted','mixed with\nnormal data\n(P-MIX)']
leg=[(0.52,0.44),(0.34,0.10)]; fix=[(0.86,0.84),(0.85,0.81)]
x=np.arange(2); w=.34
for k,(vals,col,l) in enumerate([(leg,G,'before fix (bugged history)'),(fix,Gr,'after history fix')]):
    m=[np.mean(v)*100 for v in vals]; a.bar(x+(k-.5)*w,m,w,color=col,label=l)
    for i,v in enumerate(vals):
        a.plot([x[i]+(k-.5)*w]*2,[v[0]*100,v[1]*100],color='#333',lw=1); a.text(x[i]+(k-.5)*w,max(v)*100+2,f'{m[i]:.0f}',ha='center',fontsize=8.5)
a.bar([2],[3.5],w,color='#ddd',edgecolor='#999'); a.text(2,6,'4',ha='center',fontsize=8.5)
a.axhline(98,color=B,ls=':',lw=1); a.text(-.5,99.5,'privileged expert 98',fontsize=7.5,color=B)
a.axhline(60,color=R,ls='--',lw=1); a.text(2.45,62,'pass bar 60',fontsize=7.5,color=R,ha='right')
a.set(xticks=[0,1,2],ylim=(0,108),ylabel='% frames where the plan follows the name\n(bar = mean of 2 layouts, line = range)',
      title='(a) After a data-bug fix the plan follows\nthe name ~85% (passes the plan gate)')
a.set_xticklabels(rec+['control:\nname always on\nusual spot (ρ = 1)'],fontsize=7.8); a.legend(fontsize=7.4,frameon=True,framealpha=1,edgecolor='#ddd',loc='center right',bbox_to_anchor=(1.0,.30)).set_zorder(5); a.spines[['top','right']].set_visible(False)
# (b)
win=np.arange(6)*8+4
series=[('deployed head',[0.16,0.15,0.10,0.19,0.33,0.26],G,'-','o'),
        ('control (ρ = 1), fixed',[0.14,0.10,0.11,0.22,0.32,0.21],'#555','--','s'),
        ('P-MIX, fixed',[0.82,0.56,0.50,0.39,0.24,0.15],Gr,'-','D'),
        ('P-PHASE (no normal data\nbefore the grasp)',[0.50,0.46,0.55,0.37,0.31,0.24],O,'-','^')]
for l,v,col,ls,mk in series: b.plot(win,np.array(v)*100,color=col,ls=ls,marker=mk,ms=5,lw=2,label=l)
b.axhline(50,color='#bbb',lw=.8,ls=':'); b.text(46,51.5,'50/50',fontsize=7,color='#888',ha='right')
b.set(xticks=win,xlabel='control steps since start (8-step windows)',ylim=(0,100),ylabel='% of steps moving toward the NAMED object',
      title='(b) Swapped-name episodes: the right first move,\nthen re-plans drift back to the usual spot')
b.set_xticklabels([f'{i*8}-{i*8+8}' for i in range(6)],fontsize=7.5); b.legend(fontsize=7.3,frameon=False,loc='upper right'); b.spines[['top','right']].set_visible(False)
# (c)
pts=[('deployed head',100,5,(0,0),(0,10),G,'o'),('P-MIX, before fix',100,7,None,None,'#bbb','D'),
     ('P-PHASE',38,4,(22,24),(4,5),O,'^'),('P-MIX, fixed',74,21,(16,16),(11,14),Gr,'D')]
c.add_patch(plt.Rectangle((95,60),10,45,color=Gr,alpha=.12)); c.text(100,82,'target',ha='center',fontsize=8,color=Gr,rotation=90)
for l,xv,yv,xe,ye,col,mk in pts:
    c.errorbar([xv],[yv],xerr=None if xe is None else [[xe[0]],[xe[1]]],yerr=None if ye is None else [[ye[0]],[ye[1]]],fmt=mk,color=col,ms=8,capsize=3,mec='k' if col=='#bbb' else col)
c.text(98,-4,'deployed head 5\nP-MIX before fix 7',fontsize=8,ha='right',va='top')
c.text(41,8,'P-PHASE',fontsize=8,ha='left')
c.text(71,38,'P-MIX, fixed',fontsize=8,ha='right')
c.set(xlim=(10,108),ylim=(-16,100),xlabel='normal-task success, % (skill kept?)',ylabel='% pairs: robot lifts the named object\nfor BOTH names',
      title='(c) Closed loop: the first real switch gain\n(+19 [+10, +29] vs. control), at a skill cost')
c.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('name_fix.png',dpi=150); print('ok')
