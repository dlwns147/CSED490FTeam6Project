#!/usr/bin/env python3
"""E-0041 analyzer of record. Order: (1) completeness -> (2) validity -> (3) decision (WIN iff lower >= 0.10 inclusive; KILL iff upper < 0.10 strict;
else inconclusive). Unrounded bounds; task-cluster percentile bootstrap, 20000 draws, seed 20261201.
usage: score41.py --raw DIR --results DIR [--sched registered|dev] [--no-chk] | --fixtures"""
import argparse, glob, json, sys
import numpy as np
THR=0.10; DRAWS=20000; SEED=20261201; AGREE=0.85
REG=[(t,i) for t in range(10) for i in list(range(20,30))+list(range(34,44))]

def decision(lo,hi):
    return 'WIN' if lo>=THR else ('KILL' if hi<THR else 'inconclusive')

def boot(vals_by_task):
    """vals_by_task: {task: list of per-cell Y_b - Y_c}. Pooled mean over resampled tasks (tasks drawn with replacement)."""
    ts=sorted(vals_by_task); s=np.array([sum(vals_by_task[t]) for t in ts],float); n=np.array([len(vals_by_task[t]) for t in ts],float)
    rng=np.random.default_rng(SEED); idx=rng.integers(0,len(ts),(DRAWS,len(ts)))
    m=s[idx].sum(1)/n[idx].sum(1)
    return float(np.percentile(m,2.5)),float(np.percentile(m,97.5)),float(s.sum()/n.sum())

def verdict(cells, sched, need_chk=True):
    """cells: {(task,init): dict(a=row|None,b=row|None,c=row|None)} rows have ok, t_branch, chk. Returns the record."""
    rec=dict(sched=len(sched)); prob=[]
    miss_a=[c for c in sched if not cells.get(c,{}).get('a')]
    elig=[c for c in sched if cells.get(c,{}).get('a') and cells[c]['a']['t_branch'] is not None]
    miss_bc=[(c,m) for c in elig for m in 'bc' if not cells[c].get(m)]
    rec.update(eligible=len(elig),missing_a=miss_a,missing_bc=miss_bc)
    if miss_a or miss_bc: rec.update(stage='completeness',verdict='[redacted] verdict (incomplete)'); return rec
    bad=[(c,m) for c in elig for m in 'bc' if need_chk and not ((cells[c][m].get('chk') or {}).get('match') is True)]
    ag=[bool(cells[c]['c']['ok'])==bool(cells[c]['a']['ok']) for c in elig]; agr=(sum(ag)/len(ag)) if ag else 1.0
    rec.update(chk_bad=bad,agree=agr,agree_n=f"{sum(ag)}/{len(ag)}")
    if bad: rec.update(stage='validity',verdict='[redacted] verdict (branch-state mismatch)'); return rec
    if agr<AGREE: rec.update(stage='validity',verdict=[redacted]'no verdict (c vs a agreement {agr:.3f} < {AGREE})'); return rec
    y={c:(int(bool(cells[c]['b']['ok']))-int(bool(cells[c]['c']['ok'])) if c in elig else 0) for c in sched}
    bt={}
    for c in sched: bt.setdefault(c[0],[]).append(y[c])
    lo,hi,mean=boot(bt); rec.update(stage='decision',mean=mean,lower=lo,upper=hi,verdict=[redacted](lo,hi),per_task={t:sum(v) for t,v in sorted(bt.items())})
    return rec

def load(raw):
    cells={}
    for f in sorted(glob.glob(raw+'/*.json')):
        J=json.load(open(f)); t=J['args']['task']
        for r in J['rows']:
            r['task']=t; cells.setdefault((t,r['ep']),{})[r['mode']]=r
    return cells

def grasps(r):
    g=[a[6] for _,a in r['actlog']]; return sum(1 for x,y in zip(g,g[1:]) if x<=0<y)+(1 if g and g[0]>0 else 0)

def secondary(cells,sched):
    out=[]; elig=[c for c in sched if c in cells and 'a' in cells[c] and cells[c]['a']['t_branch'] is not None]
    for c in elig:
        a,b,cc=(cells[c].get(m) for m in 'abc')
        if not (a and b and cc): continue
        kind=('teacher-only' if b['ok'] and not cc['ok'] else 'N-only' if cc['ok'] and not b['ok'] else None)
        gross=bool(b['ok'] and not a['ok'])
        if kind or gross:
            def one(r): return dict(ok=bool(r['ok']),steps_from_branch=(r['t_ok']-a['t_branch'] if r['ok'] and r['t_ok'] is not None else None),regrasps=grasps(r),roff_end=r['e33'].get('roff'),
                                    tgt_rec_xy=(float(np.hypot(r['tobj'][0]-r['trec'][0],r['tobj'][1]-r['trec'][1])) if r.get('trec') else None),plan_arrivals_after=len([x for x in r.get('arr',[]) if x[1]>=a['t_branch']]))
            out.append(dict(cell=list(c),kind=kind,gross_teacher_rescue_vs_a=gross,t_branch=a['t_branch'],snap=a.get('snapinfo'),a=one(a),b=one(b),c=one(cc)))
    return out

def run_fixtures():
    def mk(elig_ok):  # elig_ok: {cell:(a,b,c)}; all other cells ineligible
        cells={}
        for c in REG: cells[c]={'a':dict(ok=1,t_branch=None)}
        for c,(a,b,cc) in elig_ok.items():
            ch=dict(match=True); cells[c]={'a':dict(ok=a,t_branch=100),'b':dict(ok=b,t_branch=100,chk=ch),'c':dict(ok=cc,t_branch=100,chk=ch)}
        return cells
    R=[]
    def chk(name,got,exp): R.append((name,got,exp,got==exp)); return got==exp
    byt={t:[c for c in REG if c[0]==t] for t in range(10)}
    r=verdict(mk({c:(0,1,0) for t in range(10) for c in byt[t][:2]}),REG); chk('20 planted rescues, 2 per task',r['verdict'],'WIN'); R[-1]+=(r['lower'],r['upper'])
    r=verdict(mk({c:(0,1,0) for t in (0,1) for c in byt[t][:10]}),REG); chk('20 concentrated, 10 each in 2 tasks',r['verdict'],'inconclusive'); R[-1]+=(r['lower'],r['upper'])
    cl=mk({c:(0,1,0) for t in range(10) for c in byt[t][:2]}); del cl[byt[0][0]]['b']
    r=verdict(cl,REG); chk('one missing eligible b row',r['verdict'],'no verdict (incomplete)')
    d={}
    for t in range(10):
        cs=byt[t][:9 if t<5 else 8]  # 85 eligible
        for k,c in enumerate(cs): d[c]=(0,1,0) if k<3 else (0,0,0)
    # 13 disagreements c vs a among the 85 (a=1,c=0 or a=0,c=1) on non-rescue cells
    dis=[c for c in d if d[c]==(0,0,0)][:13]
    for c in dis: d[c]=(1,0,0)
    r=verdict(mk(d),REG); chk('c-vs-a agreement 72/85 with lower >= 0.10',r['verdict'],'no verdict (c vs a agreement 0.847 < 0.85)'); R[-1]+=(r['agree_n'],)
    chk('interval [0.08,0.10] -> inconclusive (not KILL)',decision(0.08,0.10),'inconclusive')
    chk('interval [0.0999,0.0999999] -> KILL strict',decision(0.0,0.0999999),'KILL'); chk('lower exactly 0.10 -> WIN inclusive',decision(0.10,0.2),'WIN')
    return R

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--raw'); ap.add_argument('--results'); ap.add_argument('--sched',default='registered'); ap.add_argument('--no-chk',action='store_true'); ap.add_argument('--fixtures',action='store_true'); ap.add_argument('--out-prefix',default='')
    A=ap.parse_args()
    if A.fixtures:
        R=run_fixtures()
        for x in R: print(('PASS' if x[3] else 'FAIL'),x[0],'| got',x[1],'| expected',x[2],'|',*x[4:])
        sys.exit(0 if all(x[3] for x in R) else 1)
    cells=load(A.raw); sched=REG if A.sched=='registered' else ([(t,e) for t in (0,5,6,7) for e in (20,21,22)] if A.sched=='smoke' else [(t,e) for t in range(10) for e in range(4)])
    rec=verdict(cells,sched,need_chk=not A.no_chk); rec['secondary_n']=0
    sec=secondary(cells,sched) if rec.get('stage')=='decision' else []
    rec['secondary_n']=len(sec)
    import os; os.makedirs(A.results,exist_ok=True)
    json.dump(rec,open(f'{A.results}/{A.out_prefix}verdict_record.json','w'),indent=1,default=str); json.dump(sec,open(f'{A.results}/{A.out_prefix}secondary.json','w'),indent=1)
    with open(f'{A.results}/{A.out_prefix}per_unit.jsonl','w') as f:
        for c in sched:
            cc=cells.get(c,{}); a=cc.get('a'); el=bool(a and a['t_branch'] is not None); by={'task':c[0]}
            def Y(m): return int(bool(cc[m]['ok'])) if m in cc else (int(bool(a['ok'])) if a else None)
            if a is None or (el and not ('b' in cc and 'c' in cc)): continue
            yb,yc=(Y('b'),Y('c')) if el else (Y('a'),Y('a'))
            u=f't{c[0]}_i{c[1]}'
            for met,grp,val in (('rescue_diff','teacher_minus_N',yb-yc),('success','a',int(bool(a['ok']))),('success','b',yb),('success','c',yc),('eligible','cell',int(el))):
                f.write(json.dumps(dict(metric=met,group=grp,unit=u,value=val,by=by))+'\n')
    json.dump(dict(verdict=[redacted].get('verdict'),stage=rec.get('stage'),mean=rec.get('mean'),lower=rec.get('lower'),upper=rec.get('upper'),eligible=rec.get('eligible'),agree=rec.get('agree_n')),open(f'{A.results}/{A.out_prefix}metrics.json','w'),indent=1)
    print(json.dumps({k:v for k,v in rec.items() if k not in('per_task',)},default=str))
