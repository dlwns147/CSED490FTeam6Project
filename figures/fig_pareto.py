# Speed vs. success on moving objects for the encoders on the real Hailo-8L (mean of 3 fine-tuning seeds, 3 moving cells, n=900 per point).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,BLUE,ORANGE,GREEN='#222','#666','#0072B2','#E69F00','#009E73'
P=[('ResNet-50 (deployed)',20.5,44.7,55.1,BLUE),('ResNet-50x4',57.2,53.3,60.2,ORANGE),('final student (noise-trained,\nown self-imitation, 3 seeds)',9.9,None,60.4,GREEN),('MobileNetV2 student (1 seed)',5.4,None,55.7,'#CC79A7')]
fig,ax=plt.subplots(figsize=(6.8,3.9))
for n,ms,b,a,c in P:
    if b is not None:
        ax.annotate('',(ms,a),(ms,b),arrowprops=dict(arrowstyle='->',color=c,lw=1.2,alpha=.6)); ax.scatter([ms],[b],s=45,facecolor='white',edgecolor=c,lw=1.5,zorder=3)
    ax.scatter([ms],[a],s=80,color=c,zorder=4); ax.text(ms*1.07,a,f'{n}\n{ms:.1f} ms, {a:.0f}%',fontsize=8.5,color=INK,va='center')
ax.text(21.5,46.5,'before self-imitation (open circles)',fontsize=7.5,color=MUTE)
ax.set(xscale='log',xlim=(3.5,110),ylim=(40,66),xlabel='ms per camera frame on the Hailo-8L (log scale)',ylabel='success on moving objects (%)',
       title='Final student: ResNet-50x4-level success at 1/6 of its chip time')
ax.set_xticks([5,10,20,50,100]); ax.set_xticklabels(['5','10','20','50','100'])
ax.spines[['top','right']].set_visible(False); ax.grid(color='#e8e8e8',lw=.6); ax.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/pareto.png',dpi=150); print('ok')
