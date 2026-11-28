# Resolution-only interface test (g196) and the encoder side finding. Spatial demo-only heads (same head, recipe, data), release belt, async d2, E8,
# belt seeds 5000-8000 (the reused test seeds; launch note says "fresh"), n = 200 per bar, no exclusion, Wilson bars; differences by paired cluster bootstrap (cmp.py).
# Deployed: distilled noise-trained x4dn3 (g132). Teacher rn50x4 at 224 px 7x7 and 448 px 14x14 (g196). l3 14x14 (g194, moving only).
# Made 2026-11-25 12:45 UTC; all numbers verified with cmp.py.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; B='#0072B2'; L='#9ecae1'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,ax=plt.subplots(figsize=(10.5,4.9))
arms=[('deployed Pi encoder\n(distilled, noise-trained)\n7 × 7',54.0,92.0,Gr),('its teacher rn50x4\n224 px, 7 × 7',36.0,68.0,B),('its teacher rn50x4\n448 px, 14 × 14',38.5,62.0,B),('rn50 layer 3\n14 × 14',29.5,None,G)]
x=np.arange(len(arms)); w=.38
for i,(n,mv,st,c) in enumerate(arms):
    for dx,v,alpha,hatch in [(-w/2,mv,1,None),(w/2,st,.45,None)]:
        if v is None: ax.text(i+dx,3,'not run',ha='center',fontsize=8,color='#666'); continue
        ax.bar(i+dx,v,w-.04,color=c,alpha=alpha); lo,hi=wil(v); ax.plot([i+dx]*2,[v-lo,v+hi],color='#333',lw=1); ax.text(i+dx,v+hi+1,f'{v:.1f}',ha='center',fontsize=8.5)
ax.bar(0,0,color='#555',label='10 cm/s'); ax.bar(0,0,color='#555',alpha=.45,label='still')
def br(x0,x1,y,t,c='#222'):
    ax.plot([x0,x0,x1,x1],[y-1.5,y,y,y-1.5],color=c,lw=1); ax.text((x0+x1)/2,y+1,t,ha='center',fontsize=8.5,weight='bold',color=c)
br(1-w/2,2-w/2,79,'resolution only (S1): +2.5 [−5.0, +10.0]\nrule: not supported')
br(0-w/2,1-w/2,103,'same head, teacher encoder at test: −18.0 [−26.0, −10.5]')
ax.set(xticks=x,ylim=(0,116),xlim=(-.6,3.65),ylabel='Spatial success %, demo-only head (no exclusion)',title='Doubling the grid adds nothing; the distilled Pi encoder beats its own teacher by 18')
ax.set_xticklabels([a[0] for a in arms],fontsize=8.5)
ax.legend(fontsize=8,frameon=False,loc='upper right')
ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y'); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/interface_resolution.png',dpi=150); print('ok')
