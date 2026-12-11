# P-MIX (g268, LIBERO-10): one round, quarter dose each of viewpoint / layout / jump. cmp.py, Nov 29 03:40 UTC.
# 30 deg: mix 49 vs d3 15 (+34 [+20,+48]) vs vp 61 (-12 [-25,0]), 100 eps. 8 cm (trend 95/100): mix 57.9 vs d3 45.3 (+12.6 [+3.2,+22.1]) vs lr 57.9 (+0.0 [-12.6,+12.6]).
# 10 cm/s belt: mix 73.5 vs d3 62.5 (+11.0 [+4.5,+18.0]), 200 eps.  30 deg no-close: mix 28 vs vp 11 of 100 (QUEUE 03:29).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
G='#999'; Gr='#009E73'; B='#0072B2'; K='#333'
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),gridspec_kw={'width_ratios':[1.6,1]})
C=['camera 30°','object moved 8 cm\n(trend 95 / 100)','normal 10 cm/s belt']
d3=[15,45.3,62.5]; mix=[49,57.9,73.5]; single=[61,57.9,None]; x=np.arange(3)
a.bar(x-.27,d3,.25,color=G,label='clean round (d3)'); a.bar(x,mix,.25,color=Gr,label='one mixed round')
a.bar([0+.27,1+.27],single[:2],.25,color=B,label='single-fix round')
for xi,v in zip(x-.27,d3): a.text(xi,v+1.5,f'{v:g}',ha='center',fontsize=8.5)
for xi,v in zip(x,mix): a.text(xi,v+1.5,f'{v:g}',ha='center',fontsize=9,weight='bold')
for xi,v in zip([.27,1.27],single[:2]): a.text(xi,v+1.5,f'{v:g}',ha='center',fontsize=8.5)
for xi,s in zip(x,['+34 vs. d3\n−12 vs. single','+12.6 vs. d3\n±0 vs. single','+11.0 vs. d3']): a.text(xi,90,s,ha='center',fontsize=8.5,color=K)
a.set(xticks=x,ylim=(0,104),ylabel='success % (LIBERO-10, sim)',title='(a) One mixed round vs. clean and single-fix rounds'); a.set_xticklabels(C)
a.legend(frameon=False,fontsize=8.5,loc='upper left',bbox_to_anchor=(0,.86))
b.barh([1,0],[28,11],.55,color=[Gr,B])
for y,v in zip([1,0],[28,11]): b.text(v+.5,y,f'{v} / 100',va='center',fontsize=9,weight='bold')
b.set(yticks=[1,0],xlim=(0,40),xlabel='episodes that never close on an object',title='(b) At 30°, the mix loses only in reaching'); b.set_yticklabels(['mixed','viewpoint only'])
b.text(1,-.75,'no-lift 10 / 11, drop 4 / 4, place 9 / 13: equal',fontsize=8.5,color=K)
for z in (a,b): z.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('mix.png',dpi=150); print('ok')
