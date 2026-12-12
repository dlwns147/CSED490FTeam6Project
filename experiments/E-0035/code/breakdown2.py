# call 5: descriptive breakdown. Usage: breakdown2.py BASE_RAW N_RAW OUT.md  (timing per arm x host, per task, failure phase, holds, release offset, F2 re-approach)
import sys,json,glob,re,os,numpy as np
SL={'F3_v10_base_t0','F3_v10_base_t1','F3_v10_base_t2','F3_v10_base_t3','F2_d8t_base_t8','F2_d8t_base_t9','REG_static_base_t0','REG_static_base_t1'}  # shards 0-3 ran on Slurm (RTX3090/A5000 nodes); all else gs09
def host(arm,name): return 'gs09' if arm=='N' else ('slurm' if name in SL else 'gs09')
R={}
for arm,d in (('base',sys.argv[1]),('N',sys.argv[2])):
    for f in sorted(glob.glob(d+'/*.json')):
        m=re.match(r'(F\d|REG)_(.+)_(base|N)_t(\d+)\.json',os.path.basename(f))
        if not m: continue
        j=json.load(open(f)); cell=m.group(1)+'_'+m.group(2); R[(cell,arm,int(m.group(4)))]=(host(arm,os.path.basename(f)[:-5]),j)
out=[]
def P(s=''): out.append(s)
P('## Timing per arm x host (all episodes of the jsons present)'); P('| cell | arm | host | jsons | episodes | plan ms / query | env step ms | share dd=1 | share dd=2 | share dd>=3 | mean dd |'); P('|---|---|---|---|---|---|---|---|---|---|---|')
agg={}
for (cell,arm,t),(h,j) in R.items():
    a=agg.setdefault((cell,arm,h),dict(n=0,eps=0,plan=0,nq=0,step=0,nst=0,dd=[]))
    a['n']+=1; a['eps']+=len(j['rows']); a['plan']+=j['prof']['plan']; a['step']+=j['prof']['step']; a['nst']+=j['prof']['nstep']; a['nq']+=sum(r['ninf'] for r in j['rows'])
    for r in j['rows']: a['dd']+=json.loads(r['dd']) if isinstance(r['dd'],str) else (r['dd'] or [])
for (cell,arm,h),a in sorted(agg.items()):
    dd=np.array(a['dd']) if a['dd'] else np.array([0]); P(f"| {cell} | {arm} | {h} | {a['n']} | {a['eps']} | {1000*a['plan']/max(a['nq'],1):.1f} | {1000*a['step']/max(a['nst'],1):.1f} | {np.mean(dd==1):.3f} | {np.mean(dd==2):.3f} | {np.mean(dd>=3):.3f} | {dd.mean():.3f} |")
P(); P('## Per task success (F3 v10 / F2 d8t), by arm and host; failure phase, holds, release offset (e33.roff) and drmin')
def ep_rows(cell,arm):
    for (c,a,t),(h,j) in sorted(R.items()):
        if c==cell and a==arm:
            for r in j['rows']: yield t,h,r
def phase(r):
    e=r.get('e33') or {}
    return 'ok' if r['ok'] else ('approach' if (r['t_lift'] is None and r['dmin']>0.03) else 'grasp' if r['t_lift'] is None else 'transport' if e.get('drmin',9)>0.06 else 'place')
for cell in ('F3_v10','F2_d8t'):
    P(f'### {cell}'); P('| task | base n | base succ | N n | N succ |'); P('|---|---|---|---|---|')
    for t in range(10):
        b=[r['ok'] for tt,h,r in ep_rows(cell,'base') if tt==t]; n=[r['ok'] for tt,h,r in ep_rows(cell,'N') if tt==t]
        P(f"| {t} | {len(b)} | {np.mean(b) if b else float('nan'):.2f} | {len(n)} | {np.mean(n) if n else float('nan'):.2f} |")
    P(); P('| arm | host | n | success | approach | grasp | transport | place | mean holds | holds>=2 share | roff mean (fail) | roff mean (ok) | t_ok median s |'); P('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for arm in ('base','N'):
        for h in ('slurm','gs09'):
            rs=[r for t,hh,r in ep_rows(cell,arm) if hh==h]
            if not rs: continue
            ph=[phase(r) for r in rs]; ro=lambda ok:[ (r.get('e33') or {}).get('roff') for r in rs if r['ok']==ok and (r.get('e33') or {}).get('roff') is not None]
            T=[r['t_ok']*0.05 for r in rs if r['ok']]; f=lambda v:f"{np.mean(v):.3f}" if v else 'na'
            P(f"| {arm} | {h} | {len(rs)} | {np.mean([r['ok'] for r in rs]):.3f} | "+' | '.join(str(ph.count(p)) for p in ('approach','grasp','transport','place'))+f" | {np.mean([r['holds'] for r in rs]):.2f} | {np.mean([r['holds']>=2 for r in rs]):.3f} | {f(ro(False))} | {f(ro(True))} | {np.median(T) if T else float('nan'):.1f} |")
    P()
open(sys.argv[3],'w').write('\n'.join(out)+'\n'); print('\n'.join(out[:14]))
