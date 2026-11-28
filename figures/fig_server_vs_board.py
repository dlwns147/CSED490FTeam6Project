# Deployment choice: our 21M DAgger head on the Pi 5 + Hailo-8L vs. pi0.5 (3.6B) on a server, every decision sent over a round trip.
# pi0.5 sync E5, release belt 10 cm/s, no exclusion. Spatial: g127 / g130 / g130 / g129 (0 / 100 / 200 / 1200 ms). Object: g162 (0), g211 (100, 200).
# Goal: g198 (0), g211 (100, 200 ms; 200 ms added 07:57 UTC). Ours in simulation (async d2, E8): g141 63.5, g162 85.0, g205 65.0 (n = 200 / 200 / 160);
# ours on the real board (hollow diamond, own cells): Spatial g156 58 (n = 100), Object g167 83 (n = 100), Goal g210 65.0 (n = 120). Brackets: cmp.py.
# Made 2026-11-26 06:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; P='#CC79A7'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
S=[('Spatial',[0,100,200,1200],[73.5,70.0,69.0,67.5],63.5,200,58.0,100,['−10.0*','−6.5*','−5.5','']),
   ('Object',[0,100,200],[80.0,82.0,79.0],85.0,200,83.0,100,['+5.0','+3.0','+6.0*']),
   ('Goal',[0,100,200],[66.2,65.0,64.4],65.0,160,65.0,120,['−1.2','+0.0','+0.6'])]
fig,ax=plt.subplots(1,3,figsize=(14,4.4),sharey=True)
X={0:0,100:1,200:2,1200:3}
for a,(n,rt,pv,ours,no,bd,nb,d) in zip(ax,S):
    x=[X[r] for r in rt]
    lo=[wil(v,200)[0] for v in pv]; hi=[wil(v,200)[1] for v in pv]
    a.errorbar(x,pv,yerr=[lo,hi],fmt='o-',color=P,ms=8,mec='white',lw=2,capsize=3,label='π0.5 on a server (round trip →)')
    a.axhspan(ours-wil(ours,no)[0],ours+wil(ours,no)[1],color=Gr,alpha=.12); a.axhline(ours,color=Gr,lw=2,label='ours on the Pi (simulation, 47 ms)')
    a.plot(-.35,bd,'D',color=Gr,mfc='white',ms=9,mew=2,label='ours on the real board')
    for xi,v,dd in zip(x,pv,d):
        a.text(xi,v+wil(v,200)[1]+1,f'{v:.1f}',ha='center',fontsize=8.5)
        if dd: a.text(xi,46,dd,ha='center',fontsize=8.5,weight='bold',color='#333')
    a.set(title=f'{n}: ours {ours:.1f}',xticks=[0,1,2,3],xlim=(-.7,3.4),ylim=(43,95))
    a.set_xticklabels(['0','100 ms','200 ms','1.2 s'],fontsize=8.5)
    a.spines[['top','right']].set_visible(False); a.grid(color='#eee',axis='y')
ax[0].set_ylabel('success % at 10 cm/s (no exclusion)'); ax[0].text(-.6,49,'bold: ours − π0.5\n(* CI excludes 0)',fontsize=7.5,color='#333')
ax[1].set_xlabel('server round trip per decision (π0.5 pauses while it waits)')
ax[2].legend(fontsize=7.5,frameon=False,loc='upper right')
fig.suptitle('Board or server? The 21M on-board head ties or beats a 3.6B server VLA on Object and Goal at every round trip; Spatial favours the server at 100 ms only',fontsize=10.5)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/server_vs_board.png',dpi=150); print('ok')
