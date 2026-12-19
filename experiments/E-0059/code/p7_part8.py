# E-0059 p7 part 8: serial block schedule for the 210-pair panel (panel210, slots 0, 1, 2) and its durations (p6_part1.py with the 210 cells and two block designs). Records only.
# Cells are read from results/cells_d1.json by identity (task, init, family, base) only. Durations: p5's model (p5_read.py pred(): fixed + ticks*s/tick + decisions*decision s),
# drawn chain (nodraw = 0), rates from p5's measured episodes (results/probes/p5_tables.json), ticks and decisions of archived cells (p3_ext_g359_g379.json) of the same family, bootstrap seed 20261219.
import json,sys,math,hashlib,numpy as np
E='experiments/E-0059/'; OUT=sys.argv[1]
def fam(t): return 'Backg' if t<270 else 'Robot' if t<615 else 'Camer' if t<1002 else 'Langu' if t<1397 else 'Senso' if t<1735 else 'Objec' if t<2122 else 'Light'
FAM=['Backg','Camer','Langu','Light','Objec','Robot','Senso']
assert hashlib.sha256(open(E+'results/cells_d1.json','rb').read()).hexdigest()=='ef4c52a99a5aa1d5763738adacd7e7587d30164108bea5a2f28c18229536eb7f'
C=json.load(open(E+'results/cells_d1.json')); cells=[dict(task=x['task'],init=x['init'],family=x['family'],base=x['base'],slot=x['slot']) for x in C['panel210']]; assert len(cells)==210 and sorted({c['slot'] for c in cells})==[0,1,2]
ext=json.load(open(E+'results/probes/inputs/p3_ext_g359_g379.json')); tasks=sorted({int(k.split(':')[1]) for k in ext}); arch={f:[t for t in tasks if fam(t)==f] for f in FAM}
J=json.load(open(E+'results/probes/p5_tables.json')); EP=[e for e in J['episodes'] if not e.get('failed') and e['nodraw']==0]
RATE={}
for pol in ('ours','riv'):
    S=[e for e in EP if e['policy']==pol]; fixed=float(np.mean([(e['s_proc'] or 0)+e['s_policy']+e['s_env']+e['s_reset']+e['s_end'] for e in S])); dec=sum(e['s_plan'] for e in S)/sum(e['n_plan'] for e in S)
    bc={e['cellclass']:e['s_per_tick_nondecision'] for e in S}; non=[v for k,v in bc.items() if k!='sensor']
    RATE[pol]=dict(fixed=fixed,dec=dec,dec_max=max(e['plan_wall_max'] for e in S),pt=float(np.mean(non)),pt_sensor=bc['sensor'],pt_max=max(e['s_per_tick_nondecision'] for e in S),n=len(S))
sw=J['swaps']; SW=dict(ours_up=sw['ours_up_total_incl_tunnel'],ours_down=sw['ours_down'],riv_files_in_and_up=sw['riv_up_total_incl_tunnel'],riv_relay=sw['riv_relay_start'],riv_down=sw['riv_down'])
SW['ours_head_copy_in_unmeasured_proxy']=sw['riv_files_in']; SW['removals_unmeasured_allowance']=2.0
SW_BLOCK=float(sum(SW.values()))          # per block: ours up+down, rival files+up+relay+down, ours head-file copy in (proxy: rival's 4.1 s), 2 s for the two removals
# per-archived-cell episode seconds (both policies), mean-rate and slowest-rate
def ep(pol,rec,sens,upper):
    r=RATE[pol]; pt=r['pt_max'] if upper else (r['pt_sensor'] if sens else r['pt']); return r['fixed']+rec['t']*pt+rec['ninf']*r['dec']
A={t:dict(o=ext[f'g379:{t}'],r=ext[f'g359:{t}'],sens=fam(t)=='Senso') for t in tasks}
sec={(t,u):(ep('ours',A[t]['o'],A[t]['sens'],u),ep('riv',A[t]['r'],A[t]['sens'],u)) for t in tasks for u in (0,1)}
# worst case: every episode to its limit = the archived maximum ticks and decisions per policy, slowest s/tick and slowest decision
mx={p:(max(A[t]['o' if p=='ours' else 'r']['t'] for t in tasks),max(A[t]['o' if p=='ours' else 'r']['ninf'] for t in tasks)) for p in ('ours','riv')}
worst_ep={p:RATE[p]['fixed']+mx[p][0]*RATE[p]['pt_max']+mx[p][1]*RATE[p]['dec_max'] for p in RATE}
# schedule: a group = one base task at one slot across the 7 families (7 cells, one per family); groups in the order (slot, base task name); design g2: two consecutive groups per block (14 pairs, 15 blocks), g3: three groups of one base task (the 3 slots) per block (21 pairs, 10 blocks)
bases=sorted({c['base'] for c in cells}); grp={(sl,b):sorted([c for c in cells if c['base']==b and c['slot']==sl],key=lambda c:FAM.index(c['family'])) for sl in (0,1,2) for b in bases}; assert all(len(v)==7 for v in grp.values())
def blocks(design):
    if design=='g2': keys=sorted(grp); return [grp[keys[2*i]]+grp[keys[2*i+1]] for i in range(15)]
    return [sum((grp[(sl,b)] for sl in (0,1,2)),[]) for b in bases]
rng=np.random.RandomState(20261219); NB=20000
def boot(B,upper):
    # per draw: each cell takes a random archived cell of its family; returns (n_draws, nblocks) seconds, ours part, rival part
    out=np.zeros((NB,len(B))); oo=np.zeros((NB,len(B))); rr=np.zeros((NB,len(B)))
    for i,blk in enumerate(B):
        for c in blk:
            ts=arch[c['family']]; pick=rng.randint(0,len(ts),size=NB); so=np.array([sec[(t,upper)][0] for t in ts])[pick]; sr=np.array([sec[(t,upper)][1] for t in ts])[pick]; oo[:,i]+=so; rr[:,i]+=sr
        out[:,i]=oo[:,i]+rr[:,i]+SW_BLOCK
    return out,oo,rr
# model error: measured / predicted per drawn p5 episode (same model, mean rate for the class)
def pred_meas():
    R=[]
    for e in EP:
        rec=ext[('g379:' if e['policy']=='ours' else 'g359:')+str(e['task'])]; p=ep(e['policy'],rec,e['family']=='Senso',0); R.append((e['policy'],e['task'],p,e['s_total'],e['s_total']/p))
    return R
PM=pred_meas()
res=dict(rates=RATE,swaps=SW,swap_per_block=SW_BLOCK,worst_ep=worst_ep,worst_basis=mx,pred_meas=PM,archived_per_family={f:len(v) for f,v in arch.items()},cells=cells,schedules={})
ratio={p:[x[4] for x in PM if x[0]==p] for p in ('ours','riv')}; res['ratio']={p:dict(min=min(v),max=max(v),mean=float(np.mean(v)),n=len(v)) for p,v in ratio.items()}
for mode in ('g2','g3'):
    B=blocks(mode); b0,o0,r0=boot(B,0); b1,o1,r1=boot(B,1); n=[len(x) for x in B]; K=len(B)
    tot0=b0.sum(1); tot1=b1.sum(1); errmax=(o1*res['ratio']['ours']['max']+r1*res['ratio']['riv']['max']+SW_BLOCK); wc=[len(x)*(worst_ep['ours']+worst_ep['riv'])+SW_BLOCK for x in B]
    res['schedules'][f'{mode}_K{K}']=dict(sizes=n,mean_h=(b0.mean(0)/3600).tolist(),p95_mean_rate_h=(np.percentile(b0,95,axis=0)/3600).tolist(),p95_slowest_h=(np.percentile(b1,95,axis=0)/3600).tolist(),
      p95_slowest_x_ratiomax_h=(np.percentile(errmax,95,axis=0)/3600).tolist(),worst_h=[w/3600 for w in wc],ours_first=[(i%2==0) for i in range(K)],
      total_mean_h=float(tot0.mean()/3600),total_p95_mean_rate_h=float(np.percentile(tot0,95)/3600),total_p95_slowest_h=float(np.percentile(tot1,95)/3600),total_p95_slowest_x_ratiomax_h=float(np.percentile(errmax.sum(1),95)/3600),total_worst_h=sum(wc)/3600,
      ours_share_mean_h=float(o0.sum(1).mean()/3600),rival_share_mean_h=float(r0.sum(1).mean()/3600),swaps_h=K*SW_BLOCK/3600,
      blocks=[[dict(task=c['task'],init=c['init'],family=c['family'],base=c['base'],slot=c['slot']) for c in x] for x in B],
      per_block_family_counts=[{f:sum(c['family']==f for c in x) for f in FAM} for x in B])
json.dump(res,open(OUT,'w'),indent=1,default=float)
print('rates',json.dumps(RATE)); print('swap/block',SW_BLOCK,'worst ep',worst_ep,mx,'ratio',res['ratio'])
for k,v in res['schedules'].items(): print(k,v['sizes'],'mean',[round(x,2) for x in v['mean_h']],'p95 mean-rate',[round(x,2) for x in v['p95_mean_rate_h']],'p95 slowest',[round(x,2) for x in v['p95_slowest_h']],'x ratio',[round(x,2) for x in v['p95_slowest_x_ratiomax_h']],'worst',[round(x,1) for x in v['worst_h']],'| total mean %.2f p95 %.2f slowest %.2f x ratio %.2f worst %.1f'%(v['total_mean_h'],v['total_p95_mean_rate_h'],v['total_p95_slowest_h'],v['total_p95_slowest_x_ratiomax_h'],v['total_worst_h']))
