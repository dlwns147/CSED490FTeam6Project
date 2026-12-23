# Deck: proposal model figure (docs/proposal/fig_model.py) with current numbers: 12M flow head, 9.9 ms encoder, 47 ms per decision.
# Run from docs/proposal (relative input path).
# Encoder (labelled in the figure): CLIP RN50 stem..layer3 + conv head -> 7x7x64 (enc_sweep/distill_x4.py), int8 on the Hailo; head: spatial-softmax keypoints + FiLM flow MLP (rt_gate/pi_sp_e2e.py), width 512.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
from PIL import Image
Gr='#009E73'; B='#0072B2'; P='#CC79A7'; O='#E69F00'
img=np.asarray(Image.open('../../figures/campose_views_0_20_40.png').convert('RGB'))[:, :256]
fig,ax=plt.subplots(figsize=(10.5,3.1)); ax.set(xlim=(0,105),ylim=(-5.3,28)); ax.axis('off'); ax.set_aspect('auto')
ax.imshow(img,extent=(0,14,8,24)); ax.text(7,26,'camera image',ha='center',fontsize=9)
# encoder as trapezoid
ax.add_patch(Polygon([(17,24),(17,8),(29,12),(29,20)],closed=True,fc=B,ec='none')); ax.text(23,16,'CLIP\nRN50',ha='center',va='center',color='white',fontsize=10.5,weight='bold',linespacing=1.1)
ax.text(23,26,'encoder',ha='center',fontsize=9); ax.text(23,6.2,'first 3 stages, distilled\nfrom CLIP RN50x4\nNPU · int8 · 9.5M · 9.9 ms',ha='center',fontsize=7.3,color=B,va='top',linespacing=1.15)
# 7x7 grid
x0,y0,s=32,10.5,1.4
rng=np.random.default_rng(1); v=rng.random((7,7))
for i in range(7):
    for j in range(7): ax.add_patch(Rectangle((x0+j*s,y0+i*s),s*.95,s*.95,fc=plt.cm.Blues(.25+.6*v[i,j]),ec='none'))
ax.text(x0+3.5*s,26,'7×7 feature map',ha='center',fontsize=9)
# keypoints: faded scene + 7x7 grid; each learned heatmap = a soft set of hot cells, keypoint = their weighted centre (can fall between cells)
X0,X1,Y0,Y1=44.9,57.9,9.0,22.0; cw=(X1-X0)/7
ax.imshow(img,extent=(X0,X1,Y0,Y1),alpha=.55)
for k in range(8):
    ax.plot([X0+k*cw]*2,[Y0,Y1],color='#666',lw=.4); ax.plot([X0,X1],[Y0+k*cw]*2,color='#666',lw=.4)
cc=np.arange(7)+.5; CX,CY=np.meshgrid(cc,cc)   # cell centres in grid units (x right, y down)
for (px,py),col in [((3.5,1.9),O),((2.05,4.15),Gr),((4.3,3.55),B)]:
    sc=-((CX-px)**2+(CY-py)**2)/(2*.42**2); w=np.exp(sc-sc.max()); w/=w.sum()
    for i in range(7):
        for j in range(7):
            if w[i,j]>.04: ax.add_patch(Rectangle((X0+j*cw,Y1-(i+1)*cw),cw,cw,fc=col,alpha=.85*w[i,j]/w.max(),ec='none'))
    mx,my=(w*CX).sum(),(w*CY).sum()
    ax.scatter(X0+mx*cw,Y1-my*cw,s=34,c=col,edgecolors='white',lw=1.2,zorder=4)
ax.text(51.4,26,'keypoints',ha='center',fontsize=9); ax.text(51.4,7.2,'centre of the hot cells',ha='center',fontsize=7.5,color='#333',va='top')
# head: stacked layers
for k in range(4): ax.add_patch(FancyBboxPatch((61+k*3.2,9),2.4,14,boxstyle='round,pad=0.1,rounding_size=.6',fc=Gr,ec='none'))
ax.text(66.6,26,'flow-matching head',ha='center',fontsize=9); ax.text(64,6.8,'CPU · 12M · ≈30 ms\n4 flow steps',ha='left',fontsize=7.5,color=Gr,va='top')
# instruction -> CLIP text encoder (once per task) -> 1024-d vector -> FiLM into every head block
ax.add_patch(FancyBboxPatch((14,-4.6),22,3.2,boxstyle='round,pad=0.2,rounding_size=.6',fc=P,ec='none')); ax.text(25,-3.0,'"put the bowl on the plate"',ha='center',va='center',fontsize=7.3,color='white')
ax.annotate('',xy=(39.6,-3.0),xytext=(36.6,-3.0),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
ax.add_patch(FancyBboxPatch((40,-5.0),11,4,boxstyle='round,pad=0.2,rounding_size=.6',fc='white',ec=P,lw=1.6)); ax.text(45.5,-3.0,'CLIP text\nencoder',ha='center',va='center',fontsize=7.8,color=P,weight='bold')
ax.text(45.5,-0.6,'precomputed off the Pi',ha='center',va='bottom',fontsize=7,color='#333')
ax.annotate('',xy=(53.6,-3.0),xytext=(51.6,-3.0),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
for k in range(8): ax.add_patch(Rectangle((54+k*.7,-4.0),.62,2,fc=plt.cm.RdPu(.3+.6*rng.random()),ec='none'))
ax.text(56.8,-0.6,'1024-d',ha='center',va='bottom',fontsize=7,color='#333')
ax.annotate('',xy=(62.2,8.6),xytext=(60,-3.0),arrowprops=dict(arrowstyle='->',color=P,lw=1.4,connectionstyle='angle,angleA=0,angleB=90,rad=0'))
ax.text(63.2,1.6,'FiLM: scales and shifts\nevery block',ha='left',va='center',fontsize=7.3,color=P)
# actions: trajectory
t=np.linspace(0,1,16); xs=78+16*t; ys=12+7*np.sin(t*2.6)
ax.plot(xs,ys,color=O,lw=2); ax.scatter(xs,ys,s=12,c=O,zorder=3); ax.annotate('',xy=(xs[-1]+.8,ys[-1]-.3),xytext=(xs[-2],ys[-2]),arrowprops=dict(arrowstyle='->',color=O,lw=2))
ax.text(86,26,'action chunk',ha='center',fontsize=9); ax.text(86,5.2,'run 8, then replan',ha='center',fontsize=7.5,color='#8a5a00',va='top')
for a,b in [(14.5,16.6),(29.4,31.6),(42.3,44.6),(58.2,60.6),(74,77.4)]: ax.annotate('',xy=(b,16),xytext=(a,16),arrowprops=dict(arrowstyle='->',color='#333',lw=1.4))
ax.text(100.5,16,'47 ms\nper\ndecision',ha='center',va='center',fontsize=9,weight='bold')
plt.savefig('../final/fig/en_model.png',dpi=200,bbox_inches='tight'); print('ok')
