# Proposal: architecture of the on-board policy (shapes from rt_gate/pi_sp_e2e.py SpPolicy; encoder x4dn3 from PART2 2c; head width 512 = deployed).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
Gr='#009E73'; B='#0072B2'; P='#CC79A7'; O='#E69F00'; D='#555'
fig,ax=plt.subplots(figsize=(10.5,3.3)); ax.set(xlim=(0,106),ylim=(-0.5,34)); ax.axis('off')
def box(x,y,w,h,t,c,fs=8,tc='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.3,rounding_size=1',fc=c,ec='none')); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=tc,weight='bold')
def arr(x1,y1,x2,y2,t='',c='#333',ls='-',dy=1.1):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color=c,lw=1.4,ls=ls))
    if t: ax.text((x1+x2)/2,(y1+y2)/2+dy,t,ha='center',fontsize=6.8,color='#333')
ax.add_patch(FancyBboxPatch((14,9.5),17,18,boxstyle='round,pad=0.4,rounding_size=1.5',fc='#EEF5FB',ec=B,lw=1.2,ls='--')); ax.text(22.5,26.2,'Hailo-8L NPU (int8)',ha='center',fontsize=7.5,color=B,weight='bold')
ax.add_patch(FancyBboxPatch((35,0.4),49.5,27.1,boxstyle='round,pad=0.4,rounding_size=1.5',fc='#F1F8F5',ec=Gr,lw=1.2,ls='--')); ax.text(60,26.2,'Pi 5 CPU (NumPy)',ha='center',fontsize=7.5,color=Gr,weight='bold')
box(0.5,13,10,10,'4 images\n2 cameras ×\n2 frames\n224 px',D)
box(15,12,15,11,'CNN encoder\n9.5M\ndistilled from\nCLIP RN50x4\n15.7 ms',B)
box(36,13,12,9,'spatial\nsoftmax\n→ 32 key-\npoints / image',Gr,7.5)
box(52,11,17,13,'flow-matching\nMLP head\n2.2M, width 512\n4 FiLM blocks\n×4 flow steps',Gr)
box(73.5,13,9,9,'16 × 7\naction\nchunk',O)
box(89,13,15,9,'robot arm:\nexecute 8,\nthen replan',D)
box(36,4.8,12,5.2,'robot state\n(8 × 2)',Gr,7)
box(52,1,17,6,'instruction → CLIP text\n(once per episode)',P,7)
arr(11,18,14.6,18); arr(30.4,18,35.6,18); ax.text(33,14.2,'7×7×64',ha='center',fontsize=6.5,color='#333'); arr(48.4,18,51.6,18); arr(48.4,7.5,51.6,13); arr(60.5,7.3,60.5,10.6,'',P); ax.text(62,8.6,'FiLM',fontsize=6.8,color=P)
arr(69.4,17.5,73.1,17.5); arr(82.9,17.5,88.6,17.5)
ax.text(53,31.5,'One decision on the board: 32 ms (encoder 15.7 + head 16.6) — inside the 50 ms control step',ha='center',fontsize=9.5,weight='bold')
plt.savefig('fig_arch.png',dpi=200,bbox_inches='tight'); print('ok')
