# (a) LIBERO-Object, release belt 10 cm/s and still bowls, async d2, E8 for our heads, no exclusion, n = 200, belt seeds 5000-8000.
#     demo_obj g150a, pi0.5 g150b (native E5), DAgger 2 rounds g162 (seed 0); training seeds 1-2 g163 (10 cm/s only, open markers).
# (b) Real Pi 5 + Hailo-8L (g156, one serial board client) vs. the same head in simulation on matched clusters.
#     demo 20/20 jobs vs g147; dagger2 E8 19/20 vs g141; dagger2 E5 19/21 (board only; no sim run of dagger2 at E5).
#     Final g156 (20/20 each) and g167 Object demo (20/20); new-collection head g164 (diamond). Made 2026-11-24 00:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
P='#CC79A7'; Gr='#009E73'; G='#888'; D='#005A3C'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(14,4.8),gridspec_kw={'width_ratios':[1.2,1]})
pol=[('demo-only head',61.5,92.0,G,[62.5,68.5]),('DAgger 2 rounds\n(π0.5 labels)',85.0,99.0,Gr,[81.5,83.0,86.0]),('π0.5 (3.6B, teacher)',80.0,94.5,P,[])]
w=.36
for i,(n,mv,st,c,sd) in enumerate(pol):
    for dx,v,al,lab in [(-w/2,mv,1,'bowl moving 10 cm/s (training seed 0)'),(w/2,st,.4,'still bowl')]:
        a.bar(i+dx,v,w-.04,color=c,alpha=al,label=lab if i==0 else None)
        lo,hi=wil(v,200); a.plot([i+dx]*2,[v-lo,v+hi],color='#333',lw=1)
        a.text(i+dx,max([v+hi]+([x+1.5 for x in sd] if dx<0 else []))+1,f'{v:.1f}',ha='center',fontsize=8.5)
    for j,s in enumerate(sd): a.plot(i-w/2+(j-.5)*.12 if j<2 else i-w/2,s,'o' if j<2 else 'D',mfc='white',mec='#222',ms=6,label=('training seeds 1, 2' if j==0 else 'new collection (g164)') if (i in (0,1) and (j==0 and i==0 or j==2)) else None)
a.set_xlabel('DAgger − demo: seed 0 +23.5, mean of 3 training seeds +19.0 [+13.7, +24.5] ; new collection +24.5 [+19.0, +30.5] (3 rules ✓)\nDAgger − π0.5 (seed 0): moving +5.0 [−0.5, +10.5], still +4.5 [+1.5, +8.0]',fontsize=8.5)
a.set(xticks=range(3),ylim=(30,112),ylabel='success % (no exclusion)',title='(a) LIBERO-Object: the 12M student reaches its teacher, over 3 seeds')
a.set_xticklabels([p[0] for p in pol],fontsize=8.5); a.legend(fontsize=7.5,frameon=False,loc='upper left',ncol=2)
grp=[('Spatial demo-only\nE8',53.0,52.0,100),('Spatial DAgger r2\nE8',64.0,58.0,100),('Spatial DAgger r2\nE5',None,65.0,100),('Object demo-only\nE8',60.0,63.0,100),('Object DAgger r2\nE8',88.0,83.0,100)]
for i,(n,sim,pi,nn) in enumerate(grp):
    if sim is not None:
        b.bar(i-w/2,sim,w-.04,color='#bbb',label='simulation (same cells)' if i==0 else None); lo,hi=wil(sim,nn); b.plot([i-w/2]*2,[sim-lo,sim+hi],color='#333',lw=1); b.text(i-w/2,sim+hi+1,f'{sim:.1f}',ha='center',fontsize=8.5)
    x=i+(w/2 if sim is not None else 0)
    b.bar(x,pi,w-.04,color=D if i==2 else Gr,label='real Pi 5 + Hailo-8L' if i==0 else None); lo,hi=wil(pi,nn); b.plot([x]*2,[pi-lo,pi+hi],color='#333',lw=1); b.text(x,pi+hi+1,f'{pi:.1f}',ha='center',fontsize=8.5)
b.text(0,101,'board − sim\n−1.0 [−9, +8]',ha='center',fontsize=8)
b.text(1,101,'board − sim\n−6.0 [−13, 0]',ha='center',fontsize=8,weight='bold')
b.text(2,101,'vs. demo on board\n+13.0 [+5, +21]',ha='center',fontsize=8,weight='bold')
b.text(3,101,'board − sim\n+3.0 [−8, +14]',ha='center',fontsize=8)
b.text(4,101,'board − sim\n−5.0 [−11, +1]',ha='center',fontsize=8,weight='bold')
b.set(xticks=range(5),ylim=(20,110),ylabel='success % at 10 cm/s (no exclusion)',title='(b) Real Pi 5 + Hailo-8L vs. simulation (n = 100 per bar)')
b.set_xticklabels([g[0] for g in grp],fontsize=8); b.legend(fontsize=7.5,frameon=False,loc='upper center',bbox_to_anchor=(.5,.9),ncol=2)
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/object_board.png',dpi=150); print('ok')
