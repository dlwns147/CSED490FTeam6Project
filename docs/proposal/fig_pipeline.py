# Proposal 2.2: how one decision runs on the Pi. Per decision: NPU encoder 15.7 ms, CPU head 16.6 ms (32.4 ms, Q-Pi7);
# the arm executes 8 of the 16 planned actions at 50 ms each = 400 ms, so the next plan is computed while the arm moves.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
B='#0072B2'; Gr='#009E73'; O='#E69F00'
fig,ax=plt.subplots(figsize=(10,1.8)); ax.set(xlim=(-110,1215),ylim=(-.45,3.3)); ax.axis('off')
for n,y,c in [('NPU',2.3,B),('CPU',1.4,Gr),('arm',0.4,O)]: ax.text(-15,y+.3,n,ha='right',va='center',fontsize=10,weight='bold',color=c)
for k in range(3):
    s=k*400-34 if k else 0
    ax.add_patch(Rectangle((s,2.3),15.7,.6,fc=B,ec='none')); ax.add_patch(Rectangle((s+15.7,1.4),16.6,.6,fc=Gr,ec='none'))
    ax.add_patch(Rectangle((k*400+4,.4),392,.6,fc=O,alpha=.75 if k%2==0 else .45,ec='none'))
    for j in range(1,8): ax.plot([k*400+j*50]*2,[.4,1.0],color='white',lw=.8)
    ax.text(k*400+200,.7,f'arm runs 8 actions of plan {k+1}',ha='center',va='center',fontsize=8,color='#5a3a00')
ax.annotate('plan 2 computed in 32 ms\nwhile the arm is still moving',xy=(380,2.3),xytext=(250,2.85),fontsize=8,color='#333',ha='center',va='bottom',
            arrowprops=dict(arrowstyle='->',color='#666',lw=.9))
ax.text(1010,2.6,'Pi busy only 8% of the time:\nroom for more apps on the same board',ha='center',va='center',fontsize=8,color='#555')
ax.plot([0,1200],[.25,.25],color='#333',lw=.8)
for t in (0,400,800,1200): ax.plot([t,t],[.2,.3],color='#333',lw=1); ax.text(t,-.05,f'{t} ms',ha='center',va='top',fontsize=7.5,color='#555')
plt.savefig('fig_pipeline.png',dpi=200,bbox_inches='tight'); print('ok')
