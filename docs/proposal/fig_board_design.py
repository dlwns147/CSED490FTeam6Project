# Proposal: Pi board characteristics -> our design choices. Numbers: PART1/PART2 (bytes law 0.6 ms/MB, x4dn3 19.9 MB 9.6-9.9 ms/frame),
# QUEUE 2026-11-27 (DINOv3 137.5 MB multi-context, 117.7 ms/view, int8 cos 0.21), Q-Pi6/7/8 (head 16.6 ms, 32.4 ms decision, 0.42 J), P-Q2 (NPU head 13.9 + ~11 ms).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
B='#0072B2'; Gr='#009E73'; D='#444'
R=[('NPU: int8 only,\ntime grows with model size','Small CNN encoder (9.5M) copied\nfrom a big model → 9.9 ms / frame','(a ViT: 118 ms, breaks in int8)',B),
   ('NPU: small on-chip memory','Encoder fits on the chip (20 MB)','(DINOv3: 138 MB, must swap)',B),
   ('CPU: 4 small ARM cores','Tiny 2.2M MLP head; shared parts\ncomputed once → 16.6 ms','(head on the NPU: 25 ms, slower)',Gr),
   ('50 ms control step','NPU and CPU work in parallel;\narm runs 8 planned actions meanwhile','→ 32 ms per decision, 0.42 J',Gr)]
fig,ax=plt.subplots(figsize=(10,3.3)); ax.set(xlim=(0,100),ylim=(0,len(R)*10)); ax.axis('off')
ax.text(15,len(R)*10+0.5,'Pi 5 + Hailo-8L limit',ha='center',fontsize=10,weight='bold',color=D); ax.text(57,len(R)*10+0.5,'our design choice',ha='center',fontsize=10,weight='bold',color=D)
for i,(l,r,n,c) in enumerate(R):
    y=(len(R)-1-i)*10+1.2
    ax.add_patch(FancyBboxPatch((1,y),28,7.2,boxstyle='round,pad=0.2,rounding_size=1',fc='#eee',ec='none')); ax.text(15,y+3.6,l,ha='center',va='center',fontsize=8.6)
    ax.annotate('',xy=(37,y+3.6),xytext=(30.5,y+3.6),arrowprops=dict(arrowstyle='->',lw=1.6,color=c))
    ax.add_patch(FancyBboxPatch((38,y),38,7.2,boxstyle='round,pad=0.2,rounding_size=1',fc=c,ec='none')); ax.text(57,y+3.6,r,ha='center',va='center',fontsize=8.6,color='white',weight='bold')
    ax.text(78,y+3.6,n,va='center',fontsize=8,color='#555')
plt.savefig('fig_board_design.png',dpi=200,bbox_inches='tight'); print('ok')
