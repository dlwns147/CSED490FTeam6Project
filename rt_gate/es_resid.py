# Q21: evolution strategies (antithetic, common random numbers) on a linear residual over the policy's own keypoints and state,
# trained with the true task reward (success) at random 10 cm/s, board delay 2, on top of the frozen si3v seed-0 policy.
#   python es_resid.py OUTDIR [iters] [pairs] [eps]
import os,sys,json,glob,subprocess,time,numpy as np
OUT=sys.argv[1]; IT=int(sys.argv[2]) if len(sys.argv)>2 else 25; NP=int(sys.argv[3]) if len(sys.argv)>3 else 24; EP=int(sys.argv[4]) if len(sys.argv)>4 else 6
D=4*265; SIG=0.01; LR=0.02; os.makedirs(OUT,exist_ok=True); rng=np.random.default_rng(0)
th=np.load(f'{OUT}/theta.npy') if os.path.exists(f'{OUT}/theta.npy') else np.zeros(D,np.float32); it0=len(glob.glob(f'{OUT}/it*/'))
m=np.zeros(D); v=np.zeros(D); B1,B2=0.9,0.999   # Adam on the ES gradient
RUN='RUN=\'/SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1\''
def fit(f):
    if not os.path.exists(f): return None
    R=json.load(open(f))['rows']; return float(np.mean([r['ok'] for r in R])) if R else None
for it in range(it0,it0+IT):
    W=f'{OUT}/it{it:03d}'; os.makedirs(W,exist_ok=True); E=rng.standard_normal((NP,D)).astype(np.float32); J=[]
    for k in range(NP):
        task=int(rng.integers(10)); seed=int(rng.integers(20000,90000)); i0=int(rng.integers(20,45))   # training placements 20-49 (evaluation uses 0-19)
        for sg,nm in ((1,'p'),(-1,'m')):
            np.save(f'{W}/{nm}{k}.npy',(th+sg*SIG*E[k]).astype(np.float32))
            J.append(f'--policy sp --ckpt si3v_x4dn3.pt --resid {W}/{nm}{k}.npy --belt rand --v 10 --E 8 --d 2 --mode async --nfe 4 --rel 0.03 --task {task} --eps {EP} --seed {seed} --init0 {i0} --dev cuda:{len(J)%4} --out {W}/{nm}{k}.json')
    open(f'{W}/jobs','w').write('\n'.join(J)+'\n'); t0=time.time()
    subprocess.run(['bash','-c',f'{RUN}; xargs -P {2*NP} -L 1 sh -c "$RUN" _ < {W}/jobs'])
    F=[(fit(f'{W}/p{k}.json'),fit(f'{W}/m{k}.json')) for k in range(NP)]; ok=[k for k,(a,b) in enumerate(F) if a is not None and b is not None]
    d=np.array([F[k][0]-F[k][1] for k in ok]); g=(d[:,None]*E[ok]).mean(0)/SIG   # ascent direction
    m=B1*m+(1-B1)*g; v=B2*v+(1-B2)*g*g; t=it-it0+1; th=th+LR*(m/(1-B1**t))/(np.sqrt(v/(1-B2**t))+1e-8)
    np.save(f'{OUT}/theta.npy',th.astype(np.float32)); np.save(f'{W}/theta_after.npy',th.astype(np.float32))
    mean=float(np.mean([x for k in ok for x in F[k]]))
    rec=dict(it=it,pairs=len(ok),mean_success=round(mean,3),mean_abs_diff=round(float(np.abs(d).mean()),3),theta_norm=round(float(np.linalg.norm(th)),3),secs=round(time.time()-t0))
    open(f'{OUT}/log.jsonl','a').write(json.dumps(rec)+'\n'); print(rec,flush=True)
open(f'{OUT}/done','w').write(time.strftime('%Y-%m-%d %H:%M UTC',time.gmtime()))
