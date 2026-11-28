# (a) Q-Pi10 (g232) board, still bowls, camera 30 deg: dagger2 79 vs. random-camera head (pv) 94, +15.0 [+2.0, +27.0]; sim dagger2 60 (g228), sim pv 92 (g229). cmp.py verified 15:40 UTC.
# Updated 2026-11-27 21:45 UTC: + g241 real HEF 62, g244 dd_mix 0.25 = 63, g243 pi software path on GS11 = 69. Noise seeds 61/58 shown as mean 59.5.
# (b) Splitting the board-sim gap for dagger2 at 30 deg (sim variants, 100 episodes each): g235 delay 1 = 62; g236 int8 DFC emulator = 60; g237 flow-noise seeds 1 / 2 = 61 / 58; base seed 0 = 60. Board = 79.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; B='#0072B2'
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),gridspec_kw={'width_ratios':[1,1.3]})
x=np.arange(2); w=.36
a.bar(x-w/2,[60,92],w-.03,color='white',edgecolor=[G,Gr],hatch='//',lw=1.5,label='simulation')
a.bar(x+w/2,[79,94],w-.03,color=[G,Gr],label='real Pi board')
for xi,v in zip(x-w/2,[60,92]): a.text(xi,v+1.5,f'{v}',ha='center',fontsize=9)
for xi,v in zip(x+w/2,[79,94]): a.text(xi,v+1.5,f'{v}',ha='center',fontsize=9,weight='bold')
a.text(1.05,103,'board: +15.0 [+2, +27]',ha='center',fontsize=9,weight='bold',color=Gr)
a.set(xticks=x,ylim=(0,110),ylabel='success % at 30° camera turn',title='(a) Camera fix holds on the board')
a.set_xticklabels(['old head','random-camera head']); a.legend(fontsize=8,frameon=False,loc='upper left')
L=[('simulation (base)',60),('+ board-like delay',62),('+ int8 encoder (emulated)',60),('+ other noise seeds',59.5),('+ real Hailo chip features',62),('+ random delay jitter (25%)',63),('board software path on GS11',69)]
for i,(n,v) in enumerate(L): b.plot(v,i,'o',color=(B if v>=65 else G),ms=9,mec='white'); b.text(v-1.5,i,n,ha='right',va='center',fontsize=8.5)
b.plot(79,7,'D',color=Gr,ms=10,mec='white'); b.text(77.5,7,'real board',ha='right',va='center',fontsize=9,weight='bold',color=Gr)
b.axvspan(52,68,color='#eee',zorder=0); b.axvline(79,color=Gr,ls=':',lw=1)
b.text(60,-0.9,'only running the board\'s own software path gets halfway',fontsize=8.5,ha='center')
b.set(xlim=(30,90),ylim=(-1.4,7.7),yticks=[],xlabel='old head, success % at 30°',title='(b) Why is the board 19 points better? 7 probes')
for ax in (a,b): ax.spines[['top','right']].set_visible(False)
b.spines['left'].set_visible(False); a.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/board_cam.png',dpi=150); print('ok')
