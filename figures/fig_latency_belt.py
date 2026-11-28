# Does latency matter once the belt artefact is gone? 10 cm/s random belt, success % with no exclusion, Wilson 95% CI.
# Standard belt (lines): ours stop-and-think g106/g109a seed 0; TurboVLA stop-and-think g107/g104 (official stats). TurboVLA CPU 1.18 s g90s.
# Release belt (--grel 0.06, fresh seeds 5000-8000): ours async d2 g121, async d8 g124 (40/40), TurboVLA CPU d24 g121, MINERVA d2 g121.
# Release belt, ours stop-and-think d2/d8/d24: g124/g124c (d24 final 200/200); SmolVLA zero latency g123. Updated 2026-11-22 18:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
B='#0072B2'; O='#D55E00'; G='#999'
fig,ax=plt.subplots(figsize=(7.6,4.7))
od=[2,4,8,12,16,24]; oy=[41.0,31.5,23.0,20.5,14.0,13.5]
td=[7,8,16,24]; ty=[34.5,31.5,25.5,20.0]
ax.plot(np.array(od)*.05,oy,'-o',color=B,alpha=.35,ms=5,label='standard belt: ours, stop-and-think')
ax.plot(np.array(td)*.05,ty,'-s',color=O,alpha=.35,ms=5,label='standard belt: TurboVLA, stop-and-think')
ax.plot(1.2,15.5,'D',color=O,alpha=.35,ms=6); ax.text(1.17,11.5,'TurboVLA CPU\n(standard) 15.5',fontsize=7.5,color='#777',ha='right')
R=[(0.1,58.0,B,'o','ours as deployed (keep moving) 58.0'),(0.4,53.0,B,'o','ours keep moving, 0.4 s: 53.0'),
   (1.2,60.0,O,'D','TurboVLA CPU, 1.18 s pauses: 60.0'),(0.1,55.0,'#009E73','^','MINERVA 55.0')]
sd=[2,8,24]; sy=[54.5,49.5,56.0]
ax.plot(np.array(sd)*.05,sy,'--o',color=B,ms=6,mfc='white',lw=1.5,label='release belt: ours, stop-and-think')
for x,y in zip(np.array(sd)*.05,sy): lo,hi=wil(y,200); ax.plot([x,x],[y-lo,y+hi],color=B,lw=1,alpha=.5)
R.append((0.0,37.5,'#CC79A7','v','SmolVLA, instant inference 37.5'))
for x,y,c,m,l in R:
    lo,hi=wil(y,200); ax.errorbar(x,y,yerr=[[lo],[hi]],fmt=m,color=c,ms=8,mec='white',mew=1.3,capsize=0,lw=2)
    ax.text(x+(.03 if x<1 else -.03),y+(2.5 if ('MINERVA' not in l and 'SmolVLA' not in l) else -6),l,fontsize=7.5,ha='left' if x<1 else 'right',color='#222')
ax.annotate('',xy=(1.2,57),xytext=(1.2,19),arrowprops=dict(arrowstyle='->',color='#bbb',lw=1.2))
ax.text(1.06,38,'same policy,\nbelt rule\nchanged: +45',fontsize=7.5,color='#555',ha='right')
ax.plot([],[],'o',color=B,label='release belt (filled), 95% CI')
ax.set(xlim=(-0.05,1.3),ylim=(0,75),xlabel='delay per decision (s)',ylabel='success % at 10 cm/s (no exclusion)')
ax.grid(color='#eee'); ax.spines[['top','right']].set_visible(False); fig.legend(*ax.get_legend_handles_labels(),fontsize=7.5,loc='lower center',ncol=3,frameon=False)
ax.set_title('Most of the "latency cost" was the belt: on the release belt, ours pausing 1.2 s ≈ ours at 0.1 s',fontsize=10)
plt.tight_layout(rect=(0,0.07,1,1)); plt.savefig('latency_belt.png',dpi=150); print('ok')
