# Success vs. belt speed on the release belt (--grel 0.06, fresh seeds 5000-8000, no exclusion), Wilson 95% CI, n=200 per point.
# Ours as deployed (async d2): still g97, 5 cm/s back-and-forth + 10 random g121, 15/20 random g128 (final).
# Ours stop-and-think 1.2 s (sync d24): 10 g124c, 15/20 g128. pi0.5 (3.6B) zero latency: still g126, 5/10 g127.
# Standard belt, ours final recipe 3 seeds (sec. 1 table), for contrast. pi0.5 sync d24 1.2 s at 10 cm/s g129 (final). Updated 2026-11-22 21:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
B='#0072B2'; P='#CC79A7'; G='#999'
fig,ax=plt.subplots(figsize=(7.4,4.5))
def series(x,y,c,m,l,ls='-',mfc=None,dx=0):
    x=np.array(x)+dx; ax.plot(x,y,ls,color=c,marker=m,ms=7,mec='white' if mfc is None else c,mfc=mfc or c,mew=1.3,lw=1.8,label=l)
    for xi,yi in zip(x,y): lo,hi=wil(yi); ax.plot([xi,xi],[yi-lo,yi+hi],color=c,lw=1,alpha=.45)
ax.plot([0,5,10],[92,65,47],':',color=G,marker='o',ms=5,label='ours, standard belt (drags held bowls)')
series([0,5,10,15,20],[92.5,67.5,58.0,51.5,50.5],B,'o','ours as deployed, 0.1 s (release belt)')
series([10,15,20],[56.0,50.0,48.5],B,'o','ours stop-and-think 1.2 s (release belt)',ls='--',mfc='white',dx=.35)
series([0,5,10],[99.0,79.0,73.5],P,'D','π0.5 (3.6B), zero latency (release belt)',dx=-.35)
ax.plot([10-.35],[67.5],'D',color=P,mfc='white',mew=1.5,ms=7,label='π0.5 stop-and-think 1.2 s')
lo,hi=wil(67.5,200); ax.plot([9.65,9.65],[67.5-lo,67.5+hi],color=P,lw=1,alpha=.45)
ax.annotate('−15.5 [−22, −9.5]',xy=(10,66),fontsize=8,ha='left',xytext=(10.8,67),color='#444')
ax.annotate('−11.5 [−19, −4.5]',xy=(5,73),fontsize=8,ha='left',xytext=(5.8,74),color='#444')
ax.set(xlim=(-1.5,23.5),ylim=(30,103),xlabel='belt speed (cm/s)   [5 = back-and-forth, others random]',ylabel='success % (no exclusion)',xticks=[0,5,10,15,20])
ax.grid(color='#eee'); ax.spines[['top','right']].set_visible(False)
fig.legend(*ax.get_legend_handles_labels(),fontsize=7.5,loc='lower center',ncol=2,frameon=False)
ax.set_title('On the release belt, speed and a 1.2 s pause barely matter; π0.5 leads by 11-16',fontsize=10)
plt.tight_layout(rect=(0,0.1,1,1)); plt.savefig('speed_release.png',dpi=150); print('ok')
