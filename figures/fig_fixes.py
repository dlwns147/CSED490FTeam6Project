# DAgger under the perturbation (pi0.5 labels the student's own perturbed states), equal-data control = clean extra round (dagger3).
# (a) P-LR Object, 8 cm shift: g240 lr_pro8 / d3_pro8 (n=100); dagger2 48.0, pi0.5 78.0 (P-PRO).
# (b) P-DD Object, 6 cm jump: g242 jdOb_jmp / d3Ob_jmp, g248 jdmOb_jmp (50% jump episodes) (n=200); dagger2 62.0, pi0.5 84.0 (g234).
# (c) 10 cm/s belt vs dagger3: lr +1.0 [-2.5,+4.5] (g240); jdm -2.0 [-5.5,+1.5] (g248); jd -4.0 [-7.5,-0.5] (g242). Rule: lower bound > -5.
# All brackets from cmp.py. Made 2026-11-28 00:50 UTC; jdm added 03:45 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
G='#999'; Gr='#009E73'; P='#CC79A7'; L='#7FCEB5'
def wil(p,n):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,ax=plt.subplots(1,3,figsize=(14,4.3),gridspec_kw={'width_ratios':[1,1.2,.85]})
for a,(t,lab,v,col,n,d) in zip(ax[:2],[
  ('(a) Object, target shifted 8 cm',['ours\nbefore','+ clean\nround','+ shifted\nround','π0.5\n(teacher)'],[48,46,76,78],[G,G,Gr,P],100,'+30.0 [+15, +43]'),
  ('(b) Object, target jumps 6 cm',['ours\nbefore','+ clean\nround','+ half-jump\nround','+ jump\nround','π0.5\n(teacher)'],[62,70.5,78.5,89.5,84],[G,G,L,Gr,P],200,'+19.0 [+11, +28]')]):
    for i,(vi,c) in enumerate(zip(v,col)):
        a.bar(i,vi,.66,color=c); lo,hi=wil(vi,n); a.plot([i,i],[vi-lo,vi+hi],color='#333',lw=1); a.text(i,vi+hi+1.5,f'{vi:g}',ha='center',fontsize=10)
    j=len(v)-2; y=max(v[1:j+1])+wil(max(v[1:j+1]),n)[1]+9
    a.plot([1,1,j,j],[y-3,y,y,y-3],color='#333',lw=1); a.text((1+j)/2,y+2,d,ha='center',fontsize=9.5,weight='bold')
    a.set(title=t,ylim=(0,114),xticks=range(len(v))); a.set_xticklabels(lab,fontsize=9)
ax[0].set_ylabel('success %')
c=ax[2]; R=[('shifted round',1.0,-2.5,4.5),('half-jump round',-2.0,-5.5,1.5),('jump round',-4.0,-7.5,-0.5)]
for i,(n,m,lo,hi) in enumerate(R):
    col=Gr if lo>-5 else '#D55E00'; c.plot([lo,hi],[i,i],color=col,lw=3); c.plot(m,i,'o',color=col,ms=9,mec='white'); c.text(m,i+.15,f'{m:+.1f}',ha='center',fontsize=10)
c.axvline(0,color='#333',lw=.8); c.axvline(-5,color='#D55E00',ls='--',lw=1); c.text(-5.2,2.5,'limit',ha='right',fontsize=8.5,color='#D55E00')
c.set(xlim=(-10,7),ylim=(-.6,2.8),yticks=[0,1,2],title='(c) cost on the normal belt',xlabel='points vs. clean round'); c.set_yticklabels([r[0] for r in R],fontsize=9)
for a in ax: a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/fixes.png',dpi=150); print('ok')
