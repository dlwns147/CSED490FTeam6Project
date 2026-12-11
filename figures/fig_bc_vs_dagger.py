# Dec 1 2026 13:30 UTC, from QUEUE verdicts (paired bootstrap / task-cluster bootstrap):
# (a) DAgger - BC-from-perturbed-teacher: viewpoint P-BCVP -7 [-19,+5]; layout P-BCLR +11 [-2,+23]; appearance P-BCAPP -10 [-20,-1.7];
#     LIBERO-10 all-family P-BCDAG (DAgger round vs same-size teacher round) 0 [-9.5,+8.6]. External model: TurboVLA-BC - TurboVLA +28.6 [+18.1,+39.0] vs ours +30.5 [+20,+41].
# (b) LIBERO-10 interventions vs BCall 57.1 (pi0.5 81.0): width2048 +6.7 [-1.9,15.2], 8 blocks +5.7 [-1.9,13.3], +DAgger round +4.8 [-3.8,13.3],
#     +teacher round +4.8 [-4.8,14.3], stage memory +4.8 [-3.8,13.3], pi0.5 vision features +4.8 [-4.8,15.2] (vs its own base 61.0). gap = 23.8.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
K='#333'; G='#999'; Gr='#009E73'; B='#0072B2'; Rd='#D55E00'; P='#CC79A7'
fig,(a,b)=plt.subplots(1,2,figsize=(12.5,4.2),gridspec_kw={'width_ratios':[1,1.1]})
A=[('camera turned 30°',-7,-19,5),('object moved 8 cm',11,-2,23),('noise + background',-10,-20,-1.7),('LIBERO-10, all 7 families',0,-9.5,8.6)]
for i,(n,m,lo,hi) in enumerate(A):
    y=len(A)-1-i; c=Rd if hi<0 else (Gr if lo>0 else G)
    a.plot([lo,hi],[y,y],color=c,lw=2.4); a.plot(m,y,'o',color=c,ms=9,mec='white'); a.text(26,y,f'{m:+g}'.replace('-','−'),va='center',fontsize=9.5,weight='bold',color=c)
a.axvline(0,color=K,lw=.8); a.set(yticks=range(len(A)),xlim=(-25,32),xlabel='DAgger − copying π0.5\'s own perturbed runs (success points)',
  title='(a) Collecting on the student\'s own states never helped')
a.set_yticklabels([r[0] for r in A][::-1]); a.text(-24,-.85,'◀ copying is better',fontsize=8.5,color=Rd); a.text(31,-.85,'DAgger is better ▶',fontsize=8.5,color=Gr,ha='right')
L=[('head 3.4× wider',6.7,-1.9,15.2),('head 2× deeper',5.7,-1.9,13.3),('+ a DAgger round',4.8,-3.8,13.3),('+ a teacher round',4.8,-4.8,14.3),('+ stage memory',4.8,-3.8,13.3),('π0.5\'s own vision',4.8,-4.8,15.2)]
for i,(n,m,lo,hi) in enumerate(L):
    y=len(L)-1-i; b.plot([lo,hi],[y,y],color=G,lw=2.4); b.plot(m,y,'o',color=B,ms=9,mec='white'); b.text(hi+.8,y,f'{m:+.1f}',va='center',fontsize=9,color=B)
b.axvline(0,color=K,lw=.8); b.axvline(23.8,color=P,ls='--',lw=1.4); b.text(23.3,len(L)-.6,'gap to π0.5\n(57 → 81)',color=P,fontsize=8.5,ha='right')
b.set(yticks=range(len(L)),xlim=(-7,27),ylim=(-.6,len(L)-.2),xlabel='gain on LIBERO-10 (success points, 105 tasks)',title='(b) Long tasks: every fix gives ~+5, none closes the gap')
b.set_yticklabels([r[0] for r in L][::-1])
for z in (a,b): z.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/bc_vs_dagger.png',dpi=150); print('ok')
