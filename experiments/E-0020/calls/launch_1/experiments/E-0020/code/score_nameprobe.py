# E-0020 scorer: "Does the object name steer the first moving command?"
# Reads the NAMEPROBE capture (experiments/E-0020/results/cap/*.json) produced by code/rt_eval_probe.py. Each capture row holds, for one
# episode of the frozen decorrelated E-0010 student (t2_obj_hmix_unp.pt) on a crossed cell, two dual-name probe records:
#   nr = the paired RESET decision (first plan arrival), np = the first ELIGIBLE MOVING replan (gripper moved >= 2 mm from reset, pre-close,
#        object bearings >= 15 deg apart at the post-queued-prefix pose).
# Each record stores the head's first executable action (chunk index i = async delay d, the action after the common queued prefix) under
# name A and name B at 4 fixed flow-noise seeds, plus the factual chunk and geometry (ee, posA, posB, amin, amax).
#
# Scoring (P-REACH convention, rt_gate/analysis/p_reach.py): map the head's env-unit action back to its normalised [-1,1] output, clip, and
# scale 1 unit = 5 cm. A HIT for a name = commanded planar |d| >= 2 mm, cos(d, u_named) > 0 and cos(d, u_named) - cos(d, u_other) > 0, with
# u_named / u_other = reset->object bearings at the restored pose. A SWITCH (first_action_switch) = both names hit their own object on the
# same noise draw. first_action_switch_fraction = task-weighted mean over eligible episodes, per layout (s0B = layout 0, s1A = layout 1).
#
# usage: python score_nameprobe.py <capdir> <outdir>
import sys,os,json,glob,numpy as np,collections
CAP=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0020/results/cap'
OUT=sys.argv[2] if len(sys.argv)>2 else 'experiments/E-0020/results'
norm=np.linalg.norm
def cos(u,v): return float(u@v/(norm(u)*norm(v)+1e-12))
def to_norm_xy(a7,amin2,amax2): return 2*(np.asarray(a7,float)[:2]-amin2)/(amax2-amin2)-1   # invert P.plan's (pl+1)/2*(amax-amin)+amin on the xy dims -> raw policy output
def disp1(a7,amin2,amax2): return np.clip(to_norm_xy(a7,amin2,amax2),-1,1)*0.05             # first-action commanded planar displacement (m)
def disp8(win,amin2,amax2): return np.clip(np.array([to_norm_xy(a,amin2,amax2) for a in win]),-1,1).sum(0)*0.05  # 8-action-sum (historical floor)
def hit(d,un,uo): return float(norm(d)>=0.002 and cos(d,un)>0 and cos(d,un)-cos(d,uo)>0)

# ---------------- KNOWN-ANSWER CONTROLS (run first; validate the scoring function) ----------------
def controls():
    out=[]; ok=True
    # geometry: two objects 90 deg apart, 20 cm away
    uA=np.array([0.20,0.0]); uB=np.array([0.0,0.20])
    # amin/amax typical for OSC delta (symmetric ~[-1,1]); use [-1,1] so env units == normalised units for the synthetic test
    amin=np.array([-1.0,-1.0]); amax=np.array([1.0,1.0])
    def env(xy):  # build a 7-vec whose normalised xy equals the wanted [-1,1] value (identity mapping with these amin/amax)
        return [float(xy[0]),float(xy[1]),0.0,0.0,0.0,0.0,-1.0]
    # Control 1: opposed directed commands (A-query points at A, B-query points at B) -> MUST switch
    dA=env([0.6,0.0]); dB=env([0.0,0.6])
    hA=hit(disp1(dA,amin,amax),uA,uB); hB=hit(disp1(dB,amin,amax),uB,uA); sw=hA*hB
    out.append(('opposed_directed->switch',hA,hB,sw,sw==1.0)); ok&= (sw==1.0)
    # Control 2: duplicate the SAME command under both prompts -> MUST score zero (can't point more at A than B and more at B than A at once)
    d=env([0.5,0.3]); hA=hit(disp1(d,amin,amax),uA,uB); hB=hit(disp1(d,amin,amax),uB,uA); sw=hA*hB
    out.append(('duplicate_command->zero',hA,hB,sw,sw==0.0)); ok&= (sw==0.0)
    # Control 3: below-floor command (< 2 mm) -> non-switch (sub-floor counts as non-switch)
    d=env([0.001,0.0]); hA=hit(disp1(d,amin,amax),uA,uB); out.append(('subfloor->non-hit',hA,None,hA,hA==0.0)); ok&=(hA==0.0)
    return ok,out

# ---------------- load capture ----------------
def load():
    eps=[]
    for f in sorted(glob.glob(f'{CAP}/hmu_*.json')):
        d=json.load(open(f));
        for r in d['rows']:
            cell='s%s%s'%(r.get('xinst',{}).get('swap','?'),r.get('xinst',{}).get('instr','?'))
            eps.append(dict(f=os.path.basename(f),task=d['args']['task'],ep=r['ep'],cell=cell,
                            first_lift=r.get('xinst',{}).get('first_lift'),ok=r.get('ok'),
                            np=r.get('np'),nr=r.get('nr'),npx=r.get('npx'),nl=r.get('nl'),ser=r.get('ser')))
    return eps

def score_rec(rec):  # returns dict with per-seed and mean hitA,hitB,switch (one-action) + 8-action-sum switch + continuous margins
    amin=np.array(rec['amin'])[:2]; amax=np.array(rec['amax'])[:2]
    ee=np.array(rec['ee']); uA=np.array(rec['posA'])-ee; uB=np.array(rec['posB'])-ee
    S=len(rec['qA']); hA=[];hB=[];sw=[];hA8=[];hB8=[];sw8=[];mA=[];mB=[];dmm=[]
    for s in range(S):
        dA=disp1(rec['qA'][s][0],amin,amax); dB=disp1(rec['qB'][s][0],amin,amax)
        a=hit(dA,uA,uB); b=hit(dB,uB,uA); hA.append(a);hB.append(b);sw.append(a*b)
        mA.append(cos(dA,uA)-cos(dA,uB)); mB.append(cos(dB,uB)-cos(dB,uA)); dmm.append(1000*0.5*(norm(dA)+norm(dB)))
        DA=disp8(rec['qA'][s],amin,amax); DB=disp8(rec['qB'][s],amin,amax)
        a8=hit(DA,uA,uB); b8=hit(DB,uB,uA); hA8.append(a8);hB8.append(b8);sw8.append(a8*b8)
    return dict(hitA=np.mean(hA),hitB=np.mean(hB),switch=np.mean(sw),sw_seeds=sw,
                hitA8=np.mean(hA8),hitB8=np.mean(hB8),switch8=np.mean(sw8),
                marginA=np.mean(mA),marginB=np.mean(mB),dmm=np.mean(dmm),ang=rec['ang'],disp_mm=rec['disp_mm'])

# ---------------- bootstrap (task-cluster, resets within task then tasks; 20k, seed 20261201) ----------------
def agg(by_task):  # by_task: {task:[per-episode values]} -> point estimate (mean of task means)
    ks=sorted(by_task);
    if not ks: return None
    tm=np.array([np.mean(by_task[t]) for t in ks]); return float(tm.mean())
def ci(by_task,ref=None):
    ks=sorted(set(by_task)&(set(ref) if ref is not None else set(by_task)))
    if not ks: return None
    rng=np.random.default_rng(20261201)
    f=lambda idx:np.mean([np.mean(by_task[ks[i]])-(np.mean(ref[ks[i]]) if ref is not None else 0) for i in idx])
    pt=f(range(len(ks))); bs=[f(rng.integers(0,len(ks),len(ks))) for _ in range(20000)]
    return [round(float(pt),4),[round(float(np.percentile(bs,2.5)),4),round(float(np.percentile(bs,97.5)),4)],len(ks)]

def main():
    ctrl_ok,ctrl=controls()
    print('=== KNOWN-ANSWER CONTROLS (scoring sanity) ===')
    for name,a,b,s,p in ctrl: print('  %-28s hitA=%s hitB=%s switch=%s  PASS=%s'%(name,a,b,s,p))
    print('  ALL CONTROLS PASS:',ctrl_ok)
    eps=load()
    print('\n=== CAPTURE ===  episodes loaded:',len(eps))
    by_cell=collections.defaultdict(list)
    for e in eps: by_cell[e['cell']].append(e)
    res={'controls':{'pass':bool(ctrl_ok),'detail':[list(c[:4])+[bool(c[4])] for c in ctrl]},'layouts':{}}
    metrics={'first_action_switch_fraction':{},'first_action_switch_fraction_8act':{}}
    LAY={'s0B':'decorrelated_layout0','s1A':'decorrelated_layout1'}
    for cell,lay in LAY.items():
        es=by_cell.get(cell,[]); elig=[e for e in es if e['np']]
        # exclusion accounting
        n_nomove=sum(1 for e in es if (e['npx'] or {}).get('seen',0)==0)
        n_move_no15=sum(1 for e in es if (e['npx'] or {}).get('seen',0)>0 and not e['np'])
        by_task=collections.defaultdict(list); by_task8=collections.defaultdict(list); seedcols=[collections.defaultdict(list) for _ in range(4)]
        rows=[]
        for e in elig:
            sc=score_rec(e['np']); rows.append((e['task'],e['ep'],sc))
            by_task[e['task']].append(sc['switch']); by_task8[e['task']].append(sc['switch8'])
            for s in range(len(sc['sw_seeds'])): seedcols[s][e['task']].append(sc['sw_seeds'][s])
        c1=ci(by_task); c8=ci(by_task8)
        # paired reset-vs-moving (hypothesis: steering weakens after reset) on episodes that have BOTH records
        dmr=collections.defaultdict(list)
        for e in elig:
            if e['nr']:
                sm=score_rec(e['np'])['switch']; sr=score_rec(e['nr'])['switch']; dmr[e['task']].append(sm-sr)
        cdiff=ci(dmr)
        # per-noise-seed task-weighted switch fraction (the 'one value per seed' for metrics.json)
        seed_vals=[agg(seedcols[s]) for s in range(4)] if elig else []
        metrics['first_action_switch_fraction'][lay]=[v for v in seed_vals if v is not None]
        metrics['first_action_switch_fraction_8act'][lay]=[round(ci(by_task8)[0],4)] if elig else []
        hitA=agg({t:[r[2]['hitA'] for r in rows if r[0]==t] for t in {r[0] for r in rows}}) if rows else None
        hitB=agg({t:[r[2]['hitB'] for r in rows if r[0]==t] for t in {r[0] for r in rows}}) if rows else None
        res['layouts'][lay]=dict(cell=cell,n_episodes=len(es),n_eligible=len(elig),n_tasks=len({e['task'] for e in elig}),
                                 excl_no_moving_replan=n_nomove,excl_moving_but_bearing_lt15=n_move_no15,
                                 switch_fraction_1act=c1,switch_fraction_8act=c8,hitA=hitA,hitB=hitB,
                                 moving_minus_reset_switch=cdiff,
                                 mean_commanded_mm=round(float(np.mean([r[2]['dmm'] for r in rows])),2) if rows else None,
                                 mean_bearing_deg=round(float(np.mean([r[2]['ang'] for r in rows])),1) if rows else None,
                                 per_noise_seed_switch=[round(v,4) for v in seed_vals if v is not None])
        print('\n--- %s (%s) ---'%(lay,cell))
        print('  episodes %d | eligible(moving) %d | tasks %d | excl: no-moving-replan %d, moving-but-<15deg %d'%(len(es),len(elig),len({e["task"] for e in elig}),n_nomove,n_move_no15))
        print('  first_action_switch_fraction (1-action floor): %s   [threshold 0.5, direction above]'%(c1,))
        print('  per-noise-seed switch (4 draws): %s'%([round(v,3) for v in seed_vals if v is not None]))
        print('  switch_fraction (8-action sum): %s'%(c8,))
        print('  hitA(name A -> obj A) %s | hitB(name B -> obj B) %s | mean |commanded| %.1f mm | mean bearing %.1f deg'%(
              round(hitA,3) if hitA is not None else None,round(hitB,3) if hitB is not None else None,
              float(np.mean([r[2]['dmm'] for r in rows])) if rows else float('nan'),float(np.mean([r[2]['ang'] for r in rows])) if rows else float('nan')))
        print('  moving - reset switch (paired, within episode): %s'%(cdiff,))
    res['metrics']=metrics
    os.makedirs(OUT,exist_ok=True)
    json.dump(res,open(f'{OUT}/nameprobe_results.json','w'),indent=2)
    json.dump(metrics,open(f'{OUT}/metrics.json','w'),indent=2)
    print('\nwrote',f'{OUT}/nameprobe_results.json','and',f'{OUT}/metrics.json')
    return res

if __name__=='__main__': main()
