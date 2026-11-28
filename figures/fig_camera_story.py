# Camera thread, Spatial, release belt 10 cm/s, async d2, E8, belt seeds 5000-8000, n = 200 per point, no exclusion, paired cluster bootstrap (40 clusters).
# (a) Gaussian stress test (blur 1.5 px + noise 2%): dagger2 g173, dagger3 (clean 3rd round) g177, non-privileged round (pi0.5 also sees the blur) g181, privileged round g176.
# (b) degradations unseen in training, g178: A = blur 0.75 px + noise 4%, B = blur 1.0 px + brightness x0.7.
# (c) physically rendered motion blur (exposure T, 5 sub-frames over interpolated sim states), g179; clean g141 / g176. Made 2026-11-24 18:40 UTC.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; G='#888'; V='#D55E00'; O='#E69F00'
def wil(p,n=200):
    p/=100; z=1.96; c=(p+z*z/2/n)/(1+z*z/n); h=z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return 100*(p-c+h),100*(c+h-p)
fig,(a,b,c)=plt.subplots(1,3,figsize=(15,4.9),gridspec_kw={'width_ratios':[1.25,.8,1]})
A=[('plain DAgger\nhead',26.0,Gr),('+ clean\n3rd round',13.5,G),('+ blurred round,\nπ0.5 sees blur',53.5,O),('+ blurred round,\nπ0.5 sees clean\n(privileged)',62.0,V)]
for i,(n,v,col) in enumerate(A):
    a.bar(i,v,.62,color=col); lo,hi=wil(v); a.plot([i,i],[v-lo,v+hi],color='#333',lw=1); a.text(i+.33,v+1,f'{v:.1f}',fontsize=8.5)
a.axhline(63.5,color=Gr,ls=':',lw=1.3); a.text(-.4,66,'plain head on clean frames: 63.5',fontsize=8,color=Gr)
for (x0,x1,y0,y1,t) in [(0,2,26,53.5,'+27.5 [+16.0, +39.0]\nblurred inputs'),(2,3,53.5,62,'+8.5 [+2.5, +15.0]\nclean-frame labels')]:
    a.annotate('',xy=(x1-.33,y1),xytext=(x0+.33,y0),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
a.text(1.0,40,'+27.5 [+16.0, +39.0]\nfrom blurred inputs',ha='center',fontsize=8,weight='bold')
a.text(2.5,80,'+8.5 [+2.5, +15.0]\nfrom clean-frame labels',ha='center',fontsize=8,weight='bold')
a.set(xticks=range(4),ylim=(0,92),ylabel='success % at 10 cm/s (no exclusion)',title='(a) Stress test (blur 1.5 px + noise 2%)')
a.set_xticklabels([x[0] for x in A],fontsize=7.8)
x=np.arange(2); w=.36
for dx,v,col,lab in [(-w/2,[61.0,50.0],Gr,'plain DAgger head'),(w/2,[62.0,60.0],V,'+ privileged round')]:
    b.bar(x+dx,v,w-.04,color=col,label=lab)
    for xi,vi in zip(x+dx,v): lo,hi=wil(vi); b.plot([xi,xi],[vi-lo,vi+hi],color='#333',lw=1); b.text(xi,vi+hi+1,f'{vi:.0f}',ha='center',fontsize=8)
b.text(0,20,'+1.0 [−4.5, +7.0]',ha='center',fontsize=8,color='white',weight='bold',bbox=dict(fc='#333',ec='none'))
b.text(1,20,'+10.0 [+3.5, +17.0]',ha='center',fontsize=8,color='white',weight='bold',bbox=dict(fc='#333',ec='none'))
b.set(xticks=x,ylim=(0,92),title='(b) Unseen degradations')
b.set_xticklabels(['A: blur 0.75 px\n+ noise 4%','B: blur 1.0 px\n+ dark ×0.7'],fontsize=8); b.legend(fontsize=8,frameon=False,loc='upper left')
T=[0,10,20,40]
c.plot(T,[63.5,61.5,59.0,61.5],'-o',color=Gr,ms=8,lw=2,mec='white',label='plain DAgger head')
c.plot(T,[61.0,61.5,59.0,59.0],'-s',color=V,ms=8,lw=2,mec='white',label='+ privileged round (trained on Gaussian blur)')
for t_,y,s in [(10,61.5,'−2.0'),(20,59.0,'−4.5'),(40,61.5,'−2.0')]: c.text(t_,y+2.2,s,ha='center',fontsize=8,color=Gr)
c.text(20,50,'plain head vs. clean: no exposure hurts by the rule\nprivileged − plain: +0.0 / +0.0 / −2.5 (n.s.)',ha='center',fontsize=8)
c.axhline(26,color=Gr,ls=':',lw=1.2); c.text(1,28,'plain head under the stress test: 26.0',fontsize=8,color=Gr)
c.set(xticks=T,xlim=(-3,43),ylim=(0,92),xlabel='exposure (ms); bowl travel 0 / 1 / 2 / 4 mm',title='(c) Physical motion blur barely hurts')
c.legend(fontsize=7.8,frameon=False,loc='upper left')
for ax in (a,b,c): ax.spines[['top','right']].set_visible(False); ax.grid(color='#eee',axis='y')
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/camera_story.png',dpi=150); print('ok')
