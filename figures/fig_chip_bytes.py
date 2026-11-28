# Hailo-8L latency follows model bytes, not compute: our encoders (batch-1 latency, chip_check.py) + Model Zoo HEFs (1/FPS, cost study).
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,BLUE,ORANGE='#222','#666','#0072B2','#E69F00'
# name, ms/frame, HEF MB, GMAC, ours?
D=[('x4d distilled (ours)',9.92,21.2,4.4,1),('rn50x4 (ours)',57.2,95.4,11.79,1),('rn50sp (ours)',20.52,37.0,5.37,1),('rn50l3 (ours)',8.88,16.9,4.21,1),('rn50s160 (ours)',19.92,36.1,2.74,1),
   ('ViT-Tiny',1e3/49.8,25.0,1.16,0),('ResNet-50',1e3/47.6,45.1,4.09,0),('ViT-Small',1e3/27.2,55.5,4.42,0),('CLIP RN50',1e3/28.0,57.5,6.1,0),('CLIP RN50x4',1e3/12.3,124.2,21.24,0),('MobileNetV2',1e3/1739,8.6,0.30,0)]
OFF={2:{'x4d distilled (ours)':(7,7),'rn50l3 (ours)':(6,-10),'rn50x4 (ours)':(6,-6),'rn50sp (ours)':(6,8),'rn50s160 (ours)':(-6,-9),'ViT-Small':(-6,6),'CLIP RN50':(6,-4),'ViT-Tiny':(-6,0),'CLIP RN50x4':(-6,8)},
     3:{'x4d distilled (ours)':(-7,10),'rn50l3 (ours)':(7,-9),'rn50x4 (ours)':(-6,8),'rn50sp (ours)':(6,0),'rn50s160 (ours)':(-6,-9),'ResNet-50':(-4,10),'ViT-Small':(-6,8),'CLIP RN50':(6,-6),'CLIP RN50x4':(-6,8)}}
fig,ax=plt.subplots(1,2,figsize=(10.5,3.9),sharey=True)
for a,j,xl in [(ax[0],2,'compiled model size (HEF, MB)'),(ax[1],3,'compute (GMAC per frame)')]:
    big=[d for d in D if d[0]!='MobileNetV2']; x=np.log([d[j] for d in big]); y=np.log([d[1] for d in big]); r=np.corrcoef(x,y)[0,1]
    for d in D:
        a.scatter(d[j],d[1],s=55 if d[4] else 40,color=BLUE if d[4] else ORANGE,zorder=3,edgecolor='white',lw=1)
        o=OFF[j].get(d[0],(6,0)); a.annotate(d[0],(d[j],d[1]),xytext=o,textcoords='offset points',fontsize=7.5,color=INK,ha='left' if o[0]>=0 else 'right',va='center')
    a.set(xscale='log',yscale='log',xlabel=xl,title=f'log-log correlation r = {r:.2f} (without MobileNetV2)')
    a.spines[['top','right']].set_visible(False); a.grid(color='#e8e8e8',lw=.6,which='both'); a.set_axisbelow(True)
ax[0].set_ylabel('ms per frame on Hailo-8L')
ax[0].annotate('fits on the chip:\nno weight reloading',(8.6,0.58),(11,2.0),fontsize=7.5,color=MUTE,arrowprops=dict(arrowstyle='->',color=MUTE,lw=.8))
ax[1].annotate('',(2.74,19.92),(5.37,20.52),arrowprops=dict(arrowstyle='->',color=BLUE,lw=1.2))
ax[1].text(1.25,6.5,'half the compute,\nsame time',fontsize=7.5,color=BLUE)
ax[0].annotate('',(16.9,8.88),(37.0,20.52),arrowprops=dict(arrowstyle='->',color=BLUE,lw=1.2))
ax[0].text(14,15.5,'−55% bytes,\n−57% time',fontsize=7.5,color=BLUE,ha='right')
ax[0].scatter([],[],color=BLUE,label='our encoders (batch-1 latency)'); ax[0].scatter([],[],color=ORANGE,label='Hailo Model Zoo (1 / FPS)'); ax[0].legend(frameon=False,fontsize=8,loc='upper left')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/chip_bytes.png',dpi=150); print('ok')
