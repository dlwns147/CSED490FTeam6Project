# Final recipe vs. teacher and deployed encoder, clean and with 2% camera noise. 3 self-imitation seeds where available.
import json,glob,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTE='#222','#666'
def pool(ps):
    k=n=0
    for p in ps:
        for f in glob.glob(f'/SSD/dl_imp_vla/rt/{p}'):
            for x in json.load(open(f))['rows']:
                if x['t_lift'] is not None and x['t_lift']<30: continue
                k+=x['ok']; n+=1
    p=k/max(n,1); return 100*p,100*1.96*np.sqrt(p*(1-p)/max(n,1))
S=lambda pats,c:[q.format(c=c) for q in pats]
rows=[('deployed ResNet-50 (20.5 ms/frame)','#9a9a9a',['g10/spsi_{c}_s*_t*.json','g23/si_r1_s2_{c}_s*_t*.json'],['g41/sp_n0.02_{c}_s*_t*.json'],['g48/sp_blur_{c}_s*_t*.json']),
      ('teacher ResNet-50x4 (57.2 ms)','#E69F00',['g14/rn50x4si_{c}_s*_t*.json','g23/si_rn50x4_r1_s1_{c}_s*_t*.json','g23/si_rn50x4_r1_s2_{c}_s*_t*.json'],['g41/x4_n0.02_{c}_s*_t*.json'],['g48/x4_blur_{c}_s*_t*.json']),
      ('plain student (9.9 ms)','#56B4E9',['g26/x4d_{c}_s*_t*.json','g27/x4d_s1_{c}_s*_t*.json','g27/x4d_s2_{c}_s*_t*.json'],['g41/x4d_n0.02_{c}_s*_t*.json'],[]),
      ('noise-trained student + own self-imitation (9.6 ms)','#009E73',['g44/x4dn3si_n0_{c}_s*_t*.json','g46/x4dn3si_s1_n0_{c}_s*_t*.json','g46/x4dn3si_s2_n0_{c}_s*_t*.json'],['g44/x4dn3si_n0.02_{c}_s*_t*.json','g46/x4dn3si_s1_n0.02_{c}_s*_t*.json','g46/x4dn3si_s2_n0.02_{c}_s*_t*.json'],['g48/final_blur_{c}_s*_t*.json','g57/n3si_s1_blur_{c}_s[12]000_t*.json','g57/n3si_s2_blur_{c}_s[12]000_t*.json']),
      ('mild-blur-trained student + own self-imitation (not adopted; same size, not timed on chip)','#005A3C',['g56/b1si_s*_clean_{c}_s[12]000_t*.json'],['g56/b1si_s*_noise_{c}_s[12]000_t*.json'],['g56/b1si_s*_blur_{c}_s[12]000_t*.json'])]
cols=[('clean\nstill','tri_v0',0),('clean\n5 cm/s random','rand_v5',0),('clean\n10 cm/s random','rand_v10',0),('2% noise\nstill','tri_v0',1),('2% noise\n5 cm/s random','rand_v5',1),('blur 1.5 px\nstill','tri_v0',2),('blur 1.5 px\n5 cm/s random','rand_v5',2)]
fig,ax=plt.subplots(figsize=(14,4.4)); w=.16
for j,(nm,col,clean,noisy,blurry) in enumerate(rows):
    for i,(lab,c,nz) in enumerate(cols):
        src=[clean,noisy,blurry][nz]
        if not src: continue
        m,e=pool(S(src,c)); x=i+(j-2)*w
        ax.bar(x,m,w-.025,color=col,label=nm if i==0 else None); ax.errorbar(x,m,yerr=e,color=INK,lw=.7,capsize=1.5); ax.text(x,m+e+1.2,f'{m:.0f}',ha='center',fontsize=7.5,color=INK)
ax.axvline(2.5,color='#cccccc',lw=1); ax.axvline(4.5,color='#cccccc',lw=1)
ax.set(xticks=range(7),xticklabels=[l for l,_,_ in cols],ylim=(0,120),ylabel='success (%)',title='Students at 1/6 of the teacher\'s chip time: teacher-level on clean frames, far more robust to camera noise and blur')
ax.legend(frameon=False,fontsize=7.5,ncol=3,loc='upper center',bbox_to_anchor=(0.5,1.0)); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e8e8e8',lw=.6); ax.set_axisbelow(True)
fig.text(0.01,0.01,'Students: 3 self-imitation seeds pooled (clean, noise, blur); teacher/deployed: 2-3 seeds clean, 1 seed noise/blur; scene seeds 1000/2000; 95% CI; belt-collision episodes excluded',fontsize=7,color=MUTE)
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/final.png',dpi=150); print('ok')
