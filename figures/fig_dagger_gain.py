# (a) DAgger rounds, our small head (Spatial demos + pi0.5-labelled rollouts), release belt 10 cm/s + still, async d2, fresh seeds, 40/40, no exclusion.
#     round 0 = g132 t2ours, 1 = g136, 2 = g141. si3v (shipped) g121 / still g97; pi0.5 g127 / g126. Round 3 (g143) collected; eval g144 queued. Training seed 1 (g145): demo_s1 54.0, dagger2_s1 61.0 (40/40).
# (b) Tracking gain (g140): planned-path shift per unit object shift at T=30 (approach), still scenes, 10 tasks x 5 eps; noise yardstick 0.022.
# Made 2026-11-23 06:45 UTC; updated 12:45 UTC (round 3 = g144 61.0 / 99.0; seeds 1-2 from g145: 54.0/61.0, 55.0/64.0).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
B='#0072B2'; P='#CC79A7'; G='#888'; Gr='#009E73'
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,4.3),gridspec_kw={'width_ratios':[1.15,1]})
r=[0,1,2,3]; mv=[54.0,59.5,63.5,61.0]; st=[92.0,99.0,99.0,99.0]
for y,ls,l in [(mv,'-','10 cm/s'),(st,'--','still bowls')]:
    a.plot(r,y,ls,color=Gr,marker='o',ms=7,lw=2,label=f'our head + DAgger, {l}')
    for xi,yi in zip(r,y): lo,hi=wil(yi); a.plot([xi,xi],[yi-lo,yi+hi],color=Gr,lw=1,alpha=.5)
a.axhline(73.5,color=P,ls=':',lw=1.4); a.text(3.45,74.5,'π0.5, 10 cm/s 73.5 (still: 99.0)',color=P,fontsize=8,ha='right')
a.axhline(58.0,color=B,ls=':',lw=1.4); a.text(3.45,55.6,'ours shipped (si3v), 10 cm/s 58.0',color=B,fontsize=8,ha='right')
for sx,(d0,d2),mk in [(0.1,(54.0,61.0),'o'),(0.2,(55.0,64.0),'^')]:
    a.plot([sx,2+sx],[d0,d2],'-',color=Gr,lw=1,alpha=.5); a.plot([sx,2+sx],[d0,d2],mk,mfc='white',mec=Gr,mew=1.5,ms=6.5,label=f'training seed {1 if mk=="o" else 2} (g145), 10 cm/s')
a.text(3,65.5,'round 3 (pre-registered):\nno further gain → stop',fontsize=7.5,ha='center',color=Gr)
for xi,yi,t in [(1,59.5,'+5.5 [−1.0, +12.0]'),(2,63.5,'+4.0 [−2.0, +10.0]'),(3,61.0,'−2.5 [−8.5, +3.0]')]: a.text(xi-.5,47.5,'step\n'+t,fontsize=7,color='#333',ha='center')
a.text(0.05,36.5,'2 rounds vs. demos, 3 training seeds: +8.5 [+5.2, +11.8]; \nround 3 vs. demos +7.0 [+1.5, +12.0] (confirmatory)\nvs. shipped si3v: round 2 +5.5 [+0.5, +10.5] (post hoc); round 3 +3.0 [−3.0, +9.0] (n.s.)',fontsize=7.5,color='#222')
a.set(xticks=[0,1,2,3],xlim=(-.3,3.6),ylim=(33,104),xlabel='DAgger round (0 = demos only)',ylabel='success % (no exclusion)',title='(a) π0.5 labels lift our 45 ms head, then plateau')
a.legend(fontsize=7.5,loc='lower left',bbox_to_anchor=(0.0,0.56),frameon=False)
pol=['si3v\n(shipped)','no-SI\nbase','our head\n(demos)','our head\n+ DAgger 1','π0.5']; g=[0.092,0.100,0.155,0.316,0.343]; c=[B,B,'#888',Gr,P]
b.bar(range(5),g,color=c,width=.62)
for i,v in enumerate(g): b.text(i,v+.008,f'{v:.3f}',ha='center',fontsize=8)
b.axhspan(0,0.022,color='#ddd',alpha=.6); b.text(4.4,0.026,'noise',fontsize=7,ha='right',color='#666')
b.set_xticks(range(5)); b.set_xticklabels(pol,fontsize=8)
b.set(ylim=(0,.4),ylabel='tracking gain at approach (T = 30)\n(1 = plan follows the object fully)',title='(b) The labels transfer π0.5\'s tracking gain')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/dagger_gain.png',dpi=150); print('ok')
