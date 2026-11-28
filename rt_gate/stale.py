# Does success depend on latency only through how far the object moved since the observation?
# For each cell: action ages a ~ uniform over [d, d+P) control steps (P = replanning period),
# error = mean |x(t) - x(t-a)| of the belt's triangle wave (amplitude 5 cm), averaged over phase and age.
import json,glob,sys,collections,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/SSD/dl_imp_vla/rt'; DT=0.05; H={'sp':16,'global':16,'smolvla':50}
def tri(t,v,A=5.0):
    if v==0: return 0*t
    T=4*A/v; u=(t%T)/T; return A*np.where(u<.5,4*u-1,3-4*u)
def err(v,ages):
    ph=np.linspace(0,40,4001); return float(np.mean([np.abs(tri(ph,v)-tri(ph-a*DT,v)).mean() for a in ages]))
G=collections.defaultdict(list)
for f in glob.glob(R+'/*/*.json'):
    j=json.load(open(f)); a=j['args']
    if a.get('ckpt') or a['v'] not in (0,2,5,10): continue
    k=(a['policy']+('npu' if a.get('npu') else ''),a['E'],a['d'],a['mode'],a['v'],a.get('nfe',8),a.get('rel',.005)); G[k]+=[r['ok'] for r in j['rows']]
rows=[]
for k,o in G.items():
    pol,E,d,mode,v,nfe,rel=k; h=H[pol.replace('npu','')]
    P=E if mode=='sync' else max(min(E,h-d),d)
    rows.append((k,len(o),np.mean(o),err(v,range(d,d+P)),d+P/2))
rows.sort(key=lambda r:(r[0][6],r[0][0],r[3]))
print(f"{'cell':44}{'n':>4}{'succ':>6}{'age':>6}{'err_cm':>7}")
for k,n,p,e,age in rows: print(f"{str(k):44}{n:>4}{p:>6.2f}{age:>6.1f}{e:>7.2f}")
C={'sp':'#0072B2','spnpu':'#56B4E9','smolvla':'#E69F00','global':'#009E73'}
fig,ax=plt.subplots(1,2,figsize=(11,4.2),sharey=True)
for i,rel in enumerate((.005,.03)):
    for k,n,p,e,age in rows:
        if k[6]!=rel or n<20: continue
        se=(p*(1-p)/n)**.5; m='o' if k[3]=='async' else 's'
        ax[i].errorbar(e,p,yerr=1.96*se,fmt=m,color=C[k[0]],ms=6,alpha=.85,capsize=2,mfc=C[k[0]] if k[3]=='async' else 'white')
        if k[4]>0 and (k[2]>=20 or k[0]=='spnpu'): ax[i].annotate(f"d{k[2]}",(e,p),xytext=(4,3),textcoords='offset points',fontsize=7,color='#444')
    ax[i].set_title(['Lax release (5 mm lift stops the belt)','Strict release (3 cm lift)'][i],fontsize=10)
    ax[i].set_xlabel('Mean object displacement since the observation (cm)'); ax[i].grid(alpha=.25)
ax[0].set_ylabel('Success rate (95% CI)')
for p,c in C.items(): ax[1].plot([],[],'o',color=c,label={'sp':'Spatial policy (PyTorch)','spnpu':'Spatial policy (real Hailo-8L)','smolvla':'SmolVLA','global':'Global-feature policy'}[p])
ax[1].plot([],[],'o',color='gray',label='async (filled)'); ax[1].plot([],[],'s',color='gray',mfc='white',label='sync (open)')
ax[1].legend(fontsize=8,loc='upper right'); plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/rt_gate/fig/stale.png',dpi=130)
