# E-0032 known-answer contrast + decision cases for code/analyze.py (synthetic jsons on the real 105 Plus cell ids; no sim). python code/smoke_analyze.py OUTDIR
# Cases (expected values fixed here BEFORE running):
#  A  GO: base ok on 50 cells; C = base + 30 gained cells spread over tasks; R = base.   expect diff_C=+28.571 pp, diff_R=0, R-C=-28.571, best C, GO
#  B  FUTILE: C = R = base.                                                              expect diff 0 / 0, FUTILE
#  C  INCONCLUSIVE: C = base + (up to 12, here all that the largest task has) gains all in ONE task; R = base. expect diff_C = 100*n_gains/105 pp (>= 8) but lo <= 0 -> INCONCLUSIVE
#  D  missing cells: A with 5 R cells absent.                                            expect 100 cells used, 5 dropped for all arms, decision computed on 100
#  E  arm R absent entirely.                                                             expect no decision (analyzer emits none) -> chain treats as missing, re-run rule applies
#  F  tie: C and R identical gains.                                                      expect best arm C
import json,os,sys,re,subprocess,shutil,random
E=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out=sys.argv[1]; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
CLp='/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'
src=open(E+'/code/analyze.py').read(); ns={'json':json,'CLp':CLp}
exec(re.search(r"(CL=.*?\ntask_of=\{\}; cat_of=\{\}\nfor e in CL:.*?\n    for i,s in enumerate\(ST\):.*?break\n)",src,re.S).group(1),ns); task_of=ns['task_of']
ids=[int(x) for x in open(E+'/code/eval_plus_ids.txt').read().split()]; ids.sort()
bytask={}; [bytask.setdefault(task_of[i-1] if (i-1) in task_of else task_of[i],[]).append(i) for i in ids]
def row(ok,k):
    tr=[[t,0,0,0.9,0,0,1,-1.0] for t in range(300)]
    tr[10][7]=1.0                      # one close at step 10
    if not ok and k%2: pass            # no-lift failure
    if not ok and k%2==0:
        for t in range(11,60): tr[t][3]=0.95   # lifted (+5 cm) but not completed
    if ok:
        for t in range(11,60): tr[t][3]=0.95
    return dict(ep=0,ok=ok,t=250 if ok else 520,t_lift=None,tr=tr)
def write(root,arm,okset,skip=()):
    d=f'{root}/{arm}'; os.makedirs(d,exist_ok=True)
    for k,i in enumerate(ids):
        if (arm,i) in skip: continue
        json.dump(dict(rows=[row(i in okset,k)]),open(f'{d}/e_p{i}.json','w'))
# base ok set: first 50 ids; gains: round-robin over tasks among the rest
base=set(ids[:50]); rest=[i for i in ids if i not in base]
tl=sorted(bytask); rr=[]; q={t:[i for i in rest if i in bytask[t]] for t in tl}
while any(q.values()):
    for t in tl:
        if q[t]: rr.append(q[t].pop(0))
gains30=set(rr[:30]); t0=max(tl,key=lambda t:len([i for i in rest if i in bytask[t]])); one12=set([i for i in rest if i in bytask[t0]][:12]); assert len(one12)>=10
def case(name,C,R,skip=(),noR=False):
    root=f'{out}/{name}'; write(root,'base',base); write(root,'C',C,skip)
    if not noR: write(root,'R',R,skip)
    else: os.makedirs(root+'/R')
    r=subprocess.run([sys.executable,E+'/code/analyze.py',root,'--out',root+'/analysis'],capture_output=True,text=True)
    A=json.load(open(root+'/analysis/analysis.json')) if os.path.exists(root+'/analysis/analysis.json') else {}
    return A,r
res={}
res['A']=case('A',base|gains30,base)[0]; res['B']=case('B',base,base)[0]; res['C']=case('C',base|one12,base)[0]
res['D']=case('D',base|gains30,base,skip={('R',i) for i in ids[:5]})[0]; res['E']=case('E',base|gains30,base,noR=True)[0]; res['F']=case('F',base|gains30,base|gains30)[0]
f=lambda A,k:(round(A[k]['diff_pp'],3),round(A[k]['lo'],2),round(A[k]['hi'],2)) if k in A else None
chk=[]
def ck(n,exp,act): chk.append((n,exp,act,'PASS' if exp==act else 'FAIL'))
A=res['A']; ck('A diff_C',28.571,round(A['diff_C_vs_base']['diff_pp'],3)); ck('A diff_R',0.0,round(A['diff_R_vs_base']['diff_pp'],3)); ck('A R-C',-28.571,round(A['diff_R_minus_C']['diff_pp'],3)); ck('A decision','GO/C',f"{A['decision']}/{A['best_arm']}")
ck('A base rate',round(100*50/105,3),round(A['rates_pct']['base'],3)); ck('A C rate',round(100*80/105,3),round(A['rates_pct']['C'],3))
B=res['B']; ck('B decision','FUTILE',B['decision']); ck('B hi both',(0.0,0.0),(round(B['diff_C_vs_base']['hi'],3),round(B['diff_R_vs_base']['hi'],3)))
C=res['C']; ck('C diff_C',round(100*len(one12)/105,3),round(C['diff_C_vs_base']['diff_pp'],3)); ck('C decision','INCONCLUSIVE',C['decision']); ck('C lo<=0',True,C['diff_C_vs_base']['lo']<=0)
D=res['D']; ck('D cells used/dropped',(100,5),(D['n_plus_cells_used'],len(D['dropped_cells']))); ck('D dropped for all arms (base rate on 100 cells)',round(100*sum(1 for i in ids[5:] if i in base)/100,3),round(D['rates_pct']['base'],3))
ck('E no decision','absent','decision' not in res['E'] and 'absent' or 'present'); ck('F tie best arm','C',res['F']['best_arm'])
# mechanism check: failure phases in case A base: failures = 55 cells; k parity decides lifted/no-lift
mech=[m for m in A['mechanism'] if m['arm']=='base']; ck('A mech base fails',55,sum(m['fail'] for m in mech)); ck('A mech base nolift+lifted=fails',55,sum(m['no_lift']+m['lifted_not_completed'] for m in mech))
with open(out+'/smoke_analyze.md','w') as g:
    g.write('| check | expected | actual | |\n|---|---|---|---|\n'); [g.write(f'| {n} | {e} | {a} | {s} |\n') for n,e,a,s in chk]
    g.write('\nCI printed (not asserted): '+json.dumps({k:{kk:f(res[k],kk) for kk in ('diff_C_vs_base','diff_R_vs_base','diff_R_minus_C')} for k in res})+'\n')
print(open(out+'/smoke_analyze.md').read()); sys.exit(1 if any(c[3]=='FAIL' for c in chk) else 0)
