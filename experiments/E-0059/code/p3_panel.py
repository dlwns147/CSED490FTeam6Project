# E-0059 p2 part 3: propose the D1 comparison panel: 210 cells (30 per family, 21 per base task = 3 per family x base), a half version of 140 (2 of the 3 per family x base), 70 development cells (1 per family x base, other inits).
# Cell = (variant task id, init index). Rules: variant least exposed to either policy (ours: trained / collected by any head / evaluated; adapted TV: the 280 g302c variants), init free of every stored use of its base task,
# Objects variants have ONE start state (reset check: init file shape (1, ...)), so their only start state is init 0 and "fresh" can only mean an unseen variant.
# Not frozen; no cell is run. Writes results/cells_d1.json with a sha256 of the canonical list.
import json,collections,re,hashlib,numpy as np
P='experiments/E-0059/results/probes/'; I=P+'inputs/'; R='experiments/E-0059/results/'
V=json.load(open(I+'universe.json'))['V']; info={v['task']:v for v in V}; marks=json.load(open(I+'marks.json'))
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; bases=sorted({v['base'] for v in V})
def tasks_of(f): return {int(re.search(r'--task (\d+)',l).group(1)) for l in open(I+f)}
OURS_TRAIN=tasks_of('g297c.jobs')|tasks_of('g375.jobs'); TV_TRAIN=tasks_of('g302c.jobs')
used=collections.defaultdict(set); marked=collections.defaultdict(set); kind=collections.defaultdict(set)
for k,v in marks.items():
    t,i=map(int,k.split('_')); marked[t].add(i); used[info[t]['base']].add(i) if t in info else None
    for x in v: kind[t].add(x.split(':')[0])
# plain base tasks 0-9: their inits (train 0-4, 20-29) are base-level; marks for ids 0-9 are in marks.json via the same keys
for f_ in ('g134.jobs','g139.jobs'):   # plain base tasks 0-9, training episodes of the head in use (dagger_r1 / dagger_r2): inits init0 .. init0+eps-1
    for l in open(I+f_):
        t_=int(re.search(r'--task (\d+)',l).group(1)); i0=int(re.search(r'--init0 (\d+)',l).group(1)); n_=int(re.search(r'--eps (\d+)',l).group(1)); used[info[t_]['base']].update(range(i0,i0+n_)) if t_ in info else None
for t_ in TV_TRAIN|OURS_TRAIN:   # collection jobs: 2 episodes from init 0, before the reset-drift fix the used inits may be 0-4 (inferred): all of 0-4
    used[info[t_]['base']].update(range(0,5))
# p3 fix: (1) the plain base tasks 0-9 of g134/g139 (dagger_r1/dagger_r2: our head's plain training) were credited by LIBERO-Plus id in p2 (ids 0-9 = Background variants of one base task);
# (2) the harness before 2026-12-02 advanced the init index after every successful episode (rt_eval_exp.py:463-466): the inits really used by every collection are those of code/p3_drift.py (results/probes/p3/inits_drift.json)
DR=json.load(open(P+'p3/inits_drift.json'))
for b_ in bases:
    for d_ in ('dagger_r1','dagger_r2','dagger_bcall_Sp','raw_bcall_Sp','dagger_sp_para','dagger_sp_canon'): used[b_].update(DR[b_][d_])
free={b:sorted(set(range(50))-used[b]) for b in bases}
def exposure(t):
    e_ours=(t in OURS_TRAIN)*4+('train' in kind[t])*4; e_tv=(t in TV_TRAIN)*4; e_other=('collect(other head)' in kind[t])*2
    return (max(e_ours,e_tv)+e_other, len(marked[t]), t)   # rank: trained/collected first, then number of evaluated inits
cells={}; rng=np.random.RandomState(20261201)
panel=[];dev=[];half=[]
dev_pool={}; pan_pool={}
for b in bases:
    f=free[b]; k=min(14,len(f)-1)
    pan_pool[b]=f[:k]; dev_pool[b]=f[k:]
spill=[]
for f in fam:
    for b in bases:
        cand=[v['task'] for v in V if v['family']==f and v['base']==b and v['task']>=10]
        cand=sorted(cand,key=exposure); pick=cand[:4]
        for j,t in enumerate(pick[:3]):
            if f=='Objec': init=0
            else: init=pan_pool[b][(7*fam.index(f)+j*3+bases.index(b))%len(pan_pool[b])]
            panel.append(dict(task=t,init=init,family=f,base=b,slot=j,exposure_ours=int(t in OURS_TRAIN or 'train' in kind[t]),exposure_tv=int(t in TV_TRAIN),evaluated_inits=len(marked[t])))
        if len(pick)>=4:
            t=pick[3]; init=0 if f=='Objec' else dev_pool[b][(fam.index(f)+bases.index(b))%len(dev_pool[b])]
            dev.append(dict(task=t,init=init,family=f,base=b,exposure_ours=int(t in OURS_TRAIN or 'train' in kind[t]),exposure_tv=int(t in TV_TRAIN),evaluated_inits=len(marked[t])))
half=[c for c in panel if c['slot']<2]
assert len(panel)==210 and len(half)==140, (len(panel),len(half)); 
ids=lambda L:{(c['task'],c['init']) for c in L}
assert not ids(panel)&ids(dev); assert len({c['task'] for c in panel}&{c['task'] for c in dev})==0
out=dict(note='E-0059 p2 proposal, not frozen, no cell run. cell = (task id of libero_spatial LIBERO-Plus variant, init index); episode seed rule of the harness: init0 = init, eps = 1.',panel210=panel,half140=half,dev70=dev,free_inits_of_base={b:free[b] for b in bases},panel_init_pool={b:pan_pool[b] for b in bases},dev_init_pool={b:dev_pool[b] for b in bases})
canon=json.dumps(dict(panel210=panel,half140=half,dev70=dev),sort_keys=True); out['sha256_of_lists']=hashlib.sha256(canon.encode()).hexdigest()
json.dump(out,open(R+'cells_d1.json','w'),indent=1)
L=[]; pr=lambda *a:L.append(' '.join(str(x) for x in a))
pr('# p3 part 3 (rebuild after the plain-training fix): panel proposal (results/cells_d1.json, sha256 of lists',out['sha256_of_lists'],')\n')
pr('Free inits (of 50) per base task (no stored use of any kind by any variant of the base task):',{b[-24:]:len(free[b]) for b in bases}); pr('Panel init pool per base (first 14 free) / dev pool (the rest):',{b[-24:]:(len(pan_pool[b]),len(dev_pool[b])) for b in bases})
pr('\nObjects family: every Objects variant has exactly 1 start state (init file shape (1,...)); only init 0 exists. Panel Objects cells are unseen variants at init 0.\n')
for nm,L_ in (('panel 210',panel),('half 140',half),('dev 70',dev)):
    pr('##',nm,'cells',len(L_),'; per family',dict(collections.Counter(c['family'] for c in L_)),'; per base',dict(collections.Counter(c['base'][-22:] for c in L_)))
    pr('  variants exposed in training: ours',sum(c['exposure_ours'] for c in L_),'adapted TV',sum(c['exposure_tv'] for c in L_),'; with a stored evaluation at another init:',sum(c['evaluated_inits']>0 for c in L_),'; distinct variants',len({c['task'] for c in L_}),'; distinct (base,init)',len({(c['base'],c['init']) for c in L_}))
    ex=collections.defaultdict(lambda:[0,0,0])
    for c in L_:
        e=ex[c['family']]; e[0]+=1; e[1]+=c['exposure_ours']; e[2]+=c['exposure_tv']
    pr('  by family (cells, ours-trained variants, TV-trained variants):',dict(ex))
open(P+'p3_panel.md','w').write('\n'.join(L)); print('\n'.join(L))
