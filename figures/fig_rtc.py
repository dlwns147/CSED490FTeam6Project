# Delay handling compared (g25): plain, inference-time pinning, training-time RTC, each without / with self-imitation.
# Success pooled over still + 5 cm/s random belt (n=100 per point; RTC without SI averages 2 seeds, n=200).
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE='#222','#666'
def rate(gs,d):
    R=[r for g in gs for v in (0,5) for f in glob.glob(f'/SSD/dl_imp_vla/rt/{g if "/" in g else "g25/"+g}_d{d}_v{v}_t*.json') for r in json.load(open(f))['rows']]
    return 100*np.mean([r['ok'] for r in R]),len(R)
L=[(['ft_base_s0_p0'],'plain','#9a9a9a','o','-'),(['g31/ft_base_s0_ens'],'temporal ensembling (ACT)','#CC79A7','v','-'),(['g31/ft_base_s0_bid'],'bidirectional decoding','#009E73','^','-'),(['ft_base_s0_p1'],'pinning at inference','#56B4E9','s','-'),(['rtc_base_s0_p1','rtc_base_s1_p1'],'training-time RTC','#0072B2','D','-'),
   (['si_r1_p0'],'self-imitation, plain','#E69F00','o','--'),(['g31/si_r1_bid'],'self-imitation + bidirectional decoding','#117733','^','--'),(['rtc_si_s0_p1'],'self-imitation + training-time RTC','#D55E00','D','--')]
fig,ax=plt.subplots(figsize=(8,4.6))
D=[2,4,6,8]
for gs,lab,c,m,ls in L:
    y=[rate(gs,d)[0] for d in D]; ax.plot(D,y,color=c,marker=m,ls=ls,lw=2,label=lab)
ax.axvspan(1.5,3.2,color='#eef4fa',zorder=0); ax.text(2.35,88,'Pi with NPU\n(delay ≤ 3)',ha='center',fontsize=8,color='#0072B2')
ax.set(xticks=D,xticklabels=['2\n100 ms','4\n200 ms','6\n300 ms','8\n400 ms'],xlabel='delay (control steps)',ylabel='success (%), still + 5 cm/s',ylim=(40,105),xlim=(1.5,8.8),
       title='At 300-400 ms: execution fixes help the demo-trained policy;\nafter self-imitation they add little')
ax.legend(frameon=False,fontsize=7.5,loc='upper right',ncol=2); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e8e8e8',lw=.6)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/rtc.png',dpi=150); print('ok')
