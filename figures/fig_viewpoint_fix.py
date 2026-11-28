# P-VP0 (g228) + P-VP1 (g229): still bowls, camera orbited theta, n = 100 per point, no exclusion.
# dagger2 / pi0.5: g228; dagger3 (clean extra round), A privileged-view DAgger (pv), B same-view DAgger (sv): g229. cmp.py verified 2026-11-27 09:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; G='#888'; P='#CC79A7'; B='#0072B2'
fig,a=plt.subplots(figsize=(6.4,3.4))
a.plot([0,10,20,30],[99,99,99,96],'s-',color=P,lw=2,ms=7,mec='white',label='π0.5 teacher (3.6B)')
a.plot([0,20,30],[97,83,60],'o--',color=G,lw=2,ms=7,mec='white',label='ours, extra DAgger round, fixed camera')
a.plot([0,20,30],[98,99,92],'o-',color=Gr,lw=2.5,ms=8,mec='white',label='ours, + round with random camera (teacher sees original view)')
a.plot([0,20,30],[96,92,93],'^:',color=B,lw=1.5,ms=7,mec='white',label='ours, + round with random camera (teacher sees rotated view)')
a.annotate('',xy=(30,91),xytext=(30,61.5),arrowprops=dict(arrowstyle='->',color=Gr,lw=1.8)); a.text(29,75,'+32\n[+16, +47]',ha='right',fontsize=9,weight='bold',color=Gr)
a.set(xticks=[0,10,20,30],xlim=(-2,33),ylim=(55,103),xlabel='camera turned by (degrees)',ylabel='success % (still bowls)',title='One round with a randomly placed camera fixes it')
a.set_xticklabels(['0°','10°','20°','30°']); a.legend(fontsize=7.5,frameon=False,loc='lower left')
a.spines[['top','right']].set_visible(False); a.grid(color='#eee')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/viewpoint_fix.png',dpi=150); print('ok')
