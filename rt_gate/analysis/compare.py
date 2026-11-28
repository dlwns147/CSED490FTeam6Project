# Generic paired comparison (LOOP 4d.3 / C25 / C26 conventions): arm A vs. arm B, each a glob prefix under /SSD/dl_imp_vla/rt
# (files PREFIX_sc<seed>_t<task>.json; a '?' in A pools e.g. training seeds inside one cluster). Clusters = (init0 scene, task),
# with every belt-seed set nested inside its cluster. Reports both arms' rates, A - B with a 95% cluster-bootstrap CI, under three
# exclusion rules (per arm / none / union), and each arm's exclusion rate. Only clusters complete in both arms are used.
#   python compare.py 'g110/si3v_ax0_rand_v5_s?' 'g110/nosi_ax0_rand_v5_s0'
import json,glob,sys,collections,numpy as np
R='/SSD/dl_imp_vla/rt/'; INIT={s:i for i,s in enumerate([1000,2000,3000,4000])}
def init0(sc): return {0:0,1:5,2:10,3:15}[((sc//1000)-1)%4]
def load(prefix):
    D=collections.defaultdict(list)  # (init0, task, seedset) -> list of files; PREFIX may be comma-separated (e.g. original + fresh-seed dirs)
    for f in [f for p_ in prefix.split(',') for f in glob.glob(R+p_+'_sc*_t*.json')]:
        sc,t=f.split('_sc')[-1].split('_t'); sc=int(sc); t=int(t.split('.')[0]); D[(init0(sc),t,sc)].append(f)
    return D
def eps(f): return {r['ep']:(int(r['ok']),r['t_lift'] is not None and r['t_lift']<30) for r in json.load(open(f))['rows']}
def main(a,b,nb=5000):
    A,B=load(a),load(b); keys=sorted(set(A)&set(B)); C=collections.defaultdict(lambda:{r:[0,0,0,0] for r in ('per_arm','none','union')}); ex=[[0,0],[0,0]]
    for k in keys:
        ea=[eps(f) for f in A[k]]; eb=[eps(f) for f in B[k]]
        for ep in set.intersection(*[set(x) for x in ea+eb]):
            uni=any(x[ep][1] for x in ea+eb)
            for x in ea: ex[0][0]+=x[ep][1]; ex[0][1]+=1
            for x in eb: ex[1][0]+=x[ep][1]; ex[1][1]+=1
            for rule in ('per_arm','none','union'):
                c=C[(k[0],k[1])][rule]
                if rule=='union' and uni: continue
                for x in ea:
                    if not (rule=='per_arm' and x[ep][1]): c[0]+=x[ep][0]; c[1]+=1
                for x in eb:
                    if not (rule=='per_arm' and x[ep][1]): c[2]+=x[ep][0]; c[3]+=1
    print(f'{a}  vs  {b}: {len(C)} clusters ({len(keys)} cluster x seed-set cells); exclusion rate A {100*ex[0][0]/max(ex[0][1],1):.1f}%  B {100*ex[1][0]/max(ex[1][1],1):.1f}%')
    out={}
    for rule in ('per_arm','none','union'):
        P=np.array([C[k][rule] for k in C],float); P=P[(P[:,1]>0)&(P[:,3]>0)]
        if not len(P): continue
        d=lambda X:100*(X[:,0].sum()/X[:,1].sum()-X[:,2].sum()/X[:,3].sum()); rng=np.random.default_rng(0)
        bs=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(nb)]; lo,hi=np.percentile(bs,[2.5,97.5])
        out[rule]=dict(A=100*P[:,0].sum()/P[:,1].sum(),B=100*P[:,2].sum()/P[:,3].sum(),diff=d(P),lo=lo,hi=hi,nA=int(P[:,1].sum()),nB=int(P[:,3].sum()))
        o=out[rule]; print(f"  {rule:7s}: A {o['A']:5.1f} (n {o['nA']})  B {o['B']:5.1f} (n {o['nB']})  A-B {o['diff']:+5.1f} [{lo:+5.1f}, {hi:+5.1f}]")
    return out
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
