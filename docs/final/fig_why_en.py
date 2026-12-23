# Deck: proposal Fig A (docs/proposal/fig_why.py) with current numbers: 12M head, 47 ms per decision, SmolVLA 30.3 s.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Ellipse, FancyBboxPatch
Gr='#009E73'; G='#777'; P='#CC79A7'; O='#E69F00'
fig,(a,b)=plt.subplots(1,2,figsize=(10.5,2.6),gridspec_kw={'width_ratios':[1.5,1]})
a.add_patch(FancyBboxPatch((-1.5,-0.6),17,1.2,boxstyle='round,pad=0,rounding_size=.5',fc='#ddd',ec='none'))
for x in np.arange(-1,16,1.2): a.plot([x,x+.5],[0,0],color='#bbb',lw=1)
a.annotate('',xy=(15.3,-1.1),xytext=(11.5,-1.1),arrowprops=dict(arrowstyle='->',color='#555')); a.text(13.4,-1.6,'belt 10 cm/s',ha='center',fontsize=8,color='#555')
def bowl(x,c,al=1): a.add_patch(Ellipse((x,0.55),2.0,0.9,fc=c,ec='#333',alpha=al,lw=1))
bowl(0,'#555'); a.text(0,1.4,'start',ha='center',fontsize=9)
bowl(0.47,Gr,.85); a.text(1.2,-1.4,'ours, 47 ms: 0.5 cm ✓',ha='left',fontsize=9,color=Gr,weight='bold'); a.plot([0.47,1.2],[0.1,-0.7],color=Gr,lw=.8)
bowl(11.8,G,.85); a.text(11.8,1.4,'TurboVLA, 1.2 s: 12 cm ✗',ha='center',fontsize=9,color='#333',weight='bold')
a.set(xlim=(-2,16.5),ylim=(-2.1,2.4)); a.axis('off'); a.set_title('(a) How far the bowl moves while the model thinks',fontsize=13,weight='bold')
L=[('π0.5 3.6B',None,P),('SmolVLA 450M',30300,'#BBB'),('TurboVLA 216M',1180,G),('ours 21.5M',47,Gr)]
for i,(n,v,c) in enumerate(L[::-1]):
    if v: b.barh(i,v,color=c,height=.6); b.text(max(v*1.15,62),i,f'{v/1000:.1f} s' if v>=1000 else f'{v:g} ms',va='center',fontsize=8)
    else: b.text(12,i,'does not fit on the Pi',va='center',fontsize=8,color=P)
b.axvline(50,color='#333',ls=':',lw=1); b.text(55,-.65,'50 ms control step',fontsize=7)
b.set(xscale='log',xlim=(10,2e5),ylim=(-.8,3.5),yticks=range(4),xlabel='log scale')
b.set_yticklabels([l[0] for l in L[::-1]],fontsize=8.5); b.set_title('(b) Time per decision on the Pi',fontsize=13,weight='bold')
b.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('fig/en_why.png',dpi=200,bbox_inches='tight'); print('ok')
