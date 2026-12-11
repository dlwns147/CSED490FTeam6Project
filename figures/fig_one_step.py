# Dec 1 2026 21:50 UTC. Q-1STEP-PI stage 1 (g332, real Pi, BCall LIBERO-10 head, 105 LIBERO-Plus LIBERO-10 tasks, NFE1 vs NFE4 paired). QUEUE 21:11. pi_ms rows = [encode-now, encode-prev, head, round trip] ms per decision.
import json,glob,re,os,numpy as np,collections
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/SSD/dl_imp_vla/rt/g332/'; t={'n1':[],'n4':[]}; d=collections.defaultdict(dict)
for f in glob.glob(R+'*.json'):
    m=re.match(r'(n\d)_(\w+?)_sc5000_t(\d+)\.json',os.path.basename(f))
    if not m: continue
    j=json.load(open(f)); d[(m[2],m[3])][m[1]]=j['rate']
    t[m[1]]+= [r[0]+r[2] for r in j['pi_ms']]
a,b=np.array([(v['n1'],v['n4']) for v in d.values() if len(v)==2]).T; diff=(a-b)*100
rng=np.random.default_rng(20261201); bs=[diff[rng.integers(0,len(diff),len(diff))].mean() for _ in range(20000)]; lo,hi=np.percentile(bs,[2.5,97.5])
Gr='#009E73'; B='#0072B2'
fig,(x,y)=plt.subplots(1,2,figsize=(10.6,3.6),gridspec_kw={'width_ratios':[1.35,1]})
bins=np.arange(20,75,1)
for k,c,l in [('n4',B,'4-step head (deployed)'),('n1',Gr,'1-step head')]:
    v=np.array(t[k]); x.hist(v,bins,color=c,alpha=.75,label=f'{l}: median {np.median(v):.0f} ms, {100*(v>50).mean():.1f}% over 50 ms')
x.axvline(50,color='#c0392b',lw=1.2,ls='--'); x.text(51.5,x.get_ylim()[1]*.55,'next control tick (50 ms):\nlater = action 2 steps old',fontsize=7.8,color='#c0392b')
x.set(xlabel='encode + head time per decision on the Pi (ms)',ylabel='decisions',title='(a) The 1-step head always makes the next tick')
x.legend(fontsize=7.8,frameon=False,loc='upper left'); x.spines[['top','right']].set_visible(False)
y.axvspan(0,1,color=Gr,alpha=.25); y.text(.5,1.33,'predicted\n0 to +1',ha='center',fontsize=8,color='#1b6e50')
y.axvline(-5,color='#c0392b',ls='--',lw=1); y.text(-5.3,1.33,'pre-set\nmargin −5',ha='right',fontsize=8,color='#c0392b')
y.axvline(0,color='#999',lw=.8)
y.errorbar([diff.mean()],[1],xerr=[[diff.mean()-lo],[hi-diff.mean()]],fmt='o',color='#333',capsize=4,ms=7)
y.text(diff.mean(),.72,f'observed {diff.mean():+.1f} [{lo:+.1f}, {hi:+.1f}]\n{a.mean()*100:.1f} vs. {b.mean()*100:.1f}% (105 tasks)\nwins: 1-step {(a>b).sum()}, 4-step {(b>a).sum()}',ha='center',va='top',fontsize=8.3)
y.set(xlim=(-22,6),ylim=(.2,1.7),yticks=[],xlabel='success, 1-step − 4-step (points)',title='(b) …but succeeds less (inconclusive by rule)')
y.spines[['top','right','left']].set_visible(False)
plt.tight_layout(); plt.savefig('one_step.png',dpi=150); print(len(diff),diff.mean(),lo,hi)
