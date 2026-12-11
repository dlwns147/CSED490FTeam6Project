# Dec 1 2026 13:30 UTC. 105 LIBERO-Plus tasks per suite (15 per category x 7), init 0. Verified from rt/ jsons:
# board BCall g300 Sp 86.7, g309 Ob 81.0, g311 L10 62.9; sim BCall g297/g301 82.9/79.0/57.1; g256 sim dagger2 52.4/63.8/32.4,
# TurboVLA 57.1/60.0/44.8, pi0.5 90.5/88.6/81.0. (b) Q-Pi33 g304 board TurboVLA-BC 81.0 (median delay 25 steps ~1.25 s), board BCall 86.7 (79 ms rt);
# g327 1-step head timing rt 61.7 ms (success pending, g332).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
K='#333'; G='#999'; Or='#E69F00'; Gr='#009E73'; B='#0072B2'; P='#CC79A7'
S=['Spatial','Object','LIBERO-10']
arms=[('our old head (sim)',[52.4,63.8,32.4],G,None),('TurboVLA 216M (sim)',[57.1,60.0,44.8],Or,None),
      ('new head, sim',[82.9,79.0,57.1],B,None),('new head, on the Pi',[86.7,81.0,62.9],Gr,None),('π0.5 3B teacher (sim)',[90.5,88.6,81.0],P,'//')]
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.6),gridspec_kw={'width_ratios':[1.55,1]})
w=.16; x=np.arange(3)
for i,(n,v,c,h) in enumerate(arms):
    xs=x+(i-2)*w; a.bar(xs,v,w*.9,color=c if not h else 'white',edgecolor=c,hatch=h,lw=1.2,label=n)
    if i==3:
        for xx,vv in zip(xs,v): a.text(xx,vv+1.5,f'{vv:g}',ha='center',fontsize=9,weight='bold',color=Gr)
a.set(xticks=x,ylim=(0,100),ylabel='success % (105 tasks per suite)',title='(a) Hardest public benchmark (LIBERO-Plus): one 12M head per suite')
a.set_xticklabels(S); a.legend(fontsize=8.5,ncol=3,loc='upper center',bbox_to_anchor=(.5,-.09),frameon=False)
pts=[('TurboVLA, same new data\n(216M, Pi CPU)',1250,81.0,Or),('ours, new head\n(12M, Pi NPU+CPU)',79,86.7,Gr)]
for n,t,s,c in pts:
    b.plot(t,s,'o',color=c,ms=11,mec='white',mew=1.5); b.text(t*1.15 if t<500 else t/1.15,s-4,n,fontsize=9,ha='left' if t<500 else 'right')
b.axvline(57.2,color=Gr,ls=':',lw=1.2); b.text(62,58,'1-step head: 57 ms\n(LIBERO-10: 50.5 vs. 59.0,\n−8.6 [−18.1, +1.0];\nnot adopted)',fontsize=8,color=Gr,ha='left')
b.axvline(50,color='#bbb',lw=.8); b.text(47,52,'1 control\nstep',fontsize=7.5,color='#888',ha='right')
b.set(xscale='log',xlim=(25,3000),ylim=(50,100),xlabel='time per decision on the Pi (ms, log)',ylabel='success % on the Pi (Spatial)',title='(b) Same data, same board: 16× faster, not worse')
b.text(300,93,'+5.7 [−2.9, +14.3]',fontsize=9,weight='bold',ha='center')
for z in (a,b): z.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/headline.png',dpi=150); print('ok')
