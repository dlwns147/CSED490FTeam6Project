# (a) T2 label-source 2x2 (g132 demo-only, g137 self / self_ok, g136 pi0.5 DAgger labels; same 370 rollouts), 40/40, release belt, async d2, no exclusion.
# (b) Latency cost by policy at 10 cm/s, release belt, no exclusion, paired cluster bootstrap (40 clusters).
#     pi0.5: sync 200 ms (g130 vs g127), async d2 (g135 vs g127), sync 1.2 s (g129 vs g127). ours si3v: sync 0.1 s (g124), sync 1.2 s (g124 vs g138 sync0).
#     no-SI base sync 1.2 s: g138 interim 25/40. Made 2026-11-23 03:45 UTC; 09:45 UTC: no-SI final (g138), demo / DAgger heads added (g142).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
B='#0072B2'; P='#CC79A7'; G='#999'; O='#E69F00'
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.4),gridspec_kw={'width_ratios':[1.15,1]})
arms=['demos only','+ rollouts,\nself labels (all)','+ rollouts,\nself labels (successes)','+ rollouts,\nπ0.5 labels (DAgger)']
still=[92.0,89.5,91.0,99.0]; mov=[54.0,53.0,55.5,59.5]; cols=['#bbb','#999','#777',P]
x=np.arange(4); w=.38
for i in range(4):
    for dx,v,al in [(-w/2,still[i],1),(w/2,mov[i],.55)]:
        a.bar(i+dx,v,w*.92,color=cols[i],alpha=al,edgecolor=cols[i])
        lo,hi=wil(v); a.plot([i+dx]*2,[v-lo,v+hi],color='#333',lw=.9)
        a.text(i+dx,v+hi+1,f'{v:.1f}',ha='center',fontsize=7.5)
a.axhline(99.0,color=P,ls=':',lw=1); a.axhline(73.5,color=P,ls=':',lw=1)
a.text(-.55,100.3,'π0.5 itself, still 99.0',fontsize=7.5,color=P); a.text(-.55,74.8,'π0.5 itself, 10 cm/s 73.5',fontsize=7.5,color=P)
a.annotate('',xy=(3-w/2,104),xytext=(2-w/2,104),arrowprops=dict(arrowstyle='<->',color='#333',lw=.9))
a.text(2.5-w/2,105,'labels: +8.0 [+3.0, +14.0]',ha='center',fontsize=8)
a.annotate('',xy=(3+w/2,79),xytext=(2+w/2,79),arrowprops=dict(arrowstyle='<->',color='#333',lw=.9))
a.text(2.5+w/2,80,'labels: +4.0 [−3.5, +11.0]',ha='center',fontsize=8)
a.set(xticks=x,ylim=(40,110),ylabel='success % (no exclusion)',title='(a) Same 370 rollouts, only the action labels differ\nsolid = still bowls, faded = 10 cm/s')
a.set_xticklabels(arms,fontsize=7.5)
rows=[('π0.5, stop 200 ms',4.5,-1.0,11.0,P,'o'),('π0.5, keep-moving 100 ms',6.0,0.5,12.0,P,'o'),('π0.5, stop 1.2 s',6.0,0.0,13.0,P,'o'),
      ('ours (SI), stop 0.1 s',-1.0,-6.5,4.5,B,'o'),('ours (SI), stop 1.2 s',-2.5,-8.5,3.5,B,'o'),('ours, no SI, stop 1.2 s',3.0,-3.0,9.5,B,'o'),
      ('our head, demos (gain 0.16), 1.2 s',3.0,-4.5,10.0,'#888','s'),('our head + DAgger (gain 0.32), 1.2 s',2.0,-4.0,8.0,'#009E73','s')]
for k,(l,m,lo,hi,c,mk) in enumerate(rows[::-1]):
    b.plot([lo,hi],[k,k],color=c,lw=2,alpha=.5); b.plot(m,k,mk,color=c,ms=8,mfc=c if 'interim' not in l else 'white',mec=c,mew=1.5)
    b.text(hi+.6,k,f'{m:+.1f}',va='center',fontsize=8)
b.axvline(0,color='#333',lw=.8); b.set_yticks(range(len(rows))); b.set_yticklabels([r[0] for r in rows[::-1]],fontsize=8)
b.text(12.5,3.5,'π0.5 cost − ours (SI)\nat 1.2 s: +8.5 [+3, +14]\n\ngain doubled, cost not:\nDiD −1.0 [−9.0, +7.0] (g142)',fontsize=8,ha='left',va='center',bbox=dict(fc='white',ec='#ccc'))
b.set(xlim=(-11,25),xlabel='success lost to latency vs. zero delay (points, 10 cm/s)',title='(b) Latency hurts π0.5, not ours,\neven our high-gain DAgger head')
for ax in (a,b): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y' if ax is a else 'x')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/t2_labels_latency.png',dpi=150); print('ok')
