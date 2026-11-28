# Success vs. how far the object moves during one decision (10 cm/s random belt, stop-and-think), ours (si3v s0) vs. TurboVLA
# (official stats). Delay d steps = d x 50 ms; displacement = 10 cm/s x d x 0.05 s. Per-arm exclusion; Wilson 95% CI.
# Data: g106/g109a (ours), g104/g107 (TurboVLA). Hollow = cell incomplete (<40 of 40 jobs). Computed 2026-11-21 16:00 UTC.
import json,glob,math; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/SSD/dl_imp_vla/rt/'
def rate(pat):
    k=n=0; fs=glob.glob(R+pat+'_sc*_t*.json')
    for f in fs:
        for r in json.load(open(f))['rows']:
            if not (r['t_lift'] is not None and r['t_lift']<30): n+=1; k+=int(r['ok'])
    return k,n,len(fs)
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return 100*p,100*(c-h),100*(c+h)
S={'ours (21.5M, 45 ms on the Pi)':('#0072B2','o',{2:'g109a/sync2',4:'g106/sync4',8:'g106/sync8',12:'g109a/sync12',16:'g106/sync16',24:'g106/sync24'},'_rand_v10_s0'),
   'TurboVLA (216M)':('#D55E00','s',{7:'g107/st2_sync7',8:'g104/st2_sync8',16:'g107/st2_sync16',24:'g107/st2_sync24'},'_rand_v10')}
fig,ax=plt.subplots(figsize=(7.2,4))
for name,(c,mk,D,suf) in S.items():
    xs=[];ys=[]
    for d in sorted(D):
        k,n,nf=rate(D[d]+suf); 
        if not n: continue
        p,lo,hi=wil(k,n); x=0.5*d; xs.append(x); ys.append(p)
        ax.plot([x,x],[lo,hi],color=c,lw=1.6,alpha=.6)
        full=nf>=40 if 'st2_sync7' not in D[d] else nf>=80
        ax.plot(x,p,mk,color=c,ms=8,mfc=c if full else 'white',mec=c,mew=1.6)
    ax.plot(xs,ys,color=c,lw=2,label=name)
ax.plot(1.0,52.5,'*',color='#0072B2',ms=15,mec='white',label='ours as deployed (keep executing, 8 seeds)')
ax.axvspan(0.45,1.0,color='#e8f1f8'); ax.text(0.72,4,'our Pi\ndelay',ha='center',fontsize=7.5,color='#0072B2')
ax.axvspan(3.3,4.1,color='#fbeee6'); ax.text(3.7,4,'TurboVLA\nfair Pi',ha='center',fontsize=7.5,color='#D55E00')
ax.set(xlabel='object displacement during one decision (cm)  [10 cm/s × delay]',ylabel='success % (stop-and-think)',ylim=(0,70),xlim=(0,12.5))
ax2=ax.secondary_xaxis('top',functions=(lambda x:x/0.5*0.05,lambda t:t/0.05*0.5)); ax2.set_xlabel('decision time (s)',fontsize=8.5)
ax.grid(color='#eee'); ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False,fontsize=9)
fig.suptitle('10 cm/s, stop-and-think: success decays with motion during a decision\n(ours runs 8 actions per pause, TurboVLA 12; with 12 each, they are equal at 0.4 s)',fontsize=9.5)
plt.tight_layout(); plt.savefig('latency_law.png',dpi=150); print('ok')
