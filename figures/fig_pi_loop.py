# Whole policy on the Raspberry Pi inside the simulation loop (g39) vs. the same policy simulated (g28): latency and success.
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE,BLUE,GREEN,GRAY='#222','#666','#0072B2','#009E73','#9a9a9a'
ms=[];dd=[]
for f in glob.glob('/SSD/dl_imp_vla/rt/g39/*.json'):
    d=json.load(open(f)); ms+=d['pi_ms'] or []
m=np.array(ms); now,head=m[:,0],m[:,2]; tot=now+head
def r(pat):
    R=[x for f in glob.glob(f'/SSD/dl_imp_vla/rt/{pat}') for x in json.load(open(f))['rows']]
    C=[x for x in R if not (x['t_lift'] is not None and x['t_lift']<30)]; k=sum(x['ok'] for x in C); n=len(C); p=k/n
    return 100*p,100*1.96*np.sqrt(p*(1-p)/n),n
fig,(a,b)=plt.subplots(1,2,figsize=(11.5,3.9),gridspec_kw=dict(width_ratios=[1,1.25]))
a.hist(tot,bins=np.arange(25,53,0.5),color=GREEN,alpha=.9)
a.axvline(50,color=INK,lw=1,ls='--'); a.text(49.5,a.get_ylim()[1]*0.9,'one control step\n(50 ms)',ha='right',fontsize=8,color=INK)
a.set(xlabel='time per decision on the Pi (ms)',ylabel='decisions',title=f'{len(tot):,} decisions: median {np.median(tot):.1f} ms, p99 {np.percentile(tot,99):.1f} ms')
a.text(37.5,a.get_ylim()[1]*0.55,f'Hailo, 2 frames: {np.median(now):.1f} ms\nCPU head, 2 flow steps: {np.median(head):.1f} ms',fontsize=8,color=MUTE)
cells=[('tri_v0','still'),('tri_v5','5 cm/s\nback-and-forth'),('rand_v5','5 cm/s\nrandom'),('rand_v10','10 cm/s\nrandom')]; w=.36
for i,(c,lab) in enumerate(cells):
    for j,(pat,col,nm) in enumerate([(f'g39/pi_{c}_s*_t*.json',GREEN,'policy running on the Pi'),(f'g28/x4d_nfe2_{c}_s*_t*.json',GRAY,'same policy, simulated delay')]):
        p,e,n=r(pat); x=i+(j-.5)*w; b.bar(x,p,w-.04,color=col,label=nm if i==0 else None); b.errorbar(x,p,yerr=e,color=INK,lw=.8,capsize=2); b.text(x,p+e+1.5,f'{p:.0f}',ha='center',fontsize=8,color=INK)
b.set(xticks=range(4),xticklabels=[l for _,l in cells],ylim=(0,112),ylabel='success (%)',title='Success matches simulation in every cell')
b.legend(frameon=False,fontsize=8,loc='upper right')
for x in (a,b): x.spines[['top','right']].set_visible(False); x.grid(axis='y',color='#e8e8e8',lw=.6); x.set_axisbelow(True)
fig.text(0.01,0.01,'Distilled ResNet student on the Hailo-8L + rn50x4 self-imitation head in NumPy on the Pi CPU; each plan arrives after the Pi\'s measured compute time; 95% CI; belt-collision episodes excluded',fontsize=7,color=MUTE)
plt.tight_layout(rect=(0,0.04,1,1)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/pi_loop.png',dpi=150); print('ok',len(tot))
