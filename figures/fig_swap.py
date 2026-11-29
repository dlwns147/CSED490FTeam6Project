# P-SWAP (g265), official LIBERO-PRO Object swap, 10 tasks x 5 init states, simulation, delay 2. Nov 29 00:40 UTC.
# success: swap-DAgger head (t2_obj_dagger3sw) 0/50, clean control d3 1/50; pi0.5 (official, avg over suites, delay 0) 22.5 swap.
# what is lifted (rise > 5 cm): sw target 0, other object 48, none 2; d3 target 1, other 37, none 12. First close on the target: 0/50 in both.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; Rd='#D55E00'; G='#bbb'; K='#333'
fig,a=plt.subplots(figsize=(7.2,3.1))
rows=[('swap-DAgger head',0,48,2),('clean control',1,37,12)]
for i,(lab,t,o,z) in enumerate(rows):
    y=1-i; x=0
    for v,c,l in [(t,Gr,'lifts the target'),(o,Rd,'lifts another object'),(z,G,'lifts nothing')]:
        if v: a.barh(y,v-0.3,left=x+0.15,color=c,height=.55,label=l if i==0 or (l=='lifts the target') else None)
        if v>=4: a.text(x+v/2,y,str(v),ha='center',va='center',color='white',fontsize=10,weight='bold')
        x+=v
a.set(yticks=[1,0],xlim=(0,50),xlabel='episodes of 50 (official LIBERO-PRO Object swap)',title='Official LIBERO-PRO Object swap: both heads lift the wrong object\n(success 0 vs. 2 %; π0.5 ~22 % across suites)')
a.set_yticklabels([r[0] for r in rows])
h,l=a.get_legend_handles_labels(); d=dict(zip(l,h)); a.legend([d[k] for k in ['lifts the target','lifts another object','lifts nothing'] if k in d],[k for k in ['lifts the target','lifts another object','lifts nothing'] if k in d],ncol=3,fontsize=8.5,frameon=False,loc='upper center',bbox_to_anchor=(.5,-.35))
a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/swap.png',dpi=150); print('ok')
