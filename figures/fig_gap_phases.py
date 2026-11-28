# Where the remaining pi0.5 gap sits, release belt 10 cm/s, no exclusion, n = 200 per policy.
# (a) success by episode class: normal vs early-lift / belt-collision class (QUEUE 11:32, existing jsons g132 / g144 / g127).
# (b) failure phases from --trace replays (g147; exact replays of g132 demo and g144 dagger3). pi0.5 traces = g148 (pending).
# Made 2026-11-23 12:45 UTC; 15:45 UTC: pi0.5 row from g148 (40/40).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
B='#0072B2'; P='#CC79A7'; Gr='#009E73'; G='#888'
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.2),gridspec_kw={'width_ratios':[1,1.35]})
pol=['demo-only','DAgger round 3','π0.5']; c=[G,Gr,P]
nor=[69.0,79.3,90.2]; nn=[142,140,143]; col=[17.2,18.3,31.6]; nc=[58,60,57]
x=np.arange(2); w=.26
for i in range(3):
    v=[nor[i],col[i]]; bb=a.bar(x+(i-1)*w,v,w-.03,color=c[i],label=f'{pol[i]} (n {nn[i]} / {nc[i]})')
    for xx,vv in zip(x+(i-1)*w,v): a.text(xx,vv+1.2,f'{vv:.0f}',ha='center',fontsize=8)
a.set_xticks(x); a.set_xticklabels(['normal episodes (~71%)','belt-collision episodes (~29%)'],fontsize=9)
a.set(ylim=(0,105),ylabel='success % within class',title='(a) The 12.5-point gap: ~7.6 from normal episodes,\n~3.9 from belt collisions')
a.legend(fontsize=7.5,frameon=False,loc='upper right')
ph=['success','never closed within 6 cm','closed, never lifted','lifted, then dropped','place miss']
pc=[Gr,'#E69F00','#D55E00','#56B4E9','#999']
rows=[('π0.5',[69.0,21.0,3.0,7.0,0.0]),('demo-only',[54.0,30.0,6.0,9.5,0.5]),('DAgger round 3',[61.0,26.5,2.0,9.5,1.0])]
for k,(n,v) in enumerate(rows[::-1]):
    left=0
    for j,vv in enumerate(v):
        b.barh(k,vv,left=left,color=pc[j],edgecolor='white',lw=2,label=ph[j] if k==2 else None)
        if vv>=4: b.text(left+vv/2,k,f'{vv:.1f}',ha='center',va='center',fontsize=8.5,color='white' if j in (0,2) else '#111')
        left+=vv
b.set_yticks([0,1,2]); b.set_yticklabels(['DAgger round 3','demo-only','π0.5 (g148)'],fontsize=9)
b.set(xlim=(0,100),xlabel='% of all episodes (10 cm/s, n = 200 each)\nπ0.5 leads mainly by closing on the moving bowl (21 vs. 26.5) and dropping less (7 vs. 9.5)',title='(b) How episodes end (π0.5: same cells, not an exact replay; 69.0 vs. 73.5)')
b.legend(fontsize=7.5,ncol=5,frameon=False,loc='upper center',bbox_to_anchor=(.5,-.25))
for ax in (a,b): ax.spines[['top','right']].set_visible(False)
a.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/gap_phases.png',dpi=150); print('ok')
