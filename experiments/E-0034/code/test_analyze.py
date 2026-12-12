# Synthetic decision cases through analyze.py (same script finalize.sh uses). Usage: python test_analyze.py OUTDIR
import json,os,subprocess,sys
O=sys.argv[1]; os.makedirs(O,exist_ok=True)
def mk(d,fam,sett,arm,ok_fn,drop=()):
    os.makedirs(d,exist_ok=True)
    for t in range(10):
        rows=[]
        for e in range(10):
            if (fam,arm,t,e) in drop: continue
            ok,tok=ok_fn(t,e); rows.append(dict(ep=e,ok=ok,t_ok=tok,t=tok if ok else 1200,t_lift=100 if ok else None,holds=0,ninf=1,dmin=0.5,e33=dict(fired=None,drmin=0.5)))
        json.dump(dict(rows=rows),open(f'{d}/{fam}_{sett}_{arm}_t{t}.json','w'))
S={'F2':'d8t','F3':'v10'}
def case(name,spec,drop=(),exp=None):
    d=f'{O}/{name}'
    for fam in S:
        for arm in ('OURS','TV','PI0'): mk(d,fam,S[fam],arm,spec[fam][arm],drop)
    subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/analyze.py',d,d+'_out','--boot','2000'],stdout=subprocess.DEVNULL,check=True)
    r=json.load(open(d+'_out/stageS.json')); print(name,'expected',exp,'actual',r['decision'],'OK' if r['decision'].startswith(exp) else 'MISMATCH'); return r
rate=lambda p,tok:(lambda t,e:(e<int(round(p*10)),tok))   # first int(10p) episodes of each task succeed at step tok
case('go',{'F2':dict(OURS=rate(.8,300),TV=rate(.5,300),PI0=rate(.5,100)),'F3':dict(OURS=rate(.5,300),TV=rate(.5,300),PI0=rate(.5,100))},exp='GO')              # F2 +30
case('futile',{f:dict(OURS=rate(.5,300),TV=rate(.5,300),PI0=rate(.5,100)) for f in S},exp='FUTILE')                                                                 # 0 / 0
case('inconc',{'F2':dict(OURS=rate(.6,300),TV=rate(.5,300),PI0=rate(.5,100)),'F3':dict(OURS=rate(.5,300),TV=rate(.5,300),PI0=rate(.5,100))},exp='INCONCLUSIVE')    # +10 / 0
r=case('deadline',{f:dict(OURS=rate(1,300),TV=rate(1,500),PI0=rate(1,100)) for f in S},exp='GO')   # TV finishes at 25 s: 20 s diff +100, 30 s diff 0, none diff 0
t=r['tasks']['F2_d8t']; print('deadline known answer F2: 20s',t['OURS-TV_20s']['diff'],'30s',t['OURS-TV_30s']['diff'],'none',t['OURS-TV_none']['diff'],'(expected 1.0 0.0 0.0)')
r=case('missing',{f:dict(OURS=rate(.8,300),TV=rate(.5,300),PI0=rate(.5,100)) for f in S},drop={('F2','PI0',0,3)},exp='GO')   # one PI0 seed missing -> dropped in all arms
print('missing: F2 n per arm',r['tasks']['F2_d8t']['n'],'dropped',r['tasks']['F2_d8t']['dropped']['dropped_seeds'],'(expected 99 each, [(0,3)])')
r=case('missing_arm',{f:dict(OURS=rate(.8,300),TV=rate(.5,300),PI0=rate(.5,100)) for f in S},drop={('F2','TV',t,e) for t in range(10) for e in range(10)},exp='INCOMPLETE')   # a whole arm missing: no GO from one task
print('missing_arm decision',r['decision'],r['go_tasks'])
