# (a) Q-Pi16: layout fix on the real Pi (Object, 8 cm shift, n=100/arm): board dagger2 45.0, board lr 78.0 (+33.0 [+22,+44]); sim 48.0 / 76.0 (g240); pi0.5 sim 78.
# (b) every board-vs-sim check this week (success %, same cells): Object 10 cm/s ours 83 (g167) vs 85 (g162); 20 cm/s Spatial 62/58, Object 76/71 (Q-Pi11);
#     camera 30 deg fixed head 94 (Q-Pi10) vs sim 92 (P-VP1), old head 79 vs 60; layout dagger2 45/48, lr 78/76 (Q-Pi16); Spatial jump dagger2 56/56 (Q-Pi15);
#     Object jump jd 86.0 vs 91.0 (Q-Pi17, complete, updated 09:45 UTC). Made 2026-11-28 06:45 UTC.
# 15:45 UTC: + Q-Pi18 LIBERO-10 layout board lr 66 / sim 59, dagger2 48 / 47 (complete); Q-Pi19 official LIBERO-Plus board 53.3 vs sim 47.8 on the same 92 / 120 tasks (trend, hollow).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
G='#999'; Gr='#009E73'; P='#CC79A7'; B='#0072B2'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.4),gridspec_kw={'width_ratios':[1,1.1]})
for i,(lab,v,s,c) in enumerate([('ours before',45,48,G),('ours + shifted\nround',78,76,Gr)]):
    a.bar(i,v,.6,color=c); lo,hi=wil(v,100); a.plot([i,i],[v-lo,v+hi],color='#333',lw=1); a.text(i,v+hi+2,f'{v:g}',ha='center',fontsize=11,weight='bold')
    a.plot(i+.38,s,'_',color='#333',ms=18,mew=2); a.text(i+.45,s,f'sim {s}',va='center',fontsize=8.5,color='#555')
a.axhline(78,color=P,ls='--',lw=1.2); a.text(-.45,80,'π0.5 (sim) 78',color=P,fontsize=8.5)
a.plot([0,0,1,1],[93,96,96,93],color='#333',lw=1); a.text(.5,98,'+33.0 [+22, +44]',ha='center',fontsize=10,weight='bold')
a.set(xlim=(-.6,1.9),ylim=(0,108),xticks=[0,1],ylabel='success % on the real Pi',title='(a) Layout fix on the board (Object, 8 cm shift)'); a.set_xticklabels(['ours before','ours + shifted\nround'])
D=[('Object 10 cm/s',85,83,0),('Spatial 20 cm/s',58,62,0),('Object 20 cm/s',71,76,0),('camera 30°, fixed',92,94,0),('camera 30°, old',60,79,0),
   ('layout, before',48,45,0),('layout, fixed',76,78,0),('Spatial jump',56,56,0),('Object jump, fixed',91,86,0),('L10 layout, before',47,48,0),('L10 layout, fixed',59,66,0),('LIBERO-Plus (official)',44.2,48.3,0),('LIBERO-PRO (official)',73.8,73.8,0),('sensor noise (official)',21.7,21.7,0),('L10 camera 30°, fixed',61,61,0),('L10 camera 30°, old',15,6,0),('appearance fix (trend)',82.2,84.4,1),('appearance, before (trend)',29.4,38.2,1)]
b.fill_between([3,100],[-7,90],[13,110],color='#eee'); b.plot([3,100],[3,100],color='#999',lw=1)
for n,x,y,p in D:
    b.plot(x,y,'o',color=B,mfc='white' if p else B,mew=1.8,ms=8)
off={'Object 10 cm/s':(-1,2,'right'),'Spatial 20 cm/s':(-1,2,'right'),'Object 20 cm/s':(-1.2,-3.5,'right'),'camera 30°, fixed':(-1,2,'right'),'camera 30°, old':(-1.2,0,'right'),
     'layout, before':(1.2,-2.5,'left'),'layout, fixed':(1.2,-2.5,'left'),'Spatial jump':(-1.2,2,'right'),'Object jump, fixed':(1.2,-3,'left'),'L10 layout, before':(1.2,1.5,'left'),'L10 layout, fixed':(-1.2,2,'right'),'LIBERO-Plus (official)':(-0.5,2.5,'right'),'LIBERO-PRO (official)':(1.2,-4.5,'left'),'sensor noise (official)':(1.2,-1,'left'),'L10 camera 30°, fixed':(1.2,-3.5,'left'),'L10 camera 30°, old':(1.2,-1,'left'),'appearance fix (trend)':(-1.5,5.5,'right'),'appearance, before (trend)':(1.2,-1,'left')}
for n,x,y,p in D: dx,dy,ha=off[n]; b.text(x+dx,y+dy,n,fontsize=8,ha=ha)
b.text(97,103,'± 10',fontsize=8,color='#888',ha='right')
b.set(xlim=(3,102),ylim=(3,104),xlabel='simulation, success %',ylabel='real Pi, success %',title='(b) Board vs. simulation, all checks: none worse by > 10')
for x in (a,b): x.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/board_fix.png',dpi=150); print('ok')

# 18:45 UTC: Q-Pi19 complete 120 tasks board 48.3 vs sim 44.2 (+4.2 [-4.2,+12.5]); Q-Pi20 LIBERO-PRO lan/object trend 40/80 board 77.5 vs sim 75.0 (hollow).
# 21:40 UTC: Q-Pi20 complete: LIBERO-PRO object+lan 80 eps board 73.8 / sim 73.8; sensor noise 60 tasks board 21.7 / sim 21.7. x/y range widened to 15.
# 00:40 UTC Nov 29: Q-Pi21 vp arm complete: board 61.0 vs sim 61.0 (g266 vs g255, n=100, +0.0 [-11,+11]).
# Nov 29 06:40 UTC: Q-Pi21 complete: old head board 6 vs sim 15 (g266 vs g255 d3cam30). Q-Pi22 trend (hollow): app board 84.4 vs sim 82.2 (45/60 tasks), ctl 38.2 vs 29.4 (34/60).
