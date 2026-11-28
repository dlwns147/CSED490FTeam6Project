# Figures for the CSED490F final-project proposal. Numbers: QUEUE / pi_progress_261113.md (board results verified with cmp.py). Made 2026-11-27.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch
Gr='#009E73'; P='#CC79A7'; B='#0072B2'; G='#888'; O='#E69F00'
# Fig 1: system
fig,ax=plt.subplots(figsize=(10,3.1)); ax.set(xlim=(0,100),ylim=(0,32)); ax.axis('off')
def box(x,y,w,h,t,c,fs=9,tc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.4,rounding_size=1.2',fc=c,ec='none')); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=tc,weight='bold')
def arr(x1,y1,x2,y2,t='',c='#333',dy=1.2,ls='-'):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color=c,lw=1.6,ls=ls)); 
    if t: ax.text((x1+x2)/2,(y1+y2)/2+dy,t,ha='center',fontsize=7.5,color=c)
ax.add_patch(FancyBboxPatch((17,9),55,20,boxstyle='round,pad=0.5,rounding_size=2',fc='#F1F8F5',ec=Gr,lw=1.5,ls='--')); ax.text(18,27.3,'Raspberry Pi 5 + Hailo-8L  (~$130, on the robot)',fontsize=8.5,color=Gr,weight='bold')
box(1,14,11,9,'camera\nframes\n(4 views)','#555')
box(21,14,15,9,'Hailo-8L NPU\nimage encoder\nint8, 9.5M\n15.7 ms',B,8.5)
box(42,14,13,9,'Pi CPU\nflow head\n2.2M, 4 steps\n16.6 ms',Gr,8.5)
box(61,14,9,9,'16-step\naction\nchunk',O,8.5)
box(80,14,15,9,'robot arm\n(simulated\nLIBERO)','#555')
arr(12.5,18.5,20.5,18.5); arr(36.5,18.5,41.5,18.5); ax.text(39,24.5,'keypoints',ha='center',fontsize=7.5,color='#333'); arr(55.5,18.5,60.5,18.5); arr(70.5,18.5,79.5,18.5); ax.text(75.5,23.5,'8 actions,\nthen replan',ha='center',fontsize=7.5,color='#333')
box(30,1,40,5.5,'π0.5 (3.6B) teacher: offline, on a GPU',P,8.5)
arr(50,7,50,13.3,'',P,ls='--'); ax.text(51.5,9.3,'training (DAgger)',fontsize=7.5,color=P)
ax.text(50,31,'One decision on the board = 32 ms  (encoder on the NPU + head on the CPU)',ha='center',fontsize=10,weight='bold')
plt.savefig('fig1_system.png',dpi=200,bbox_inches='tight')
# Fig 2: preliminary results
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.0),gridspec_kw={'width_ratios':[1.15,1]})
S=['Object','LIBERO-10','Goal','Spatial']; d=[63,52,44.2,52]; g=[83,69,65,61.5]; gain=['+20.0*','+17.0*','+20.8*','+9.5*']
x=np.arange(4); w=.38
a.bar(x-w/2,d,w-.03,color=G,label='demos only'); a.bar(x+w/2,g,w-.03,color=Gr,label='+ π0.5 DAgger (ours)')
for i in range(4): a.text(i,max(d[i],g[i])+3,gain[i],ha='center',fontsize=8.5,weight='bold'); a.text(i+w/2,g[i]/2,f'{g[i]:g}',ha='center',color='white',fontsize=8,weight='bold'); a.text(i-w/2,d[i]/2,f'{d[i]:g}',ha='center',color='white',fontsize=8,weight='bold')
a.set(xticks=x,ylim=(0,100),ylabel='success % (real board,\nbelt 10 cm/s)',title='(a) Distillation gain on the real Pi (* CI > 0)')
a.set_xticklabels(S,fontsize=8.5); a.legend(fontsize=7.5,frameon=False,loc='upper right',ncol=2)
L=[('SmolVLA 450M, Pi CPU',30000,G),('TurboVLA 216M, Pi CPU',1180,G),('TurboVLA, NPU (estimate)',350,'#bbb'),('π0.5 3.6B, GPU server',71,P),('ours, first head (8.7M)',47,'#7FCFB5'),('ours, small head (2.2M)',32.4,Gr)]
for i,(n,v,c) in enumerate(L[::-1]):
    b.barh(i,v,color=c,height=.65); b.text(v*1.15,i,f'{v/1000:.2f} s' if v>=1000 else f'{v:g} ms',va='center',fontsize=8)
b.set(xscale='log',xlim=(10,2e5),yticks=range(6),xlabel='time per decision (log scale)',title='(b) Time per decision: 36-900× faster than\nother VLAs run on the same Pi')
b.set_yticklabels([l[0] for l in L[::-1]],fontsize=8)
for z in (a,b): z.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('fig2_results.png',dpi=200,bbox_inches='tight'); print('ok')
