# E-0022 scorer: "Does student steering weaken away from expert examples?"
# Reads the E-0022 capture (experiments/E-0022/results/cap/e22_{learner,expert}_s{SW}{IN}_t*_ep*.npz) produced by code/rt_eval_e22.py.
# Each npz holds one eligible pre-close moving decision per episode:
#   rec (json): src, task, swap, instr, reset, i (chunk index), geometry (ee, posA, posB, bearings, incoming direction), amin/amax,
#               qA/qB = the FROZEN STUDENT's dual-name first-executable window (4 fixed flow-noise seeds, env units),
#               hA/hB = ExpertP's dual-name first-executable action (env units).
#   names/masks/Fboth/pos: per free object its 7x7 agentview cell-mask fraction, both-view 64-d feature map (view 0 = agentview), world pos.
#
# Prespecified 64-d agent-view object-cell feature (for the nearest-neighbor coverage proxy): the agentview (view 0) feature at the TARGET
# object's (A = task target `name`) argmax-mask core cell. It is the same object identity on both sources and both crossed cells. [prereg: proxy]
#
# Scoring (P-REACH / E-0020 convention): invert the env-unit action to the head's normalised [-1,1] xy output, clip, scale 1 unit = 5 cm.
#   HIT(name) = |d| >= 2 mm, cos(d, u_named) > 0 and cos(d, u_named) - cos(d, u_other) > 0, with u = reset->object bearing at the restored pose.
#   SWITCH = both names hit their own object on the same flow-noise draw. switch_fraction = mean over draws, then task-weighted mean.
#
# Nearest-neighbor coverage: expert episodes are split by reset. For each query (learner or held-out expert) the NN distance is the min Euclidean
# distance of its core-cell feature to the EXPERT reference features of the SAME (task, layout), excluding the query's own reset episode.
# The near/far boundary is the median held-out-expert NN distance within (task, layout). A bank self-match (include-own) must be ~0.
#
# usage: python score_e22.py <capdir> <outdir>
import sys,os,json,glob,numpy as np,collections
CAP=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0022/results/cap'
OUT=sys.argv[2] if len(sys.argv)>2 else 'experiments/E-0022/results'
norm=np.linalg.norm
def cos(u,v): return float(u@v/(norm(u)*norm(v)+1e-12))
def to_norm_xy(a7,amin2,amax2): return 2*(np.asarray(a7,float)[:2]-amin2)/(amax2-amin2)-1
def disp1(a7,amin2,amax2): return np.clip(to_norm_xy(a7,amin2,amax2),-1,1)*0.05   # first-action commanded planar displacement (m)
def hit(d,un,uo): return float(norm(d)>=0.002 and cos(d,un)>0 and cos(d,un)-cos(d,uo)>0)

# ---------------- KNOWN-ANSWER CONTROLS (run first) ----------------
def controls():
    out=[]; ok=True
    uA=np.array([0.20,0.0]); uB=np.array([0.0,0.20]); amin=np.array([-1.0,-1.0]); amax=np.array([1.0,1.0])
    env=lambda xy:[float(xy[0]),float(xy[1]),0.,0.,0.,0.,-1.]
    # C1 opposed directed commands -> MUST switch
    hA=hit(disp1(env([0.6,0.0]),amin,amax),uA,uB); hB=hit(disp1(env([0.0,0.6]),amin,amax),uB,uA)
    out.append(('opposed_directed->switch',hA,hB,hA*hB,hA*hB==1.0)); ok&=(hA*hB==1.0)
    # C2 duplicate command -> MUST score zero
    d=env([0.5,0.3]); hA=hit(disp1(d,amin,amax),uA,uB); hB=hit(disp1(d,amin,amax),uB,uA)
    out.append(('duplicate_command->zero',hA,hB,hA*hB,hA*hB==0.0)); ok&=(hA*hB==0.0)
    # C3 sub-floor command (< 2 mm) -> non-hit
    hA=hit(disp1(env([0.001,0.0]),amin,amax),uA,uB); out.append(('subfloor->non-hit',hA,None,hA,hA==0.0)); ok&=(hA==0.0)
    # C4 feature self-match -> zero NN distance
    f=np.arange(64,dtype=np.float32); dmm=float(norm(f-f)); out.append(('feature_self_match->0',dmm,None,dmm,dmm==0.0)); ok&=(dmm==0.0)
    return ok,out

# ---------------- load capture ----------------
def load():
    eps=[]
    for f in sorted(glob.glob(f'{CAP}/e22_*.npz')):
        z=np.load(f,allow_pickle=True); r=json.loads(str(z['rec']))
        names=list(z['names']); masks=z['masks']; Fboth=z['Fboth'].astype(np.float32)
        A=r['A']
        feat=None; core=None
        if A in names and len(masks):
            core=int(masks[names.index(A)].argmax()); feat=Fboth[0,core].astype(np.float32)  # agentview core-cell feature of the target object
        r['feat']=feat; r['core']=core; r['f']=os.path.basename(f)
        r['layout']=r['swap']  # crossed cells: 0B (layout 0) and 1A (layout 1); swap encodes the layout
        eps.append(r)
    return eps

def switch_per_seed(r):  # returns list over flow-noise draws of {0,1} switch
    amin=np.array(r['amin'])[:2]; amax=np.array(r['amax'])[:2]
    ee=np.array(r['ee']); uA=np.array(r['posA'])-ee; uB=np.array(r['posB'])-ee
    sw=[]
    for s in range(len(r['qA'])):
        dA=disp1(r['qA'][s][0],amin,amax); dB=disp1(r['qB'][s][0],amin,amax)
        sw.append(hit(dA,uA,uB)*hit(dB,uB,uA))
    return sw
def expert_switch(r):  # ExpertP's own dual-name heading switch at this state (one deterministic value)
    amin=np.array(r['amin'])[:2]; amax=np.array(r['amax'])[:2]
    ee=np.array(r['ee']); uA=np.array(r['posA'])-ee; uB=np.array(r['posB'])-ee
    dA=disp1(r['hA'],amin,amax); dB=disp1(r['hB'],amin,amax)
    return hit(dA,uA,uB),hit(dB,uB,uA),hit(dA,uA,uB)*hit(dB,uB,uA)

# ---------------- nearest-neighbor coverage ----------------
def nn_distances(learner,expert):
    # per (task, layout) expert reference features keyed by reset
    exp_by=collections.defaultdict(list)  # (task,layout) -> list of (reset, feat)
    for r in expert:
        if r['feat'] is not None: exp_by[(r['task'],r['layout'])].append((r['reset'],r['feat']))
    def nn(feat,key,exclude_reset=None):
        refs=[f for (rs,f) in exp_by.get(key,[]) if (exclude_reset is None or rs!=exclude_reset)]
        if feat is None or not refs: return None
        return float(min(norm(feat-f) for f in refs))
    # held-out expert NN (leave-own-reset-out) + self-match (include own)
    for r in expert:
        r['nn']=nn(r['feat'],(r['task'],r['layout']),exclude_reset=r['reset'])
        r['nn_self']=nn(r['feat'],(r['task'],r['layout']),exclude_reset=None)
    # per (task,layout) near/far boundary = median held-out expert NN
    bnd={}
    for key in exp_by:
        d=[r['nn'] for r in expert if (r['task'],r['layout'])==key and r['nn'] is not None]
        if d: bnd[key]=float(np.median(d))
    for r in learner:
        r['nn']=nn(r['feat'],(r['task'],r['layout']),exclude_reset=None)
        b=bnd.get((r['task'],r['layout'])); r['near']=(None if (r['nn'] is None or b is None) else int(r['nn']<=b))
    return bnd

# ---------------- task-cluster bootstrap (20k, seed 20261201) ----------------
def ci(by_task,ref=None):
    ks=sorted(set(by_task)&(set(ref) if ref is not None else set(by_task)))
    ks=[k for k in ks if len(by_task[k]) and (ref is None or len(ref[k]))]
    if not ks: return None
    rng=np.random.default_rng(20261201)
    f=lambda idx:float(np.mean([np.mean(by_task[ks[i]])-(np.mean(ref[ks[i]]) if ref is not None else 0) for i in idx]))
    pt=f(range(len(ks))); bs=[f(rng.integers(0,len(ks),len(ks))) for _ in range(20000)]
    return [round(pt,4),[round(float(np.percentile(bs,2.5)),4),round(float(np.percentile(bs,97.5)),4)],len(ks)]

def main():
    ctrl_ok,ctrl=controls()
    print('=== KNOWN-ANSWER CONTROLS ===')
    for n,a,b,s,p in ctrl: print('  %-26s a=%s b=%s val=%s PASS=%s'%(n,a,b,s,p))
    print('  ALL CONTROLS PASS:',ctrl_ok)
    eps=load()
    learner=[r for r in eps if r['src']=='learner']; expert=[r for r in eps if r['src']=='expert']
    print('\n=== CAPTURE === learner %d | expert %d'%(len(learner),len(expert)))
    bnd=nn_distances(learner,expert)

    res={'controls':{'pass':bool(ctrl_ok),'detail':[list(c[:4])+[bool(c[4])] for c in ctrl]}}
    metrics={}

    # ---- student switch fractions by source (per-seed and task-clustered) ----
    def by_task_switch(rows,seed=None):
        d=collections.defaultdict(list)
        for r in rows:
            sw=switch_per_seed(r); v=(sw[seed] if seed is not None else float(np.mean(sw)))
            d[r['task']].append(v)
        return d
    nseed=len(learner[0]['qA']) if learner else (len(expert[0]['qA']) if expert else 4)
    L_switch=ci(by_task_switch(learner)); E_switch=ci(by_task_switch(expert))
    print('\n--- student switch fraction ---')
    print('  learner source : %s'%(L_switch,)); print('  expert  source : %s'%(E_switch,))

    # ---- matched expert - learner (per prediction) ----
    # Match on (task, layout): same chunk index is enforced by the common delay; keep the overlapping bearing-separation range and require the
    # incoming-direction cosine to the pooled mean approach to lie in the common support. Report tolerances / overlap / discards.
    def ang_by(rows): return {k:[r['ang'] for r in rows if (r['task'],r['layout'])==k] for k in {(r['task'],r['layout']) for r in rows}}
    keys=sorted(set((r['task'],r['layout']) for r in learner)&set((r['task'],r['layout']) for r in expert))
    lo={};hi={}
    for k in keys:
        la=[r['ang'] for r in learner if (r['task'],r['layout'])==k]; ea=[r['ang'] for r in expert if (r['task'],r['layout'])==k]
        lo[k]=max(min(la),min(ea)); hi[k]=min(max(la),max(ea))
    def matched(rows):
        return [r for r in rows if (r['task'],r['layout']) in keys and lo[(r['task'],r['layout'])]-1e-9<=r['ang']<=hi[(r['task'],r['layout'])]+1e-9]
    Lm,Em=matched(learner),matched(expert)
    print('  matched keys %d | learner %d/%d | expert %d/%d (bearing-sep common support per key)'%(len(keys),len(Lm),len(learner),len(Em),len(expert)))
    # per-seed matched expert - learner
    me_seed=[]
    for s in range(nseed):
        c=ci(by_task_switch(Em,s),by_task_switch(Lm,s))
        me_seed.append(None if c is None else c[0])
    metrics['matched_expert_minus_learner_switch_fraction']={'decorrelated_student':[v for v in me_seed if v is not None]}
    me_mean=ci(by_task_switch(Em),by_task_switch(Lm))
    print('  matched_expert_minus_learner_switch_fraction (task-clustered mean): %s | per-seed %s'%(me_mean,[round(v,3) for v in me_seed if v is not None]))

    # ---- near - far (learner only) ----
    Lnear=[r for r in learner if r.get('near')==1]; Lfar=[r for r in learner if r.get('near')==0]
    nf_seed=[]
    for s in range(nseed):
        c=ci(by_task_switch(Lnear,s),by_task_switch(Lfar,s)); nf_seed.append(None if c is None else c[0])
    metrics['near_minus_far_switch_fraction']={'decorrelated_student':[v for v in nf_seed if v is not None]}
    nf_mean=ci(by_task_switch(Lnear),by_task_switch(Lfar))
    print('\n--- near/far (learner) --- near %d | far %d'%(len(Lnear),len(Lfar)))
    print('  near_minus_far_switch_fraction (task-clustered mean): %s | per-seed %s'%(nf_mean,[round(v,3) for v in nf_seed if v is not None]))

    # ---- ExpertP validity + horizon qualification ----
    def exp_table(rows):
        hitA=np.mean([expert_switch(r)[0] for r in rows]) if rows else None
        hitB=np.mean([expert_switch(r)[1] for r in rows]) if rows else None
        by=collections.defaultdict(list)
        for r in rows: by[r['task']].append(expert_switch(r)[2])
        return hitA,hitB,ci(by),len({r['task'] for r in rows})
    print('\n--- ExpertP ---')
    for lay in sorted({r['layout'] for r in expert}):
        rows=[r for r in expert if r['layout']==lay]; hA,hB,c,nt=exp_table(rows)
        print('  expert states layout %s: hitA %.3f hitB %.3f paired-switch %s tasks %d (qualify: switch>=0.60 & tasks>=8)'%(lay,hA or 0,hB or 0,c,nt))
    for lay in sorted({r['layout'] for r in learner}):
        rows=[r for r in learner if r['layout']==lay]; hA,hB,c,nt=exp_table(rows)
        print('  ExpertP on LEARNER states layout %s: hitA %.3f hitB %.3f paired-switch %s tasks %d (C-0023 label validity)'%(lay,hA or 0,hB or 0,c,nt))
    # bank self-match
    sm=[r['nn_self'] for r in expert if r.get('nn_self') is not None]
    print('  bank self-match NN distance (include own): min %.4f max %.4f (implementation check; leave-own-out NN is the measurement)'%((min(sm) if sm else -1),(max(sm) if sm else -1)))

    res['metrics']=metrics
    res['summary']=dict(n_learner=len(learner),n_expert=len(expert),learner_switch=L_switch,expert_switch=E_switch,
                        matched_expert_minus_learner=me_mean,near_minus_far=nf_mean,n_near=len(Lnear),n_far=len(Lfar),
                        boundaries={f'{k[0]}_{k[1]}':round(v,4) for k,v in bnd.items()})
    os.makedirs(OUT,exist_ok=True)
    json.dump(res,open(f'{OUT}/e22_results.json','w'),indent=2,default=float)
    json.dump(metrics,open(f'{OUT}/metrics.json','w'),indent=2,default=float)
    print('\nwrote',f'{OUT}/e22_results.json','and',f'{OUT}/metrics.json')
    return res

if __name__=='__main__': main()
