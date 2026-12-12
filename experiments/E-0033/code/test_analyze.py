# E-0033: synthetic-row tests of analyze.py (known-answer contrast + decision cases). Usage: python test_analyze.py WORKDIR  ; writes WORKDIR/test.md and exits 1 on a failed expectation.
import sys,os,json,subprocess,numpy as np
W=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(W,exist_ok=True)
def mk(d,fam,sett,arm,pattern):  # pattern(task,ep)->bool success
    os.makedirs(d,exist_ok=True); rows=[]
    for t in range(10):
        rows=[dict(ep=e,v=0,ok=bool(pattern(t,e)),t_ok=100,t_lift=50 if pattern(t,e) else None,t=200,acts=200,holds=0,ninf=20,dmin=0.01 if pattern(t,e) else 0.2,dd=None,e33=dict(fired=None,ok_new=bool(pattern(t,e)),zrise=0.1,drmin=0.01,disp_tgt_mean=0.01,disp_rec_mean=0.0,disp_close=None,sw_t=5,sw_obj='x')) for e in range(5)]
        json.dump(dict(rows=rows),open(f'{d}/{fam}_{sett}_{arm}_t{t}.json','w'))
def run(name,build,pi=None,expect=None):
    d=f'{W}/{name}/in'; o=f'{W}/{name}/out'; build(d)
    args=['python3',f'{HERE}/analyze.py',d,o]+(['--pi05',pi] if pi else [])
    subprocess.run(args,check=True,capture_output=True); s=json.load(open(f'{o}/selection.json')); res=expect(s); return name,s,res
out=[]; fails=0
def rec(name,desc,s,ok,extra=''):
    global fails; fails+=0 if ok else 1; out.append(f'- {name}: {desc} -> {"PASS" if ok else "FAIL"} {extra}')
cell=lambda s,f:[c for c in s['cells'] if c['family']==f][0]
# A known-answer contrast: F1 L0 100% on all tasks, L2 100% on tasks 5-9 and 0% on 0-4 -> L0-L2 = +50.0 pp exactly; L0>=40%; lower bound > 0 -> speed-sensitive
def bA(d):
    mk(d,'F1','v15','L0',lambda t,e:True); mk(d,'F1','v15','L2',lambda t,e:t>=5); mk(d,'F1','v15','L1',lambda t,e:True); mk(d,'F1','v15','SAT',lambda t,e:t>=8)
n,s,_=run('A',bA,expect=lambda s:None); c=cell(s,'F1'); rec('A known-answer','L0=100, L2=50, expected diff +0.50, sensitive=True',s,abs(c['L0_minus_L2']['diff']-0.5)<1e-9 and c['speed_sensitive'] is True and abs(c['L0_minus_SAT']['diff']-0.8)<1e-9,f"actual diff={c['L0_minus_L2']['diff']:.3f} CI=[{c['L0_minus_L2']['lo']:.3f},{c['L0_minus_L2']['hi']:.3f}] L0-SAT={c['L0_minus_SAT']['diff']:.3f} (expected 0.800: SAT succeeds on 2 of 10 tasks)")
# B gap 20 pp but one cluster-sized drop: L2 fails in 2 of 10 tasks only -> diff +0.20, lower bound must be <= 0 or > 0 is whatever the bootstrap gives; rule = diff>=0.2 AND lo>0
def bB(d): mk(d,'F2','d5-10','L0',lambda t,e:True); mk(d,'F2','d5-10','L2',lambda t,e:t>=2)
n,s,_=run('B',bB,expect=lambda s:None); c=cell(s,'F2'); rec('B gap exactly 20 pp','diff +0.20; sensitive iff CI lower > 0 (bootstrap over 10 task clusters)',s,abs(c['L0_minus_L2']['diff']-0.2)<1e-9 and c['speed_sensitive']==(c['L0_minus_L2']['lo']>0),f"actual diff={c['L0_minus_L2']['diff']:.3f} lo={c['L0_minus_L2']['lo']:.3f} sensitive={c['speed_sensitive']}")
# C L0 below 40% with a large gap -> not sensitive
def bC(d): mk(d,'F3','v10','L0',lambda t,e:t<3); mk(d,'F3','v10','L2',lambda t,e:False)
n,s,_=run('C',bC,expect=lambda s:None); c=cell(s,'F3'); rec('C L0 < 40%','L0=30, L2=0, gap +0.30 but L0 < 40% -> not sensitive',s,c['speed_sensitive'] is False and abs(c['rate']['L0']-0.3)<1e-9,f"actual L0={c['rate']['L0']}, sensitive={c['speed_sensitive']}")
# D missing L2 arm -> no decision for that cell
def bD(d): mk(d,'F4','sw1','L0',lambda t,e:True); mk(d,'F4','sw1','L1',lambda t,e:False)
n,s,_=run('D',bD,expect=lambda s:None); c=cell(s,'F4'); rec('D missing L2 arm','no L0-L2 entry and no speed_sensitive key; e0034 None',s,'speed_sensitive' not in c and 'L0_minus_L2' not in c and s['e0034'] is None,f"actual keys={sorted(c.keys())}, e0034={s['e0034']}")
# E two sensitive cells, pi0.5 reference above L0 by 15 pp on the larger-gap one -> the other is chosen; with the reference within 10 pp the larger one is chosen; no reference -> the larger one (pi05_ok None)
def bE(d):
    mk(d,'F1','v15','L0',lambda t,e:True); mk(d,'F1','v15','L2',lambda t,e:t>=6)    # gap 0.6
    mk(d,'F3','v10','L0',lambda t,e:True); mk(d,'F3','v10','L2',lambda t,e:t>=4)    # gap 0.4
    # pi0.5 reference rate on the cells is given in the json: F1 above L0 by > 10 pp is impossible at L0=100, so lower L0 below
def bE2(d):
    mk(d,'F1','v15','L0',lambda t,e:t<8); mk(d,'F1','v15','L2',lambda t,e:t<2)   # L0 0.8, L2 0.2, gap 0.6
    mk(d,'F3','v10','L0',lambda t,e:t<8); mk(d,'F3','v10','L2',lambda t,e:t<4)   # L0 0.8, L2 0.4, gap 0.4
pj=f'{W}/pi_hi.json'; json.dump({'F1|v15':{'rate':0.95},'F3|v10':{'rate':0.85}},open(pj,'w'))   # F1: +15 pp over L0 (excluded); F3: +5 pp (kept)
n,s,_=run('E1',bE2,pi=pj,expect=lambda s:None); rec('E1 pi0.5 reference excludes the larger gap','F1 gap .6 but pi0.5 95% vs L0 80% (+15 pp) -> E-0034 = F3',s,s['e0034']==['F3','v10'] and cell(s,'F1')['pi05_ok'] is False,f"actual e0034={s['e0034']}")
pj2=f'{W}/pi_lo.json'; json.dump({'F1|v15':{'rate':0.85},'F3|v10':{'rate':0.85}},open(pj2,'w'))
n,s,_=run('E2',bE2,pi=pj2,expect=lambda s:None); rec('E2 pi0.5 within 10 pp','both kept -> larger gap F1',s,s['e0034']==['F1','v15'],f"actual e0034={s['e0034']}")
n,s,_=run('E3',bE2,expect=lambda s:None); rec('E3 no pi0.5 reference','pi05_ok None, larger gap F1 listed, reference_available False',s,s['e0034']==['F1','v15'] and s['pi05_reference_available'] is False,f"actual e0034={s['e0034']}")
# F none qualifies
def bF(d): mk(d,'F1','v15','L0',lambda t,e:True); mk(d,'F1','v15','L2',lambda t,e:True); mk(d,'F2','d5-10','L0',lambda t,e:True); mk(d,'F2','d5-10','L2',lambda t,e:t>=1)
n,s,_=run('F',bF,expect=lambda s:None); rec('F none qualifies','F1 gap 0, F2 gap .10 -> e0034 None',s,s['e0034'] is None and s['speed_sensitive']==[],f"actual e0034={s['e0034']}")
open(f'{W}/test.md','w').write('\n'.join(out)+f'\n\nfailed expectations: {fails}\n'); print('\n'.join(out)); print('failed',fails); sys.exit(1 if fails else 0)
