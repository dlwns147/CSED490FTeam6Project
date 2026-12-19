# E-0059 throughput analyzer (registration "Scorer", "Test", "Decision table", "Verdict of record").
# Unit: completions per robot-minute. Per arm: rate = mean_f(success fraction of family f) / mean_f(mean charged minutes of family f)  (equal family weight; weight='cell' pools all cells, for the archive check only).
# Charge: a success costs t_ok*0.05 s (t_ok = tick of the first native success flag, ticks counted from the first observation after the ten settling waits; holds and late waits count); a valid cap failure (280 executed actions, no success) costs 60 s.
# Sensitivity ("own end"): the failure costs its own end tick * 0.05 s (row field t_end, else t).
# Safeguard success = native success within 280 executed actions (analyze_e0059.score_episode: acts_at_success 1..280; hold-terminal success after an executed action counts).
# Test: two one-stage paired percentile cluster bootstraps (10 base tasks, 7 families), 20,000 draws per axis, ONE NumPy PCG64 generator seed 20261201, base-task draws first then family draws, lexical labels,
# linear 2.5/97.5 percentiles; the same draw indices serve every endpoint (ratio, own-end ratio, success difference). Ratio rules: rival rate 0 -> +inf if ours > 0, both 0 -> undefined;
# in draws, both-zero = uninformative: 0 for the lower tail, +inf for the upper tail.
# Win (S3): both ratio lower bounds > 1 and no veto; veto: both success-difference upper bounds < 0 (an upper bound of 0 does not veto).
# usage: analyze_e0059_throughput.py ROWS.jsonl --stage S2|S3 [--attempts attempts.json] [--hours H] [--out results/verdict_record.json --per_unit results/per_unit.jsonl]
import sys,json,math,hashlib,collections,numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import analyze_e0059 as A
Refused=A.Refused; CAP=A.CAP; SEED=A.SEED; DRAWS=A.DRAWS; FAIL_CHARGE_S=60.0; TICK_S=0.05; ARMS=A.ARMS
CURVE_TICKS=list(range(100,1201))   # 5 s .. 60 s inclusive, every 50 ms tick
S2_TOL_PP=-5.0; CAMPAIGN_CAP_H=12.0; MAX_RERUNS=2; BLOCKS=5; PAIRS_PER_BLOCK=14
CELLS_SHA=A.CELLS_SHA; MANIFEST_SHA='c6a637d8d88f750c5b50759f94f4fe853fc08b6eeae5c22c97e669790f60f844'
INF=float('inf')
WINKEY='static_pi_throughput_win_no_demonstrated_success_loss'
CLAIM='Higher completion throughput under the static Pi contract, with no demonstrated loss in 280-action success. Success noninferiority and the contribution of better action choices remain unresolved.'
# ---------------------------------------------------------------- one row
def score_row(row):
    """-> dict(success, minutes_fixed, minutes_own_end, t_ok, t_end, acts, hold_terminal). Refuses abort/unlabelled/early-ended/281st-action/waits-as-ticks rows."""
    if row.get('abort') or row.get('aborted') or row.get('ok') is None or row.get('acts') is None: raise Refused('unscorable row (abort or missing ok / acts)')
    ok=bool(row['ok']); acts=int(row['acts']); t=row.get('t_ok'); te=row.get('t_end',row.get('t'))
    if acts>CAP: raise Refused(f'{acts} executed actions: the 281st action must not run')
    if row.get('waits_before'): raise Refused(f'{row["waits_before"]} settling steps counted as ticks')
    if ok and row.get('env_step_at_success') is not None and t is not None and row['env_step_at_success']!=t: raise Refused(f'tick of success {t} differs from env step {row["env_step_at_success"]} (waits counted as ticks?)')
    s,info=A.score_episode(dict(ok=ok,acts=acts,acts_at_success=row.get('acts_at_success',acts if ok else None),hold_terminal=row.get('hold_terminal',False)))   # refuses success without executed action, >280
    if ok:
        if t is None or int(t)<1: raise Refused('success without a first-success tick')
        if te is not None and int(te)<int(t): raise Refused('end tick before the success tick')
        mf=int(t)*TICK_S/60; mo=mf; te=int(te) if te is not None else int(t)
    else:
        if t is not None: raise Refused('failure with a success tick')
        if acts<CAP: raise Refused(f'episode ended after {acts} actions without success and without reaching the cap')
        if te is None: raise Refused('cap failure without an end tick (own-end charge undefined)')
        mf=FAIL_CHARGE_S/60; mo=int(te)*TICK_S/60
    return dict(success=int(s),acts_ok=(int(row.get('acts_at_success',acts)) if ok else None),minutes_fixed=mf,minutes_own_end=mo,t_ok=(int(t) if ok else None),t_end=int(te),acts=acts,hold_terminal=bool(row.get('hold_terminal',False)))
# ---------------------------------------------------------------- rates, ratio
def ratio(a,b):
    """a,b: rates. rival 0 -> +inf if ours>0; both 0 -> None (undefined)"""
    if b>0: return a/b
    return INF if a>0 else None
def _pct(v,q,tail):
    """linear percentile of draws v (array, nan = both-zero draws: 0 for the lower tail, +inf for the upper tail), explicit inf handling"""
    v=np.where(np.isnan(v),0.0 if tail=='lo' else INF,v); v=np.sort(v); p=(len(v)-1)*q/100.0; lo=int(math.floor(p)); hi=int(math.ceil(p)); f=p-lo
    if f==0 or v[lo]==v[hi]: return float(v[lo])
    if math.isinf(v[hi]) or math.isinf(v[lo]): return INF if v[hi]>0 else -INF
    return float(v[lo]+(v[hi]-v[lo])*f)
def _prep(S,Mn,fam,base):
    fl=sorted(set(fam)); bl=sorted(set(base)); fi=np.array([fl.index(f) for f in fam]); bi=np.array([bl.index(b) for b in base]); n=len(S)
    N=np.zeros((len(bl),len(fl))); Ss=np.zeros_like(N); Ms=np.zeros_like(N)
    np.add.at(N,(bi,fi),1); np.add.at(Ss,(bi,fi),S); np.add.at(Ms,(bi,fi),Mn); return fl,bl,N,Ss,Ms
def _rates(N,Ss,Ms,wf,weight):
    """N,Ss,Ms: (draws or 1, F) family tables after weighting by cluster multiplicity. -> success mean, minutes mean per draw (equal family weight: mean of family means over families with cells)"""
    if weight=='cell':
        n=N.sum(1); return Ss.sum(1)/n, Ms.sum(1)/n
    with np.errstate(divide='ignore',invalid='ignore'):
        sf=Ss/N; mf=Ms/N
    has=(N>0)*wf; w=has/has.sum(1,keepdims=True)
    return np.nansum(np.where(has>0,sf,0)*w,1), np.nansum(np.where(has>0,mf,0)*w,1)
def _rate(s,m):
    with np.errstate(divide='ignore',invalid='ignore'): return np.where(m>0,s/m,np.nan)
def _ratio_vec(ra,rb):
    out=np.full(ra.shape,np.nan); pos=rb>0; out[pos]=ra[pos]/rb[pos]; out[(~pos)&(ra>0)]=INF; return out
def estimate(per,fam,base,weight='family'):
    """point estimate on the whole panel. per[arm] = dict(succ[],min_fixed[],min_own[]) lists per cell"""
    out={}
    for key in ('fixed','own'):
        r={}
        for a in ARMS:
            S=np.array(per[a]['succ'],float); M=np.array(per[a]['min_'+key],float); fl,bl,N,Ss,Ms=_prep(S,M,fam,base); s,m=_rates(N.sum(0,keepdims=True),Ss.sum(0,keepdims=True),Ms.sum(0,keepdims=True),np.ones((1,len(fl))),weight)
            r[a]=(float(s[0]),float(m[0]))
        ro,rr=r['ours'][0]/r['ours'][1],(r['rival'][0]/r['rival'][1] if r['rival'][1]>0 else 0)
        out[key]=dict(rate_ours=ro,rate_rival=rr,succ_ours=r['ours'][0],succ_rival=r['rival'][0],min_ours=r['ours'][1],min_rival=r['rival'][1],ratio=ratio(ro,rr))
    return out
def bootstrap(per,fam,base,draws=DRAWS,weight='family'):
    """-> dict with arrays per axis: ratio (fixed charge), ratio_own, diff (success difference, pp)"""
    rng=np.random.Generator(np.random.PCG64(SEED)); res={}
    tab={}
    for a in ARMS:
        for key in ('fixed','own'):
            fl,bl,N,Ss,Ms=_prep(np.array(per[a]['succ'],float),np.array(per[a]['min_'+key],float),fam,base); tab[(a,key)]=(Ss,Ms)
    F=len(fl); K=len(bl)
    for axis,Kax in (('base_task',K),('family',F)):
        idx=rng.integers(0,Kax,size=(draws,Kax)); mult=np.zeros((draws,Kax))
        mult=np.stack([np.bincount(r,minlength=Kax) for r in idx]).astype(float)
        if axis=='base_task': Nd=mult@N; wf=np.ones((draws,F)); sel=lambda T: mult@T
        else: Nd=np.tile(N.sum(0),(draws,1))*mult; wf=mult; sel=lambda T: np.tile(T.sum(0),(draws,1))*mult
        rates={}
        for a in ARMS:
            for key in ('fixed','own'):
                Ss,Ms=tab[(a,key)]
                if axis=='base_task': Sd,Md,Nn=sel(Ss),sel(Ms),Nd; s,m=_rates(Nn,Sd,Md,wf,weight)
                else:
                    Nn=Nd; Sd=sel(Ss); Md=sel(Ms)
                    if weight=='cell': s,m=_rates(Nn,Sd,Md,wf,'cell')
                    else:
                        Sf=np.tile(Ss.sum(0),(draws,1))/np.tile(N.sum(0),(draws,1)); Mf=np.tile(Ms.sum(0),(draws,1))/np.tile(N.sum(0),(draws,1)); w=mult/mult.sum(1,keepdims=True); s=(Sf*w).sum(1); m=(Mf*w).sum(1)
                rates[(a,key)]=(s,m)
        r={}
        for key,nm in (('fixed','ratio'),('own','ratio_own')):
            ra=_rate(*rates[('ours',key)]); rb=_rate(*rates[('rival',key)])
            ra=np.where(np.isnan(ra),0.0,ra); rb=np.where(np.isnan(rb),0.0,rb); r[nm]=_ratio_vec(ra,rb)
        r['diff']=100*(rates[('ours','fixed')][0]-rates[('rival','fixed')][0])
        res[axis]=r
    return res
def intervals(per,fam,base,draws=DRAWS,weight='family'):
    b=bootstrap(per,fam,base,draws,weight); out={}
    for nm in ('ratio','ratio_own'): out[nm]={ax:[_pct(b[ax][nm],2.5,'lo'),_pct(b[ax][nm],97.5,'hi')] for ax in b}
    out['diff']={ax:[_pct(b[ax]['diff'],2.5,'lo'),_pct(b[ax]['diff'],97.5,'hi')] for ax in b}
    return out,b
# ---------------------------------------------------------------- panel
def _per(rows,cells,cells_sha,start_manifest):
    seen=A.validate(rows,cells,cells_sha,start_manifest); keys=sorted((c['task'],c['init']) for c in cells)
    fam={(c['task'],c['init']):c['family'] for c in cells}; base={(c['task'],c['init']):c['base'] for c in cells}
    per={a:dict(succ=[],min_fixed=[],min_own=[],t_ok=[],t_end=[],ok=[],acts_ok=[]) for a in ARMS}; sc={}
    for k in keys:
        for a in ARMS:
            r=score_row(seen[(k,a)]); sc[(k,a)]=r; per[a]['succ'].append(r['success']); per[a]['min_fixed'].append(r['minutes_fixed']); per[a]['min_own'].append(r['minutes_own_end']); per[a]['t_ok'].append(r['t_ok']); per[a]['acts_ok'].append(r['acts_ok']); per[a]['t_end'].append(r['t_end'])
    return keys,[fam[k] for k in keys],[base[k] for k in keys],per,sc,seen
def curve(per,fam,ticks=CURVE_TICKS):
    """equal-family cumulative success by tick; all cells in the denominator; t_ok None never counts"""
    out={}
    fl=sorted(set(fam)); fa=np.array(fam)
    for a in ARMS:
        t=np.array([x if x is not None else 10**9 for x in per[a]['t_ok']]); cum=np.array([[ (t[fa==f]<=T).mean() for T in ticks] for f in fl]); out[a]=cum.mean(0)
    return out
def rate_split(per,fam,weight='family'):
    """Breakdown: split of log(rate ratio, 60 s charge) into success fraction p, actions per success a, ticks per action k (family-weighted rows).
    p = weighted success fraction; a = weighted successful actions / weighted successes; k = weighted successful ticks / weighted successful actions.
    rate(p,a,k) = 60p / (0.05 p a k + 60 (1-p)); the rival's (p,a,k) are replaced by ours in the order p, a, k. Undefined if either arm has no success."""
    fl=sorted(set(fam)); fa=np.array(fam)
    def wm(x):
        x=np.asarray(x,float)
        return float(np.mean([x[fa==f].mean() for f in fl])) if weight=='family' else float(x.mean())
    pk={}
    for arm in ARMS:
        s=np.array(per[arm]['succ'],float)
        if s.sum()==0: return dict(status='undefined',reason=f'{arm} has zero successes')
        ac=np.array([x if x is not None else 0 for x in per[arm]['acts_ok']],float); tk=np.array([x if x is not None else 0 for x in per[arm]['t_ok']],float)
        p=wm(s); pk[arm]=(p,wm(ac)/p,wm(tk)/wm(ac))
    def lr(p,a,k): return math.log(60*p/(TICK_S*p*a*k+60*(1-p)))
    r=pk['rival']; o=pk['ours']; s0=lr(*r); s1=lr(o[0],r[1],r[2]); s2=lr(o[0],o[1],r[2]); s3=lr(*o)
    return dict(status='ok',weight=weight,rival=dict(zip('pak',r)),ours=dict(zip('pak',o)),log_ratio=s3-s0,success_fraction=s1-s0,actions_per_success=s2-s1,ticks_per_action=s3-s2,order=['p','a','k'])
def breakdown(keys,fam,base,per,seen,cells):
    meta={(c['task'],c['init']):c for c in cells}; rows=[]
    def grp(name,lab):
        for g in sorted(set(lab)):
            ix=[i for i,l in enumerate(lab) if l==g]; d={}
            for a in ARMS:
                s=sum(per[a]['succ'][i] for i in ix); m=sum(per[a]['min_fixed'][i] for i in ix); d[a]=(s,m)
            so=[per['ours']['succ'][i] for i in ix]; sr=[per['rival']['succ'][i] for i in ix]
            rows.append(dict(by=name,group=str(g),n=len(ix),ours=d['ours'][0],rival=d['rival'][0],rate_ours=(d['ours'][0]/d['ours'][1] if d['ours'][1] else None),rate_rival=(d['rival'][0]/d['rival'][1] if d['rival'][1] else None),
                only_ours=sum(a>b for a,b in zip(so,sr)),only_rival=sum(a<b for a,b in zip(so,sr)),ties=sum(a==b for a,b in zip(so,sr))))
    grp('family',fam); grp('base_task',base); grp('family_x_base',[f'{f}|{b}' for f,b in zip(fam,base)])
    for fld in ('stage','block','reused_instruction','pose_offset_flag','fresh_variant'):
        lab=[str(meta[k].get(fld,seen[(k,'ours')].get(fld,'NA'))) for k in keys]
        if len(set(lab))>1 or lab[0]!='NA': grp(fld,lab)
    return rows
def _jf(x):
    if x is None: return 'undefined'
    if isinstance(x,float) and math.isinf(x): return 'inf' if x>0 else '-inf'
    if isinstance(x,float) and math.isnan(x): return 'undefined'
    if isinstance(x,dict): return {k:_jf(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return [_jf(v) for v in x]
    if isinstance(x,(np.floating,)): return _jf(float(x))
    if isinstance(x,(np.integer,)): return int(x)
    return x
def analyze_panel(rows,cells,cells_sha=None,start_manifest=None,draws=DRAWS,weight='family',with_curve=True):
    keys,fam,base,per,sc,seen=_per(rows,cells,cells_sha,start_manifest)
    pt=estimate(per,fam,base,weight); iv,_=intervals(per,fam,base,draws,weight)
    so=np.array(per['ours']['succ']); sr=np.array(per['rival']['succ']); fl=sorted(set(fam)); fa=np.array(fam)
    diff=100*(np.mean([so[fa==f].mean() for f in fl])-np.mean([sr[fa==f].mean() for f in fl]))
    res=dict(n_cells=len(keys),weight=weight,fixed_charge=pt['fixed'],own_end_charge=pt['own'],ratio=pt['fixed']['ratio'],ratio_ci=iv['ratio'],ratio_own_end=pt['own']['ratio'],ratio_own_end_ci=iv['ratio_own'],
        success_diff_pp=float(diff),success_diff_ci=iv['diff'],ours=int(so.sum()),rival=int(sr.sum()),only_ours=int((so>sr).sum()),only_rival=int((so<sr).sum()),ties=int((so==sr).sum()),
        hold_terminal=int(sum(sc[(k,a)]['hold_terminal'] for k in keys for a in ARMS)),
        timing={a:dict(median_success_s=(float(np.median([t*TICK_S for t in per[a]['t_ok'] if t is not None])) if any(t is not None for t in per[a]['t_ok']) else None),
                       p95_success_s=(float(np.percentile([t*TICK_S for t in per[a]['t_ok'] if t is not None],95)) if any(t is not None for t in per[a]['t_ok']) else None),
                       median_end_s=float(np.median(per[a]['t_end'])*TICK_S),p95_end_s=float(np.percentile(per[a]['t_end'],95)*TICK_S)) for a in ARMS})
    res['balanced']=bool(len({int((fa==f).sum()) for f in fl})==1 and len({base.count(b) for b in set(base)})==1)
    if with_curve:
        c=curve(per,fam); res['curve_ticks']=[CURVE_TICKS[0],CURVE_TICKS[-1]]; res['curve']={a:[float(x) for x in c[a]] for a in ARMS}
    res['rate_split']=rate_split(per,fam,weight)
    res['breakdown']=breakdown(keys,fam,base,per,seen,cells)
    return res
def lower_both(ci): return min(ci['base_task'][0],ci['family'][0])
def decide_s3(res):
    r=res['ratio_ci']; d=res['success_diff_ci']; veto=bool(d['base_task'][1]<0 and d['family'][1]<0)
    lo=lambda x:x>1; up_le1=lambda x:x<=1
    win=bool(r['base_task'][0]>1 and r['family'][0]>1)
    nonsup=bool(r['base_task'][1]<=1 and r['family'][1]<=1)
    if veto: return dict(status='success_veto',veto=True,**{WINKEY:0},reject_d1=1,action='reject the D1 win for lower success; report both endpoints; replan')
    if win: return dict(status='win',veto=False,**{WINKEY:1},reject_d1=0,action='record the static-Pi throughput win with no demonstrated success loss',accepted_claim=CLAIM,success_noninferiority='unresolved',note=('success estimate negative with an inactive veto: report that deficit as unresolved' if res['success_diff_pp']<0 else ''))
    if nonsup: return dict(status='confirmed_nonsuperior',veto=False,**{WINKEY:0},reject_d1=1,action='record confirmed non-superiority in throughput; replan')
    return dict(status='inconclusive',veto=False,**{WINKEY:0},reject_d1=0,action='report inconclusive throughput; replan')
def decide_s2(res,over_cap=False):
    r=res['ratio']; d=res['success_diff_pp']
    if over_cap: return dict(status='cap_exhausted',open_s3=0,action='replan with S3 sealed')
    if r is None: return dict(status='ratio_undefined',open_s3=0,action='replan with S3 sealed')
    if r>1 and d>=S2_TOL_PP: return dict(status='open_s3',open_s3=1,action='open S3')
    return dict(status='replan',open_s3=0,action='replan with S3 sealed',reason=('ratio<=1' if r<=1 else f'success difference {d:.2f} pp < {S2_TOL_PP}'))
# ---------------------------------------------------------------- blocks, audit, caps
def broken_block_reasons(f):
    """registered broken-block rule, blind to success flags. f: dict of facts about one attempt:
    rc_list (exit codes of chain processes), end_lines (n found), end_lines_expected, tunnel_ok, relay_ok, server_ok, rows_missing, rows_doubled, rows_aborted, rows_early (ended early without success), start_hash_mismatch,
    seed_mismatch, position_mismatch, arrivals_mismatch, competing_pi_process, loaded_hash_mismatch, throttled_word (int; bits 0-3 current; 0x80000 historic allowed), max_gap_s (decision gap outside rival computation), wall_h"""
    R=[]
    if any(x!=0 for x in f.get('rc_list',[])): R.append('a chain process exited nonzero')
    if f.get('end_lines',0)<f.get('end_lines_expected',0): R.append('a run has no end line')
    for k,m in (('tunnel_ok','tunnel lost'),('relay_ok','relay lost'),('server_ok','server lost')):
        if f.get(k,True) is False: R.append(m)
    for k,m in (('rows_missing','row missing'),('rows_doubled','row doubled'),('rows_aborted','row aborted'),('rows_early','row ended early without success'),('start_hash_mismatch','start hash mismatch'),('seed_mismatch','seed mismatch'),('position_mismatch','position mismatch'),('arrivals_mismatch','Pi arrivals and decision counts disagree'),('competing_pi_process','preflight: competing Pi process'),('loaded_hash_mismatch','preflight: loaded hash mismatch')):
        if f.get(k): R.append(m)
    th=f.get('throttled_word');
    if th is not None and (int(th)&0xF): R.append(f'preflight: current under-voltage/throttling (bits 0-3 of {int(th):#x})')
    if f.get('max_gap_s',0)>60: R.append('a decision gap exceeds 60 s')
    if f.get('wall_h',0)>4: R.append('block wall time exceeds 4 h')
    return R
def audit_blocks(attempts,hours_used=None):
    """attempts: list of dict(block 1..5, attempt 1.., broken bool, reasons[]). Returns (complete, over_cap, reasons, valid_attempt_per_block)"""
    R=[]; by=collections.defaultdict(list)
    for a in attempts: by[a['block']].append(a)
    valid={}; reruns=0
    for b in range(1,BLOCKS+1):
        L=sorted(by.get(b,[]),key=lambda a:a['attempt'])
        if not L: R.append(f'block {b} has no attempt'); continue
        if [a['attempt'] for a in L]!=list(range(1,len(L)+1)): R.append(f'block {b}: attempt numbers {[a["attempt"] for a in L]} are not 1..n')
        if len(L)>2: R.append(f'block {b}: more than one rerun');
        reruns+=max(0,len(L)-1)
        for a in L[:-1]:
            if not a['broken']: R.append(f'block {b}: attempt {a["attempt"]} was valid but a later attempt exists (replacement must follow a break)')
        last=L[-1]
        if last['broken']: R.append(f'block {b}: last attempt broken ({"; ".join(last.get("reasons",[]))}) - campaign incomplete')
        elif len(L)<=2: valid[b]=last['attempt']
    if reruns>MAX_RERUNS: R.append(f'{reruns} whole-block reruns > {MAX_RERUNS}')
    over=bool(hours_used is not None and hours_used>CAMPAIGN_CAP_H)
    if over: R.append(f'board hours {hours_used} > hard cap {CAMPAIGN_CAP_H}')
    return (not R),over,R,valid
def validate_slot0(cells_path,manifest_path):
    """the 70 cells = panel210 entries with slot==0, one per family x base-task stratum; manifest cross-check by hash and by id"""
    raw=open(cells_path,'rb').read(); sha=hashlib.sha256(raw).hexdigest(); c=json.loads(raw); R=[]
    if sha!=CELLS_SHA: R.append(f'cells file sha {sha}')
    msha=hashlib.sha256(open(manifest_path,'rb').read()).hexdigest()
    if msha!=MANIFEST_SHA: R.append(f'manifest sha {msha}')
    s0=[x for x in c['panel210'] if x['slot']==0]
    if len(s0)!=70: R.append(f'{len(s0)} slot-0 cells')
    st=collections.Counter((x['family'],x['base']) for x in s0)
    if len(st)!=70 or set(st.values())!={1}: R.append('slot-0 cells are not one per family x base task')
    if len({x['family'] for x in s0})!=7 or len({x['base'] for x in s0})!=10: R.append('strata are not 7 families x 10 base tasks')
    m=json.load(open(manifest_path)); mc=m['cells']; mk={(x['task'],x['init']) for x in (mc if isinstance(mc,list) else [dict(task=int(k.split(':')[0]),init=int(k.split(':')[1])) for k in mc])}
    if not {(x['task'],x['init']) for x in s0}<=mk: R.append('slot-0 ids not all in the manifest')
    return (not R),R,s0
def verdict(rows,cells,cells_sha=None,start_manifest=None,stage='S3',complete=True,audited=True,over_cap=False,audit_reasons=(),draws=DRAWS):
    base=dict(stage=stage,**{WINKEY:0},reject_d1=0,success_noninferiority='unresolved')
    try: res=analyze_panel(rows,cells,cells_sha,start_manifest,draws)
    except Refused as e: return _jf(dict(base,status='invalid',action='invalid: replan; publish diagnostics',reason=str(e),audit_reasons=list(audit_reasons)))
    if not complete or over_cap or not audited: return _jf(dict(base,status='invalid',action='invalid: replan; neither a win nor a rejection',reason=f'complete={complete} over_cap={over_cap} audited={audited}',audit_reasons=list(audit_reasons),result=res))
    if stage=='S2': d=decide_s2(res,over_cap); return _jf(dict(base,result=res,**{WINKEY:0},reject_d1=0,**d))
    return _jf(dict(base,result=res,**decide_s3(res)))
def write(v,out,per_unit):
    json.dump(v,open(out,'w'),indent=1)
    with open(per_unit,'w') as f:
        for m in (WINKEY,'reject_d1'): f.write(json.dumps(dict(metric=m,group='board',unit='rule',value=v[m]))+'\n')
if __name__=='__main__':
    import argparse; ap=argparse.ArgumentParser(); ap.add_argument('rows'); ap.add_argument('--stage',default='S3'); ap.add_argument('--cells',default='experiments/E-0059/results/cells_d1.json')
    ap.add_argument('--out',default='experiments/E-0059/results/verdict_record.json'); ap.add_argument('--per_unit',default='experiments/E-0059/results/per_unit.jsonl'); ap.add_argument('--attempts',default=None); ap.add_argument('--hours',type=float,default=None)
    ap.add_argument('--manifest',default='experiments/E-0059/results/panel210_manifest.json'); ap.add_argument('--cells_list',default=None,help='smoke only: a JSON list of cells (task, init, family, base) instead of dev70'); X=ap.parse_args()
    sha=hashlib.sha256(open(X.cells,'rb').read()).hexdigest(); assert sha==CELLS_SHA,('cells file changed',sha); allc=json.load(open(X.cells))
    complete=True; over=False; reasons=[]
    if X.stage=='S3':
        ok,R,cells=validate_slot0(X.cells,X.manifest)
        if not ok: print('slot-0 check failed',R); sys.exit(2)
        if X.attempts: complete,over,reasons,valid=audit_blocks(json.load(open(X.attempts)),X.hours)
    else: cells=json.load(open(X.cells_list)) if X.cells_list else allc['dev70']
    rows=[json.loads(l) for l in open(X.rows)]
    if X.stage=='S3' and X.attempts: rows=[r for r in rows if r.get('attempt',1)==valid.get(r.get('block'),1)]
    v=verdict(rows,cells,sha if X.stage=='S3' else None,None,stage=X.stage,complete=complete,over_cap=over,audit_reasons=reasons); write(v,X.out,X.per_unit)
    print(json.dumps({k:v[k] for k in v if k not in('result',)},default=str))
