# Independent review 2026-11-21 (items 2, 3, 5, 6): re-analysis of the headline baseline comparisons from existing JSONs.
#  - clusters = task x placement (init0), with BOTH belt-seed sets nested inside one cluster (8-seed pooling no longer counts 80 clusters)
#  - three exclusion rules: none / per-arm t_lift<30 (as before) / union (drop an episode if any arm, incl. any of ours' seeds, excluded it)
#  - ours per training seed (s0 = shipped) and pooled over the 3 seeds
#  - ours without self-imitation (g91, original seeds only) vs. TurboVLA delay 7
import json,glob,os,collections,numpy as np
R='/SSD/dl_imp_vla/rt/'; INIT={1000:0,2000:5,3000:10,4000:15,5000:0,6000:5,7000:10,8000:15}
def eps(f):  # {ep: (ok, excluded)}
    return {r['ep']:(bool(r['ok']),r['t_lift'] is not None and r['t_lift']<30) for r in json.load(open(f))['rows']}
def files(pat):  # {(seedset, init0, task): path}
    D={}
    for f in glob.glob(R+pat):
        sc,t=f.split('_sc')[1].split('_t'); t=int(t.split('.')[0]); sc=int(sc); D[(sc,INIT[sc],t)]=f
    return D
OURS={'orig':lambda cell,s:f'g69/_{cell}_s{s}_sc*_t*.json','fresh':lambda cell,s:f'g94/ours_{cell}_s{s}_sc*_t*.json'}
BASE={'TurboVLA d8':{'orig':'g92/hailo_sync_{c}_sc*_t*.json','fresh':'g96/turbo8_{c}_sc*_t*.json'},
      'TurboVLA d7':{'orig':'g95/turbo_sync7_{c}_sc*_t*.json','fresh':'g102/turbo_sync7_{c}_sc*_t*.json'},
      'SmolVLA d0':{'orig':'g67/policysmolvlad0modesyncE1_{c}_s0_sc*_t*.json','fresh':'g96/smol_{c}_sc*_t*.json'},
      'MINERVA d2':{'orig':'g88/d2_{c}_sc*_t*.json','fresh':'g94/minerva_{c}_sc*_t*.json'}}
def cluster_rows(bname,cell,sets,seeds,rule,ours_pat=None):
    C=collections.defaultdict(lambda:[0,0,0,0])  # key (init0, task): ours ok, ours n, base ok, base n
    for st in sets:
        B=files(BASE[bname][st].format(c=cell)) if bname else None
        O=[files((ours_pat or OURS[st])(cell,s)) for s in seeds]
        for k,bf in B.items():
            if not all(k in o for o in O): continue
            be=eps(bf); oe=[eps(o[k]) for o in O]
            for ep,(bok,bex) in be.items():
                if not all(ep in x for x in oe): continue
                uni=bex or any(x[ep][1] for x in oe)
                if rule=='union' and uni: continue
                c=C[(k[1],k[2])]
                for x in oe:
                    if rule=='per_arm' and x[ep][1]: pass
                    else: c[0]+=x[ep][0]; c[1]+=1
                if not (rule=='per_arm' and bex): c[2]+=bok; c[3]+=1
    return np.array(list(C.values()),float)
def boot(P,rng):
    d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
    B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(5000)]; return d(P),np.percentile(B,2.5),np.percentile(B,97.5)
out=[]
for bname in BASE:
    for cell in ['tri_v5','rand_v10']:
        for sets in [('orig',),('fresh',),('orig','fresh')]:
            for seeds,sl in [((0,1,2),'3 seeds'),((0,),'s0 (shipped)'),((1,),'s1'),((2,),'s2')]:
                for rule in ['per_arm','none','union']:
                    if sl!='3 seeds' and rule!='per_arm': continue
                    P=cluster_rows(bname,cell,sets,seeds,rule)
                    if len(P)<5: continue
                    d,lo,hi=boot(P,np.random.default_rng(0))
                    out.append(dict(base=bname,cell=cell,sets='+'.join(sets),ours=sl,rule=rule,clusters=len(P),ours_rate=100*P[:,0].sum()/P[:,1].sum(),base_rate=100*P[:,2].sum()/P[:,3].sum(),diff=d,lo=lo,hi=hi))
                    print(f"{bname:11s} {cell:8s} {'+'.join(sets):10s} {sl:13s} {rule:7s} cl {len(P):2d}  ours {out[-1]['ours_rate']:5.1f} base {out[-1]['base_rate']:5.1f}  {d:+5.1f} [{lo:+5.1f}, {hi:+5.1f}]",flush=True)
# item 3: ours WITHOUT self-imitation (g91, seed 0, original belt seeds) vs. TurboVLA d7 / d8
for bname in ['TurboVLA d7','TurboVLA d8']:
    for cell in ['tri_v5','rand_v10']:
        for rule in ['per_arm','none']:
            P=cluster_rows(bname,cell,('orig',),(0,),rule,ours_pat=lambda c,s:f'g91/_{c}_s{s}_sc*_t*.json')
            d,lo,hi=boot(P,np.random.default_rng(0))
            out.append(dict(base=bname,cell=cell,sets='orig',ours='no-SI s0',rule=rule,clusters=len(P),diff=d,lo=lo,hi=hi))
            print(f"NO-SI vs {bname} {cell} {rule}: {d:+.1f} [{lo:+.1f}, {hi:+.1f}] (cl {len(P)})")
json.dump(out,open(R+'c1_review.json','w'),indent=1)
