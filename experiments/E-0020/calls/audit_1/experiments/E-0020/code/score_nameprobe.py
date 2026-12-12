# E-0020 scorer: "Does the object name steer the first moving command?"
# Reads the NAMEPROBE capture (experiments/E-0020/results/cap/*.json) produced by code/rt_eval_probe.py. Each capture row holds, for one
# episode of the frozen decorrelated E-0010 student (t2_obj_hmix_unp.pt) on a crossed cell, two dual-name probe records:
#   nr = the paired RESET decision (first plan arrival), np = the first ELIGIBLE MOVING replan (gripper moved >= 2 mm from reset, pre-close,
#        object bearings >= 15 deg apart at the post-queued-prefix pose).
# Each record stores the head's first executable action (chunk index i = async delay d, the action after the common queued prefix) under
# name A and name B at 4 fixed flow-noise seeds, plus the factual chunk and geometry (ee, posA, posB, amin, amax).
#
# Scoring (E-0020 prereg): the commanded planar displacement is computed on the executable ENV actions with the runner's controller clip [-1,1] and scale 0.05 m
# (code/namewin.py), the executable window truncated at the first gripper-close command. A HIT for a name = commanded planar |d| >= 2 mm, cos(d, u_named) > 0 and
# cos(d, u_named) - cos(d, u_other) > 0, u = ee -> object bearings at the restored pose. A SWITCH (first_action_switch) = both names hit their own object on the
# same noise draw. first_action_switch_fraction = task-weighted mean over eligible episodes, per layout (s0B = layout 0, s1A = layout 1).
#
# usage: python score_nameprobe.py <capdir> <outdir>
import sys,os,json,glob,numpy as np,collections
CAP=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0020/results/cap'
OUT=sys.argv[2] if len(sys.argv)>2 else 'experiments/E-0020/results'
HERE_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE_); import namewin as NW
norm=np.linalg.norm
def cos(u,v): return float(u@v/(norm(u)*norm(v)+1e-12))
# Commanded planar displacement is computed on the executable ENV actions (P.plan already returns env units) with the runner's controller clip
# [-1,1] and scale 0.05 m (namewin.commanded_xy); no checkpoint (amin/amax) inversion. The window is truncated at the first gripper-close command
# (closure cutoff) for reset and moving records alike.
def exec_win(win): return NW.cut_at_closure(win)
def disp1(win):  # the first returned executable action's planar command, scored directly (no closure cutoff: pre-close eligibility comes from the factual trajectory; the cutoff applies to the chunk sum only)
    w=list(win[:1]); return NW.commanded_xy(w).sum(0) if len(w) else np.zeros(2)
def disp8(win):  # sum over the (closure-truncated) 8-action window
    w=exec_win(win); return NW.commanded_xy(w).sum(0) if len(w) else np.zeros(2)
def hit(d,un,uo): return float(norm(d)>=0.002 and cos(d,un)>0 and cos(d,un)-cos(d,uo)>0)

# ---------------- KNOWN-ANSWER CONTROLS (run first; validate the scoring function) ----------------
# production checkpoint action bounds (t2_obj_hmix_unp.pt; from the smoke record): they do NOT map env units to [-1,1], which the old synthetic bounds hid
PROD_AMIN=[-0.8839285969734192,-0.9375,-0.9375,-0.15000000596046448,-0.29035714268684387,-0.32892856001853943,-1.0]
PROD_AMAX=[0.9375,0.8919642567634583,0.9375,0.17678570747375488,0.35035714507102966,0.1810714304447174,1.0]
def _env_act(xy,g=-1.0): return [float(xy[0]),float(xy[1]),0.0,0.0,0.0,0.0,g]
def _chunk(prefix_xy,post_xy,n=50,g=-1.0): return [_env_act(prefix_xy,g) for _ in range(2)]+[_env_act(post_xy,g) for _ in range(n-2)]
def controls():
    out=[]; ok=True
    uA=np.array([0.20,0.0]); uB=np.array([0.0,0.20])
    def sw(cA,cB,i=2):  # production path: window selection from the full chunk at executable index i, then the production hit rule
        wA=NW.select_window(cA,i); wB=NW.select_window(cB,i)
        a=hit(disp1(wA),uA,uB); b=hit(disp1(wB),uB,uA); a8=hit(disp8(wA),uA,uB); b8=hit(disp8(wB),uB,uA); return a,b,a*b,a8*b8
    # Control 1 (planted slotward prefix + opposed post-prefix commands): the queued prefix (chunk indices 0,1) points at the OTHER object for each name,
    # the executable commands (index >= 2) are opposed and directed -> MUST switch (1 action and 8 actions); scoring the queued actions would reverse it.
    cA=_chunk([0.0,0.6],[0.6,0.0]); cB=_chunk([0.6,0.0],[0.0,0.6])
    a,b,s_,s8=sw(cA,cB); out.append(('prefix_conflict+opposed_post_prefix->switch',a,b,s_,s_==1.0 and s8==1.0)); ok&=(s_==1.0 and s8==1.0)
    # Control 1b: the same chunks scored from index 0 (a runner that scores a queued action) -> must NOT switch (shows the control is sensitive to the selection)
    a,b,s_,s8=sw(cA,cB,i=0); out.append(('queued_action_scored->no_switch (sensitivity)',a,b,s_,s_==0.0)); ok&=(s_==0.0)
    # Control 2: the SAME command under both prompts -> MUST score zero
    c=_chunk([0.0,0.0],[0.5,0.3]); a,b,s_,s8=sw(c,c); out.append(('duplicate_command->zero',a,b,s_,s_==0.0 and s8==0.0)); ok&=(s_==0.0 and s8==0.0)
    # Control 3: below-floor command (< 2 mm after clip and 0.05 scale: 0.03 units = 1.5 mm) -> non-hit
    c=_chunk([0.0,0.0],[0.03,0.0]); a=hit(disp1(NW.select_window(c,2)),uA,uB); out.append(('subfloor->non-hit',a,None,a,a==0.0)); ok&=(a==0.0)
    # Control 4 (production bounds / controller clip): an env action of 1.7 is clipped to 1.0 by the controller -> 50 mm, not 85 mm; a checkpoint-bound inversion would give another value
    d=disp1([_env_act([1.7,0.0])]); c4=abs(norm(d)-0.05)<1e-12; out.append(('controller_clip_scale_env_units(1.7->50mm)',float(norm(d))*1000,None,float(c4),c4)); ok&=c4
    # Control 5: closure cutoff: a window whose actions 3.. command closure scores only the 3 pre-closure actions
    w=[_env_act([0.2,0.0]) for _ in range(3)]+[_env_act([0.2,0.0],1.0) for _ in range(5)]; d=disp8(w); c5=abs(norm(d)-0.03)<1e-12
    out.append(('closure_cutoff(3 of 8 actions)',float(norm(d))*1000,None,float(c5),c5)); ok&=c5
    # Control 5b (closure on the FIRST returned action): both names command 0.6 planar toward their own object AND closure; the first action is scored directly (30 mm, hit, switch 1)
    # while the chunk sum cut at closure is empty (0, non-switch)
    cA=_chunk([0.0,0.6],[0.6,0.0],g=1.0); cB=_chunk([0.6,0.0],[0.0,0.6],g=1.0); a,b,s_,s8=sw(cA,cB)
    c5b=(s_==1.0 and s8==0.0 and abs(norm(disp1(NW.select_window(cA,2)))-0.03)<1e-12); out.append(('closure_on_first_action: disp1 scores it (switch 1), chunk sum cut at closure (0)',a,b,s_,c5b)); ok&=c5b
    # Control 6 (production bounds): the superseded transform (invert the checkpoint normalisation with the production bounds, clip, scale) moves an env action of
    # 0.6 in x by a different amount than the executable env action does (0.6*50 = 30 mm); the registered rule is the env-action one.
    amin=np.array(PROD_AMIN)[:2]; amax=np.array(PROD_AMAX)[:2]; legacy=np.clip(2*(np.array([0.6,0.0])-amin)/(amax-amin)-1,-1,1)*0.05
    new=disp1([_env_act([0.6,0.0])]); c6=abs(norm(new)-0.03)<1e-12 and abs(norm(legacy)-0.03)>1e-3
    out.append(('production_bounds: env 0.6 -> %.1f mm (legacy transform %.1f mm)'%(1000*norm(new),1000*norm(legacy)),float(norm(new))*1000,float(norm(legacy))*1000,float(c6),c6)); ok&=c6
    return ok,out

# ---------------- load capture ----------------
def load():
    eps=[]
    for f in sorted(glob.glob(f'{CAP}/hmu_*.json')):
        d=json.load(open(f));
        for r in d['rows']:
            cell='s%s%s'%(r.get('xinst',{}).get('swap','?'),r.get('xinst',{}).get('instr','?'))
            eps.append(dict(f=os.path.basename(f),task=d['args']['task'],ep=r['ep'],cell=cell,seed=d['args'].get('seed'),reset=d['args'].get('init0',0)+r['ep'],
                            first_lift=r.get('xinst',{}).get('first_lift'),ok=r.get('ok'),
                            np=r.get('np'),nr=r.get('nr'),npx=r.get('npx'),nl=r.get('nl'),ser=r.get('ser')))
    return eps

def score_rec(rec):  # per-draw and mean hitA,hitB,switch (one-action) + 8-action-sum switch + continuous margins + closure cutoff counts
    ee=np.array(rec['ee']); uA=np.array(rec['posA'])-ee; uB=np.array(rec['posB'])-ee
    S=len(rec['qA']); hA=[];hB=[];sw=[];hA8=[];hB8=[];sw8=[];mA=[];mB=[];dmm=[];n8=[];first_close=[]
    for s in range(S):
        wa,wb=rec['qA'][s],rec['qB'][s]
        dA=disp1(wa); dB=disp1(wb)
        a=hit(dA,uA,uB); b=hit(dB,uB,uA); hA.append(a);hB.append(b);sw.append(a*b)
        mA.append(cos(dA,uA)-cos(dA,uB)); mB.append(cos(dB,uB)-cos(dB,uA)); dmm.append(1000*0.5*(norm(dA)+norm(dB)))
        DA=disp8(wa); DB=disp8(wb)
        a8=hit(DA,uA,uB); b8=hit(DB,uB,uA); hA8.append(a8);hB8.append(b8);sw8.append(a8*b8)
        n8.append(0.5*(len(exec_win(wa))+len(exec_win(wb)))); first_close.append(float(len(exec_win(wa))<len(wa) or len(exec_win(wb))<len(wb)))
    return dict(hitA=np.mean(hA),hitB=np.mean(hB),switch=np.mean(sw),sw_seeds=sw,
                hitA8=np.mean(hA8),hitB8=np.mean(hB8),switch8=np.mean(sw8),sw8_seeds=sw8,
                marginA=np.mean(mA),marginB=np.mean(mB),dmm=np.mean(dmm),ang=rec['ang'],disp_mm=rec['disp_mm'],
                n_exec_8=float(np.mean(n8)),closure_truncated=float(np.mean(first_close)))

# ---------------- bootstrap (task-cluster, resets within task then tasks; 20k, seed 20261201) ----------------
def agg(by_task):  # by_task: {task:[per-episode values]} -> point estimate (mean of task means)
    ks=sorted(by_task);
    if not ks: return None
    tm=np.array([np.mean(by_task[t]) for t in ks]); return float(tm.mean())
def ci(by_task,ref=None):  # task-cluster bootstrap (20,000 resamples of whole tasks, seed 20261201); vectorised, same draw order as one integers() call per resample
    ks=sorted(set(by_task)&(set(ref) if ref is not None else set(by_task)))
    if not ks: return None
    tm=np.array([np.mean(by_task[k])-(np.mean(ref[k]) if ref is not None else 0) for k in ks])
    rng=np.random.default_rng(20261201); idx=rng.integers(0,len(ks),(20000,len(ks))); bs=tm[idx].mean(1)
    return [round(float(tm.mean()),4),[round(float(np.percentile(bs,2.5)),4),round(float(np.percentile(bs,97.5)),4)],len(ks)]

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
