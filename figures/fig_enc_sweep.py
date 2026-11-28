# Encoder sweep (g11): success vs. belt speed for each encoder, pooled over delays 1/2/4 steps (delay had no visible effect).
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE='#222','#666'
E=[('rn50x4','ResNet-50x4, 57 ms','#E69F00'),('rn50s160','ResNet-50 160 px, 5×5, 20 ms','#009E73'),('rn50sp','ResNet-50, 7×7, 21 ms (deployed)','#0072B2'),('rn50l3','ResNet-50 to layer 3, 14×14, 9 ms','#D55E00')]
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return p,c-h,c+h
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.9),gridspec_kw=dict(width_ratios=[1.5,1]))
for j,(e,lab,c) in enumerate(E):
    P=[];
    for v in (0,5,10):
        k=n=0
        for f in glob.glob(f'/SSD/dl_imp_vla/rt/g11/{e}_d*_v{v}_t*.json'):
            for r in json.load(open(f))['rows']: k+=r['ok']; n+=1
        P.append(wil(k,n))
    x=np.array([0,5,10])+(j-1.5)*0.18; y=[p[0]*100 for p in P]
    a.errorbar(x,y,yerr=[[ (p[0]-p[1])*100 for p in P],[(p[2]-p[0])*100 for p in P]],color=c,lw=2,marker='o',ms=6,capsize=2,label=lab)
a.set(xticks=[0,5,10],xlabel='belt speed (cm/s)',ylabel='success (%)',ylim=(0,100),title='Success vs. speed, pooled over delays 1, 2, 4 (n=150, 95% CI)')
a.legend(frameon=False,fontsize=8,loc='lower left')
for e,lab,c in E:
    for v,m in [(0,'o'),(5,'s'),(10,'^')]:
        y=[]
        for d in (1,2,4):
            k=n=0
            for f in glob.glob(f'/SSD/dl_imp_vla/rt/g11/{e}_d{d}_v{v}_t*.json'):
                for r in json.load(open(f))['rows']: k+=r['ok']; n+=1
            y.append(100*k/n)
        b.plot([1,2,4],y,color=c,marker=m,lw=1,ms=4,alpha=.85)
b.set(xticks=[1,2,4],xticklabels=['1\n(50 ms)','2\n(100 ms)','4\n(200 ms)'],xlabel='delay (control steps)',ylim=(0,100),title='Delays up to 200 ms barely matter\n(lines: encoder × speed; n=50 each)')
b.text(4.1,85,'still',fontsize=8,color=MUTE); b.text(4.1,57,'5 cm/s',fontsize=8,color=MUTE); b.text(4.1,25,'10 cm/s',fontsize=8,color=MUTE)
for x in (a,b): x.spines[['top','right']].set_visible(False); x.grid(axis='y',color='#e8e8e8',lw=.6); x.set_axisbelow(True)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/enc_sweep.png',dpi=150); print('ok')
