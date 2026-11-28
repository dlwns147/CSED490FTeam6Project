# Headline figure: success at 5 cm/s vs inference latency, lax vs strict belt release.
import json,glob,collections,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
G=collections.defaultdict(list)
for f in glob.glob('/SSD/dl_imp_vla/rt/*/*.json'):
    a=json.load(open(f)); r=a['rows']; a=a['args']
    if a.get('ckpt') or a['v']!=5: continue
    pol=a['policy']+('npu' if a.get('npu') else ''); G[(pol,a['d'],a['mode'],a.get('rel',.005),a.get('nfe',8))]+=[x['ok'] for x in r]
S={'sp':('Spatial policy, PyTorch','#0072B2','o'),'spnpu':('Spatial policy, real Hailo-8L','#56B4E9','D'),'smolvla':('SmolVLA','#E69F00','s'),'global':('Global-feature policy','#009E73','^')}
fig,ax=plt.subplots(1,2,figsize=(11,4.3),sharey=True)
for i,rel in enumerate((.005,.03)):
    for pol,(lab,c,m) in S.items():
        best={}
        for (p,d,mode,r,nfe),o in G.items():
            if p!=pol or r!=rel or len(o)<20: continue
            if d not in best or np.mean(o)>np.mean(best[d]): best[d]=o
        if not best: continue
        ds=sorted(best); x=[max(d*.05,.03) for d in ds]; y=[np.mean(best[d]) for d in ds]; e=[1.96*(np.mean(best[d])*(1-np.mean(best[d]))/len(best[d]))**.5 for d in ds]
        ax[i].errorbar(x,y,yerr=e,color=c,marker=m,ms=6,capsize=2,lw=1.5,label=lab)
        for d,xx,yy,o in zip(ds,x,y,[best[d] for d in ds]): ax[i].annotate(f"n={len(o)}",(xx,yy),xytext=(4,-11),textcoords='offset points',fontsize=6.5,color='#666')
    ax[i].axvspan(0.06,0.075,color='#56B4E9',alpha=.18); ax[i].axvline(30.3,color='#E69F00',ls=':',lw=1)
    ax[i].text(0.08,0.92,'Pi: 60-74 ms',fontsize=7.5,color='#1f5f80',transform=ax[i].get_xaxis_transform()); ax[i].text(24,0.92,'Pi: 30.3 s',fontsize=7.5,color='#8a5a00',ha='right',transform=ax[i].get_xaxis_transform())
    ax[i].set_xscale('log'); ax[i].set_xticks([.03,.1,.45,1,5,30.3]); ax[i].set_xticklabels(['0','0.1','0.45','1','5','30'])
    ax[i].set_xlabel('Inference latency (s), object moving at 5 cm/s'); ax[i].grid(alpha=.25); ax[i].set_ylim(0,.8)
    ax[i].set_title(['Lax: a 5 mm lift stops the belt','Strict: the object must rise 3 cm'][i],fontsize=10)
ax[0].set_ylabel('Success rate (95% CI)'); ax[0].legend(fontsize=8,loc='lower left')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/rt_gate/fig/latency_v5.png',dpi=140)
