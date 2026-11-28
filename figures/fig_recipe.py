# Headline recipe: encoder x self-imitation, 3 fine-tuning seeds each (dots), held-out scenes, delay 2, strict lift.
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,GRAY,LGRAY,BLUE,ORANGE,LORANGE='#222','#8a8a8a','#c9c9c9','#0072B2','#E69F00','#F3CC80'
cells=[('tri_v0','still'),('tri_v5','back-and-forth\n5 cm/s'),('rand_v5','random\n5 cm/s'),('rand_v10','random\n10 cm/s')]
def r(ps,c):
    R=[x for p in ps for f in glob.glob(f'/SSD/dl_imp_vla/rt/{p}_{c}_s*_t*.json') for x in json.load(open(f))['rows']]; return 100*np.mean([x['ok'] for x in R])
G=[('ResNet-50 (deployed), before',[['g9/spbase']],LGRAY),('ResNet-50 + self-imitation',[['g10/spsi'],['g23/si_r1_s1','g22/si_r1_s1'],['g23/si_r1_s2']],BLUE),
   ('ResNet-50x4, before',[['g14/rn50x4base']],LORANGE),('ResNet-50x4 + self-imitation',[['g14/rn50x4si'],['g23/si_rn50x4_r1_s1'],['g23/si_rn50x4_r1_s2']],ORANGE)]
fig,ax=plt.subplots(figsize=(10,3.9)); w=.2
for j,(nm,S,col) in enumerate(G):
    for i,(c,lab) in enumerate(cells):
        v=[r(p,c) for p in S]; x=i+(j-1.5)*w; m=np.mean(v)
        ax.bar(x,m,w-.03,color=col,label=nm if i==0 else None)
        if len(v)>1: ax.scatter([x]*len(v),v,s=10,color=INK,zorder=3)
        ax.text(x,max(v)+2,f'{m:.0f}',ha='center',fontsize=7.5,color=INK)
ax.set(xticks=range(4),xticklabels=[l for _,l in cells],ylabel='success (%)',ylim=(0,110),title='Bigger encoder + self-imitation: 60% vs. 55% on moving objects (3 seeds × 100 episodes, p≈0.03)')
ax.legend(frameon=False,fontsize=8,ncol=2,loc='upper right'); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e8e8e8',lw=.6); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/recipe.png',dpi=150); print('ok')
