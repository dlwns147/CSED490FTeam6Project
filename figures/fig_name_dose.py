# Dec 2 2026 03:50 UTC. Identity training line (Object, sim). C_plan = P-REACH plan-follows-name rate on g345 panel (layout 0 / 1), seed 0.
# plain expert-only: P-NCON g352 sampler UNP 0.04/0.11, P-CONF-2 rho1 0.09/0.00; early expert-only: P-DOSE 0.52/0.44 vs 0.05/0.00; P-MIX 0.34/0.10 vs 0.09/0.00; P-PHASE (g361) 0.37/0.46 vs 0.10/0.00.
# closed loop C (P-XINST first lift, both names right): P-MIX 0.07 vs 0.05, P-PHASE 0.04 vs 0.02 (g361, my p_mix.py run 03:50), BCall 0.05; nominal-A success: CONF-2 rho0 0.16, P-MIX 1.00, P-PHASE 0.38, BCall 1.00.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
rec=['expert only,\nplain','expert only,\ndecision frames\nweighted','mixed with\nnormal data\n(P-MIX)','expert before grasp,\nnormal after\n(P-PHASE)']
r0=[(0.04,0.11),(0.52,0.44),(0.34,0.10),(0.37,0.46)]; r1=[(0.09,0.00),(0.05,0.00),(0.09,0.00),(0.10,0.00)]
cl=[None,None,0.07,0.04]; nom=[0.16,None,1.00,0.38]
Gr='#009E73'; G='#999'
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,3.9),gridspec_kw={'width_ratios':[1.5,1]})
x=np.arange(4); w=.34
for k,(vals,c,l) in enumerate([(r1,G,'name always on the usual spot (ρ = 1)'),(r0,Gr,'name and spot decorrelated (ρ = 0)')]):
    m=[np.mean(v)*100 for v in vals]; a.bar(x+(k-.5)*w,m,w,color=c,label=l)
    for i,v in enumerate(vals): a.plot([x[i]+(k-.5)*w]*2,[v[0]*100,v[1]*100],color='#333',lw=1); a.text(x[i]+(k-.5)*w,max(v)*100+2,f'{m[i]:.0f}',ha='center',fontsize=8)
a.axhline(98,color='#0072B2',ls=':',lw=1); a.text(-.55,99.5,'privileged expert 98',fontsize=7.5,color='#0072B2')
a.axhline(60,color='#c0392b',ls='--',lw=1); a.text(-.55,62,'pass bar 60',fontsize=7.5,color='#c0392b')
a.set(xticks=x,ylim=(0,105),ylabel='% frames: the plan follows the name\n(bar = mean, line = the two layouts)',title='(a) Before acting: the plan follows the name only with\nboth decorrelated data AND weight on decision frames')
a.set_xticklabels(rec,fontsize=7.8); a.legend(fontsize=7.6,frameon=False,loc='upper right',bbox_to_anchor=(1,.93)); a.spines[['top','right']].set_visible(False)
lab=['deployed head','P-MIX (ρ = 0)','P-PHASE (ρ = 0)']; sw=[5,7,4]; nm=[100,100,38]; xx=np.arange(3)
b.bar(xx-.18,sw,.36,color=Gr,label='lifts the named object for both names (%)'); b.bar(xx+.18,nm,.36,color=G,label='normal task success (%)')
for i in xx: b.text(i-.18,sw[i]+2,str(sw[i]),ha='center',fontsize=8); b.text(i+.18,nm[i]+2,str(nm[i]),ha='center',fontsize=8)
b.set(xticks=xx,ylim=(0,135),title='(b) …but in closed loop the robot still\nends at the usual spot (200 episodes each)')
b.set_xticklabels(lab,fontsize=8); b.legend(fontsize=7.6,frameon=False,loc='upper center',ncol=1); b.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('name_dose.png',dpi=150); print('ok')
