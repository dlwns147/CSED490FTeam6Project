# E-0039 smoke: decision cases through finalize.sh (mode case) + scripts/score.py. usage (project root): python3 experiments/E-0039/code/smoke_cases39.py
import json,os,subprocess,numpy as np,sys
E='experiments/E-0039'; P=json.load(open(f'{E}/manifest/panel.json'))['scenes']; N=len(P); base=[s['base_task'] for s in P]
tags=[l.split()[0] for l in open(f'{E}/code/jobs/full.chains')]
def decl(n,rng,bad=None): return [[8*k,8*k+2,8*k,8*k+8] for k in range(n)]
def write_case(name,Y,mut=None,drop_tag=None,drop_key=None):
    d=f'{E}/results/smoke/cases/{name}'; os.system(f'rm -rf {d}'); rng=np.random.default_rng(1)
    for tag in tags:
        if tag==drop_tag: continue
        arm=tag.split('_')[0]; pair=int(tag[-1]); os.makedirs(f'{d}/raw/{tag}',exist_ok=True)
        open(f'{d}/raw/{tag}/manifest.txt','w').write(f'enc {arm}\n'); open(f'{d}/raw/{tag}/done','w').write('x')
        for i,s in enumerate(P):
            if drop_key==(tag,i): continue
            ok=bool(Y[(arm,pair)][i]); n=int(rng.integers(10,36)) if ok else 36  # episode length differs by arm / outcome; schedule 8k / 8k+2 either way
            row=dict(ok=ok,cap=not ok,t=n*8+2,t_ok=n*8 if ok else None,t_lift=50,holds=2,acts=n*8,ninf=n,decl=decl(n,rng),first_close={'t':40},target='b',tr=[[0]*12],fin_all={},rise={},poi={})
            if mut: row=mut(tag,i,row)
            json.dump(dict(args=dict(seed=1,reset_seed=1,init0=s['init'],d=2,E=8,dauto=0,nfe=4),rows=[row]),open(f"{d}/raw/{tag}/{s['family']}_t{s['task']}_i{s['init']}.json",'w'))
    r=subprocess.run(['bash',f'{E}/code/finalize.sh','case',d],capture_output=True,text=True); return d,r
sys.path.insert(0,f'{E}/code'); import fixtures_gen as F
R=[]
def run(name,Y,expect,**kw):
    d,r=write_case(name,Y,**kw); rec=json.load(open(f'{d}/verdict_record.json')); sc=json.load(open(f'{d}/score_py.json')) if os.path.exists(f'{d}/score_py.json') else {}
    R.append(dict(case=name,expected=expect,actual=rec['decision'],V_hat=rec.get('V_hat'),ci=rec.get('ci95_stratified'),n_missing=rec.get('n_missing'),n_faults=rec.get('n_dispatch_faults'),finalize_rc=r.returncode,score_py_verdict=sc.get('verdict'),score_py_problems=sc.get('problems')))
    print(R[-1],flush=True); os.system(f'rm -rf {d}/raw')
rng=np.random.default_rng(20261213)
Yn,_=F.gen_noise(rng); run('noise',Yn,'KILL')
Ys,_=F.gen_shift(rng); run('constant_shift',Ys,'not WIN (KILL or inconclusive)')
Yd,_=F.gen_diffuse(rng); run('diffuse_V0.08',Yd,'WIN or inconclusive (never KILL)')
Yc,_=F.gen_conc(rng); run('concentrated_V0.08',Yc,'WIN')
Yz,_=F.gen_zero(rng); run('all_zero',Yz,'KILL (degenerate bound 3/210)')
def tick_mismatch(tag,i,row):
    if tag.startswith('float_r1') and i==5: row['decl']=[x[:] for x in row['decl']]; row['decl'][3][1]+=1
    return row
run('planted_tick_mismatch_float_r1_scene5',Yn,'no verdict (dispatch fault)',mut=tick_mismatch)
def req2(tag,i,row):
    if tag.startswith('hef_r2') and i==7: row['decl']=[[x[0],x[0]+3,x[2],x[3]] for x in row['decl']]
    return row
run('applied_tick_not_request_plus_2_hef_r2_scene7',Yn,'no verdict (dispatch fault)',mut=req2)
run('missing_arm_chain_float_r2',Yn,'no verdict (incomplete)',drop_tag='float_r2')
run('one_key_missing',Yn,'no verdict (incomplete)',drop_key=('hef_r1',3))
# known-answer contrast: 10 scenes with HEF success / float fail in both pairs, all others success in both arms: D1=D2=1 on 10 scenes
Yk={(a,p):np.ones(N,bool) for a in('hef','float') for p in(1,2)}
for p in(1,2): Yk[('float',p)][:10]=False
exp=10/N-(10/N)**2; run('known_answer_10_scenes_D=+1_both_pairs',Yk,f'V_hat = 10/210-(10/210)^2 = {exp:.6f}')
R.append(dict(case='known_answer_formula',expected_V_hat=exp))
json.dump(R,open(f'{E}/results/smoke/decision_cases.json','w'),indent=1)
