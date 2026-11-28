# Head-to-head with related execution methods at the board's delay (2 steps) and at delay 6, same scenes. Collision episodes excluded.
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,GRAY='#222','#9a9a9a'
def r(ps,d,v):
    R=[x for p in ps for f in glob.glob(f'/SSD/dl_imp_vla/rt/{p}_d{d}_v{v}_t*.json') for x in json.load(open(f))['rows']]
    C=[x for x in R if not (x['t_lift'] is not None and x['t_lift']<30)]; return 100*np.mean([x['ok'] for x in C]),len(C)
M=[('plain (fine-tuned control)',['g25/ft_base_s0_p0'],GRAY),('ACT temporal ensembling\n(Zhao 2023)',['g31/ft_base_s0_ens'],'#CC79A7'),('bidirectional decoding\n(Liu 2024)',['g31/ft_base_s0_bid'],'#56B4E9'),
   ('training-time RTC\n(Black 2025), 2 seeds',['g25/rtc_base_s0_p1','g25/rtc_base_s1_p1'],'#E69F00'),('self-imitation (ours)',['g25/si_r1_p0','g27/si_r1_s1_p0','g27/si_r1_s2_p0'],'#0072B2'),('ours + ACT',['g31/si_r1_ens'],'#005A8C'),('ours + training-time RTC',['g25/rtc_si_s0_p1'],'#003E61')]
fig,axs=plt.subplots(1,2,figsize=(12,5),sharey=True)
for ax,d in zip(axs,(2,6)):
    w=.11
    for j,(n,ps,c) in enumerate(M):
        for i,v in enumerate((0,5)):
            m,k=r(ps,d,v); x=i+(j-3)*w
            if k==0: continue
            ax.bar(x,m,w-.015,color=c,label=n if i==0 else None); ax.text(x,m+1.5,f'{m:.0f}',ha='center',fontsize=7,color=INK)
    ax.set(xticks=[0,1],xticklabels=['still','5 cm/s, random belt'],ylim=(0,105),title=f'delay {d} steps ({d*50} ms)'+(': the board' if d==2 else ''))
    ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e8e8e8',lw=.6); ax.set_axisbelow(True)
axs[0].set_ylabel('success (%)'); h,l=axs[0].get_legend_handles_labels(); fig.legend(h,[x.replace(chr(10),' ') for x in l],frameon=False,fontsize=8,loc='lower center',ncol=4,bbox_to_anchor=(0.5,0.035))
fig.suptitle('Same policy and scenes: at the board\'s delay, learning from its own successes beats execution-time fixes',fontsize=10.5)
fig.text(0.01,0.01,'rn50sp policy; n = 42-50 episodes per bar (about ±14 points); the fine-tuned control gets the same extra fine-tuning as the RTC variants; belt-collision episodes excluded; ours: 3 seeds at delay 2, 1 seed at delay 6',fontsize=7,color='#666')
plt.tight_layout(rect=(0,0.13,1,0.95)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/baselines.png',dpi=150); print('ok')
