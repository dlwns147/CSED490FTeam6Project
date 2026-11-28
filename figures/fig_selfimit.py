# Self-imitation round 1: (a) how success falls with belt speed (base policy, training scenes), (b) before vs. after on held-out scenes.
import json,glob,collections,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,GRAY,BLUE,LBLUE='#222','#666','#9a9a9a','#0072B2','#56B4E9'
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return p,p-(c-h),(c+h)-p
def cell(d,pat):
    k=n=0
    for f in glob.glob(f'/SSD/dl_imp_vla/rt/{d}/{pat}.json'):
        for r in json.load(open(f))['rows']: k+=r['ok']; n+=1
    return k,n
fig,(a1,a2)=plt.subplots(1,2,figsize=(13,4.2),gridspec_kw=dict(width_ratios=[1,2.1]))
c=collections.defaultdict(lambda:[0,0])
for f in glob.glob('/SSD/dl_imp_vla/si/r1/*.json'):
    for r in json.load(open(f))['rows']: c[r['v']][0]+=r['ok']; c[r['v']][1]+=1
v=sorted(c); P=[wil(*c[x]) for x in v]
a1.errorbar(v,[p[0]*100 for p in P],yerr=np.array([[p[1],p[2]] for p in P]).T*100,color=GRAY,lw=2,marker='o',ms=7,capsize=3)
for x,p in zip(v,P): a1.text(x+.35,p[0]*100+2,f'{p[0]*100:.0f}%',ha='left',fontsize=8.5,color=INK)
a1.set(xlabel='belt speed (cm/s)',ylabel='success (%)',ylim=(0,100),xticks=v,xlim=(-.8,11.8),title='Before: success falls with belt speed\n(random belt, training scenes, n=110-130)')
conds=[('still','v0'),('back-and-forth\n5 cm/s','tri_v5'),('random\n5 cm/s','rand_v5'),('random\n10 cm/s','rand_v10')]
base={'v0':'spbase_tri_v0_*','tri_v5':'spbase_tri_v5_*','rand_v5':'spbase_rand_v5_*','rand_v10':'spbase_rand_v10_*'}
K=lambda k:k.replace("v0","tri_v0")
pol=[('before','g9',lambda k:base[k],GRAY),('control: all 600 episodes','g10',lambda k:f'spsiall_{K(k)}_*',LBLUE),
     ('still-object successes only','g12',lambda k:f'spsistill_{K(k)}_*','#CC79A7'),('moving-object successes only','g12',lambda k:f'spsimov_{K(k)}_*','#009E73'),
     ('all successes','g10',lambda k:f'spsi_{K(k)}_*',BLUE),('all successes, advantage-weighted','g12',lambda k:f'spsiadv_{K(k)}_*','#E69F00')]
w=.135
for j,(nm,d,pat,col) in enumerate(pol):
    for i,(lab,k) in enumerate(conds):
        kk,n=cell(d,pat(k))
        if n==0: continue
        p,lo,hi=wil(kk,n); x=i+(j-2.5)*w
        a2.bar(x,p*100,w-.03,color=col,label=nm if i==0 else None); a2.errorbar(x,p*100,yerr=[[lo*100],[hi*100]],color=INK,lw=.8,capsize=2)
        a2.text(x,p*100+hi*100+1.5,f'{p*100:.0f}',ha='center',fontsize=6.5,color=INK)
a2.set(xticks=range(4),xticklabels=[c[0] for c in conds],ylim=(0,125),ylabel='success (%)',title='Held-out scenes, delay 2, strict lift (n=100 per bar, 95% CI)')
a2.legend(frameon=False,fontsize=8,loc='upper right',ncol=2)
for a in (a1,a2): a.spines[['top','right']].set_visible(False); a.grid(axis='y',color='#e5e5e5',lw=.6); a.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/selfimit_r1.png',dpi=150); print('ok')
