# Proposal 2.2: each optimisation step, measured on the Pi.
# (a) time per decision: TurboVLA 216M on the Pi CPU 1.18 s; with its vision on the Hailo 0.34 s (timing; its int8 output is broken);
#     ours (small CNN on the NPU + 8.7M head on the CPU) 47 ms; 4x smaller head (2.2M) 32.4 ms (Q-Pi6/7). 50 ms = control step.
# (b) success on the real Pi, before -> after (PI_RESULTS.md): DAgger vs demo-only Spatial 52.0->61.5, Object 63.0->83.0, Goal 44.2->65.0, LIBERO-10 52.0->69.0;
#     camera 30deg fixed-camera head 79->94 (Q-Pi10); object moved 8 cm dagger2 45->78 (Q-Pi16).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
B='#0072B2'; Gr='#009E73'; G='#999'; P='#CC79A7'
fig,(a,b)=plt.subplots(1,2,figsize=(10.5,3.3),gridspec_kw={'width_ratios':[1,1.15]})
st=['TurboVLA\non the CPU','its vision\non the NPU','our small\nCNN + MLP','4× smaller\nhead']; t=[1180,340,47,32.4]
c=[G,G,B,B]
a.plot(range(4),t,color='#bbb',lw=1.5,zorder=1)
for i,(v,cc) in enumerate(zip(t,c)):
    a.scatter(i,v,s=90,color=cc,zorder=3,edgecolors='white')
    lab=f'{v/1000:.2f} s' if v>=1000 else f'{v:g} ms'
    a.text(i,v*1.45,lab,ha='center',fontsize=9,weight='bold',color=cc) if v>100 else a.text(i,v*.72,lab,ha='center',va='top',fontsize=9,weight='bold',color=cc)
a.axhline(50,color='#D55E00',ls='--',lw=1); a.text(-.35,50*1.12,'50 ms control step',ha='left',fontsize=8,color='#D55E00')
a.set(yscale='log',ylim=(12,3000),xlim=(-.4,3.5),xticks=range(4),ylabel='time per decision on the Pi',title='(a) faster, step by step')
a.set_xticklabels(st,fontsize=8); a.set_yticks([20,50,100,300,1000]); a.set_yticklabels(['20 ms','50 ms','0.1 s','0.3 s','1 s'],fontsize=8)
R=[('π0.5 corrects us: Spatial',52.0,61.5),('Object',63.0,83.0),('Goal',44.2,65.0),('LIBERO-10',52.0,69.0),('camera turned 30°',79,94),('object moved 8 cm',45,78)]
for i,(n,x0,x1) in enumerate(R[::-1]):
    b.annotate('',xy=(x1,i),xytext=(x0,i),arrowprops=dict(arrowstyle='->',color=Gr,lw=2.2))
    b.scatter(x0,i,s=45,color=G,zorder=3); b.scatter(x1,i,s=60,color=Gr,zorder=3)
    b.text(x0-1.5,i,f'{x0:g}',ha='right',va='center',fontsize=8,color='#666'); b.text(x1+1.5,i,f'{x1:g}',ha='left',va='center',fontsize=8.5,weight='bold',color=Gr)
b.axhline(1.5,color='#ddd',lw=1)
b.set(xlim=(35,102),ylim=(-.6,5.6),yticks=range(6),xlabel='success % on the real Pi',title='(b) more skilful: before → after')
b.set_yticklabels([r[0] for r in R[::-1]],fontsize=8.5)
for z in (a,b): z.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('fig_steps.png',dpi=200,bbox_inches='tight'); print('ok')
