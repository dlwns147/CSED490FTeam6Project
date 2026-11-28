# Example episode, same task and scene (task 2, random belt 5 cm/s, strict lift): our policy (60 ms) vs SmolVLA (30 s per decision).
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/SSD/dl_imp_vla/rt/ex/'; a=np.load(R+'sp_t2.npz')['fr']; b=np.load(R+'smol_t2.npz')['fr']
steps=[0,24,48,72,92]; INK,BLUE,ORANGE,MUTE='#222','#0072B2','#E69F00','#666'
fig,ax=plt.subplots(2,6,figsize=(12,4.6))
def show(x,fr,title,col):
    x.imshow(fr[::-1,::-1]); x.set_xticks([]); x.set_yticks([]); [s.set_color(col) for s in x.spines.values()]; [s.set_linewidth(2) for s in x.spines.values()]; x.set_title(title,fontsize=9,color=INK)
for j,s in enumerate(steps):
    show(ax[0,j],a[min(s//4,len(a)-1)],f't = {s*0.05:.1f} s',BLUE); show(ax[1,j],b[s//4],f't = {s*0.05:.1f} s',ORANGE)
ax[0,5].axis('off'); ax[0,5].text(0.05,0.5,'Lifted 3 cm at 4.7 s:\nsuccess.\n\n12 decisions, each\non a 100 ms old picture.',fontsize=9,color=INK,va='center')
show(ax[1,5],b[650//4],'t = 32.5 s',ORANGE); ax[1,5].set_xlabel('first moves after\nits first 30 s decision',fontsize=8,color=MUTE)
ax[0,0].set_ylabel('ours\n(60 ms / decision)',fontsize=10,color=BLUE); ax[1,0].set_ylabel('SmolVLA\n(30 s / decision)',fontsize=10,color=ORANGE)
ax[1,1].set_xlabel('still thinking:\nthe object keeps moving',fontsize=8,color=MUTE)
fig.suptitle('Same task, same scene, belt at 5 cm/s: "pick up the black bowl from table center and place it on the plate"',fontsize=10.5,color=INK)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/example_episode.png',dpi=130); print('ok')
