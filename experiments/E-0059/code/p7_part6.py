# E-0059 p7 part 6: simulation screen inputs. (1) the rebuilt dev70 against both policies' training units (cell level and variant level), the panel and the archived board cells; (2) rule R4 delays of every dev70 cell for both arms (lookup frozen from the archived g379 / g359 decisions of all 210 cells, any outcome);
# (3) the job list for both arms on at most 4 GPUs with the time per episode measured in part 5 (and p3's numbers). Nothing is run.
import json,math,collections,sys,os,numpy as np
E='experiments/E-0059/results/'; I=E+'probes/inputs/'; P=E+'probes/'; c=json.load(open(E+'cells_d1.json')); U=json.load(open(I+'p3_units_gs11.json')); V={v['task']:v for v in json.load(open(I+'universe.json'))['V']}; ext=json.load(open(I+'p3_ext_g359_g379.json'))
dev=c['dev70']; pan=c['panel210']; half=c['half140']; res={}
OURS=('dagger_bcall_Sp','dagger_sp_para','dagger_sp_canon','dagger_r1','dagger_r2'); RIV=('raw_bcall_Sp',)
units=lambda ds:{(u['task'],u['init']) for d in ds for u in U[d]['units']}; uo,ur=units(OURS),units(RIV); vo,vr={t for t,_ in uo},{t for t,_ in ur}
marks=json.load(open(I+'marks.json'))
res['dev70']=dict(n=len(dev),distinct_cells=len({(x['task'],x['init']) for x in dev}),distinct_variants=len({x['task'] for x in dev}),families=dict(collections.Counter(x['family'] for x in dev)),bases=dict(collections.Counter(x['base'] for x in dev)),
  cells_equal_to_a_training_unit_ours=sum((x['task'],x['init']) in uo for x in dev),cells_equal_to_a_training_unit_rival=sum((x['task'],x['init']) in ur for x in dev),
  variants_trained_at_another_init_ours=[(x['task'],x['family'],x['init']) for x in dev if x['task'] in vo],variants_trained_at_another_init_rival=[(x['task'],x['family'],x['init']) for x in dev if x['task'] in vr],
  cells_with_a_stored_record_of_the_same_cell=sum(f"{x['task']}_{x['init']}" in marks for x in dev),variants_with_a_stored_record_at_another_init=sum(any(k.startswith(f"{x['task']}_") and k!=f"{x['task']}_{x['init']}" for k in marks) for x in dev),
  cells_in_panel210=sum((x['task'],x['init']) in {(y['task'],y['init']) for y in pan} for x in dev),variants_in_panel210=sum(x['task'] in {y['task'] for y in pan} for x in dev),layouts_in_panel210=sum((x['base'],x['init']) in {(y['base'],y['init']) for y in pan} for x in dev),
  cells_in_archived_board_cells=sum(f"g379:{x['task']}" in ext for x in dev),sha256_cells_file=__import__('hashlib').sha256(open(E+'cells_d1.json','rb').read()).hexdigest())
# which dev cells carry a variant seen in training: flagged for the screen report (prereg: flag the two p3 training-exposed variants)
res['dev70']['flagged_cells']=[dict(task=x['task'],init=x['init'],family=x['family'],base=x['base']) for x in dev if x['task'] in vo|vr]
# (2) R4: arm-by-family median of all archived decisions' delays (ticks), rounded up
fam=lambda t:V[t]['family']; tasks=sorted({int(k.split(':')[1]) for k in ext})
tbl={}; FAMS=sorted({fam(t) for t in tasks})
for arm,run in (('ours','g379'),('rival','g359')):
    for f in FAMS:
        d=[x for t in tasks if fam(t)==f for x in ext[f'{run}:{t}']['dd']]; tbl[(arm,f)]=dict(n_decisions=len(d),median=float(np.median(d)),ticks=int(math.ceil(np.median(d))),min=int(min(d)),max=int(max(d)),mean=float(np.mean(d)),share_2plus=float(np.mean(np.array(d)>=2)) if arm=='ours' else None)
res['R4_table']={f'{a}|{f}':v for (a,f),v in tbl.items()}
# lookup: exact record = same variant, same init (archived cells are init 0), seed 5000, arm, runner contract (the g359 / g379 jobs: --eps 1, seed 5000, init0 0)
dd={}; exact=0; rows=[]
for arm,run in (('ours','g379'),('rival','g359')):
    d={}
    for x in dev:
        key=f"{run}:{x['task']}"; rec=ext.get(key)
        if rec is not None and x['init']==0 and rec['args']['seed']==5000 and rec['args']['init0']==0 and rec['args']['eps']==1: tr=[int(v) for v in rec['dd']]; mode='exact trace, then the family median'; exact+=1; lst=tr+[tbl[(arm,x['family'])]['ticks']]*400
        else: tr=None; mode='family median'; lst=[tbl[(arm,x['family'])]['ticks']]
        d[str(x['task'])]=lst; rows.append(dict(arm=arm,task=x['task'],init=x['init'],family=x['family'],mode=mode,ticks=(tbl[(arm,x['family'])]['ticks'] if tr is None else None),trace_len=(len(tr) if tr else 0)))
    dd[arm]=d; json.dump(d,open(P+f'p7/dev70_delays_{arm}.json','w'))
res['R4_dev70']=dict(exact_records_used=exact,per_cell=rows,rule='both arms use the same rule; the delay value is the arm-by-family median of all archived decisions rounded up (a cell with an exact record uses its trace, then the median); family medians: '+', '.join(f"{a}/{f}={tbl[(a,f)]['ticks']}" for a in ('ours','rival') for f in FAMS))
# sanity: is the ours family median 1 and rival 25 everywhere; how the harness reads the file (DD_REPLAY[str(task)]: list; beyond the list: the median of the list)
# (3) job list; time per episode from part 5 (e2e) if present
def wall(f):
    try: return json.load(open(f))['rows'][0]['p7']['episode_wall_s']
    except Exception: return None
PD='part5b' if os.path.exists(P+'p7/part5b/e2e_ours.json') else 'part5'
m_o=wall(P+f'p7/{PD}/e2e_ours.json'); m_r=wall(P+f'p7/{PD}/e2e_rival.json')
def tcount(f):
    try: return json.load(open(f))['rows'][0]['t']
    except Exception: return None
t_o=tcount(P+f'p7/{PD}/e2e_ours.json'); t_r=tcount(P+f'p7/{PD}/e2e_rival.json'); T={'ours':{'p3_min':2.0,'p7_measured_s':m_o},'rival':{'p3_min':6.5,'p7_measured_s':m_r}}
res['time_per_episode']=T
jobs=[]
for arm in ('ours','rival'):
    for x in dev: jobs.append(dict(arm=arm,task=x['task'],init=x['init'],family=x['family'],base=x['base']))
def plan(tour,triv,lanes=4):
    # LPT: rival first; each lane runs its episodes serially, starting the rival's relay once per lane that has rival episodes (about 90 s load, measured in the e2e run when available)
    L=[[0.0,[]] for _ in range(lanes)]; order=sorted(jobs,key=lambda j:-(triv if j['arm']=='rival' else tour))
    for j in order:
        l=min(L,key=lambda z:z[0]); l[0]+=(triv if j['arm']=='rival' else tour); l[1].append(j)
    return L
for name,(to,tr) in {'p3_numbers':(2.0*60,6.5*60),'p7_measured':((m_o or 2.0*60),(m_r or 6.5*60))}.items():
    L=plan(to,tr); res['plan_'+name]=dict(per_lane_hours=[l[0]/3600 for l in L],wall_hours=max(l[0] for l in L)/3600,gpu_hours=sum(l[0] for l in L)/3600,episodes_per_lane=[len(l[1]) for l in L],s_per_episode=dict(ours=to,rival=tr))
L=plan(*( (m_o or 120.0),(m_r or 390.0)))
with open(P+'p7/dev70_jobs.txt','w') as f:
    for k,l in enumerate(L):
        for j in l[1]: f.write(f"{k} {j['arm']} {j['task']} {j['init']} {j['family']}\n")
res['job_list_file']='results/probes/p7/dev70_jobs.txt (lane arm task init family); one fresh process per episode, --eps 1, seed 5000, init0 = init'
# time model: fixed 22.4 s (p5: start, policy load, env, reset, end) + s/tick x archived ticks of the arm's cells of the same family; s/tick from the two measured end-to-end episodes
if m_o and m_r and t_o and t_r:
    st={'ours':(m_o-22.4)/t_o,'rival':(m_r-22.4)/t_r}; tk={a:{f:float(np.mean([ext[f'{run}:{t}']['t'] for t in tasks if fam(t)==f])) for f in FAMS} for a,run in (('ours','g379'),('rival','g359'))}; mx={a:max(ext[f'{run}:{t}']['t'] for t in tasks) for a,run in (('ours','g379'),('rival','g359'))}
    tm={a:{f:22.4+st[a]*tk[a][f] for f in FAMS} for a in st}; tot={a:sum(tm[a][x['family']] for x in dev) for a in st}; allcap={a:70*(22.4+st[a]*mx[a]) for a in st}
    res['time_model']=dict(s_per_tick=st,fixed_s=22.4,measured_cell15_ticks=dict(ours=t_o,rival=t_r),archived_mean_ticks_by_family=tk,predicted_gpu_hours=dict(ours=tot['ours']/3600,rival=tot['rival']/3600,total=(tot['ours']+tot['rival'])/3600),all_to_limit_gpu_hours=dict(ours=allcap['ours']/3600,rival=allcap['rival']/3600,total=(allcap['ours']+allcap['rival'])/3600),archived_max_ticks=mx,note='s/tick from one successful episode per arm (2 sims per GPU at the time); stub fixtures took 0.6 s/tick (4 per GPU)')
json.dump(res,open(P+'p7/part6.json','w'),indent=1,default=str); print(json.dumps({k:v for k,v in res.items() if k not in('R4_dev70',)},indent=1,default=str)[:5000])
