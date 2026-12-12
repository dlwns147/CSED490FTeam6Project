# E-0039 p1: freeze the 210-scene panel. Scenes = (panel variant task, fresh init). Pure json/hashlib; deterministic from seed 20261213.
import json,re,os,hashlib,collections,glob
S='/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla'; B=f'{S}/bench/libero_plus/libero/libero'; SEED=20261213
cls=json.load(open(f'{B}/benchmark/task_classification.json'))['libero_spatial']
bases=sorted(os.path.basename(f)[:-len('.pruned_init')] for f in glob.glob(f'{B}/init_files/libero_spatial/*.pruned_init'))
assert len(bases)==10
panel=[]  # the board panel (g339): 210 tasks at init 0
for l in open(f'{S}/rt/g339.jobs'):
    m=re.search(r'--task (\d+).*pibcallSp_(\w+)_sc',l); panel.append((int(m.group(1)),m.group(2)))
def base_of(name):
    c=[b for b in bases if name.startswith(b)]; assert len(c)>=1,name; return max(c,key=len)
# used (task, init): E-0029 + board panel = panel tasks at init 0; E-0038 = dev cells (panel tasks) at init 40; init 0 and 40 excluded for all
used=collections.defaultdict(set)
for t,f in panel: used[t]|={0,40}
def h(*k): return int(hashlib.sha256('|'.join(map(str,k)).encode()).hexdigest()[:12],16)
# Balanced layout 21 per base task x 30 per family cannot be met with one init per panel task (panel tasks per base task 15-30), so a task may carry several scenes
# (different fresh inits). x[b][f] = scenes per cell: min-cost flow, unit k of a cell costs 0 for k<=n_bf (tasks available) else (k-n_bf) (extra inits on reused tasks).
info={t:(f,cls[t]['name']) for t,f in panel}
tb={t:base_of(info[t][1]).replace('pick_up_the_black_bowl_','').replace('_and_place_it_on_the_plate','') for t in info}
BT=sorted(set(tb.values())); FM=sorted({f for _,f in panel}); n={(b,f):0 for b in BT for f in FM}
for t,f in panel: n[(tb[t],f)]+=1
# nodes: S, b:*, f:*, T ; edges with capacity, cost
E=[]; G=collections.defaultdict(list)
def add(u,v,c,w): G[u].append(len(E)); E.append([u,v,c,w]); G[v].append(len(E)); E.append([v,u,0,-w])
for b in BT: add('S','b'+b,21,0)
for f in FM: add('f'+f,'T',30,0)
for b in BT:
    for f in FM:
        if n[(b,f)]>0:
            for k in range(1,22): add('b'+b,'f'+f,1,0 if k<=n[(b,f)] else k-n[(b,f)])
flow=0
while flow<210:
    dist={'S':0}; prev={}
    for _ in range(200):
        ch=False
        for i,(u,v,c,w) in enumerate(E):
            if c>0 and u in dist and dist[u]+w<dist.get(v,1e9): dist[v]=dist[u]+w; prev[v]=i; ch=True
        if not ch: break
    assert 'T' in dist,'infeasible'
    v='T'
    while v!='S': i=prev[v]; E[i][2]-=1; E[i^1][2]+=1; v=E[i][0]
    flow+=1
x={(b,f):0 for b in BT for f in FM}
for i in range(0,len(E),2):
    u,v,c,w=E[i]
    if u.startswith('b') and u!='S' and v.startswith('f') and v!='T': x[(u[1:],v[1:])]+=E[i+1][2]
assert all(sum(x[(b,f)] for f in FM)==21 for b in BT) and all(sum(x[(b,f)] for b in BT)==30 for f in FM)
bytf=collections.defaultdict(list)
for t,f in sorted(panel): bytf[(tb[t],f)].append(t)
scenes=[]; keys=[]
for (b,f),m in sorted(x.items()):
    ts=sorted(bytf[(b,f)],key=lambda t:h(SEED,'order',t))
    for j in range(m):  # round-robin over the cell's tasks; each (task,init) unique, inits fresh
        t=ts[j%len(ts)]; taken={s['init'] for s in scenes if s['task']==t}
        elig=[i for i in range(50) if i not in used[t] and i not in taken]
        init=sorted(elig,key=lambda i:h(SEED,'init',t,i))[0]
        seeds={r:{'client_seed':1000+h(SEED,'client',t,init,r)%900000,'reset_seed':1000+h(SEED,'reset',t,init,r)%900000} for r in (1,2)}
        scenes.append({'task':t,'family':f,'category':cls[t]['category'],'name':cls[t]['name'],'base_task':b,'init':init,'pairs':seeds})
        for arm in ('hef','float'):
            for r in (1,2): keys.append(f'{f}_t{t}_i{init}_{arm}_r{r}')
cnt=collections.Counter((s['base_task'],s['family']) for s in scenes); reuse=collections.Counter(s['task'] for s in scenes)
ok={'n':len(scenes),'unique_task_init':len({(s['task'],s['init']) for s in scenes}),'per_family':dict(collections.Counter(s['family'] for s in scenes)),'per_base':dict(collections.Counter(s['base_task'] for s in scenes)),'inits_0_or_40':sum(s['init'] in(0,40) for s in scenes),'tasks_used':len(reuse),'tasks_with_2plus_scenes':sum(v>1 for v in reuse.values()),'max_scenes_per_task':max(reuse.values()),'keys':len(keys),'unique_keys':len(set(keys))}
allseeds=[v for s in scenes for r in s['pairs'].values() for v in r.values()]; ok['seed_values']=len(allseeds); ok['distinct_seed_values']=len(set(allseeds))
json.dump({'seed':SEED,'excluded':'every (task,init) of E-0029 (init 0), the board panel g339 (init 0), E-0038 (init 40); init 0 and 40 for all','summary':ok,'scenes':scenes},open('experiments/E-0039/manifest/panel.json','w'),indent=1)
json.dump(keys,open('experiments/E-0039/manifest/result_keys.json','w'))
print(json.dumps(ok,indent=1))
fams=sorted({s['family'] for s in scenes}); print('base task x family'); print('base\\fam',*fams)
for b in sorted({s['base_task'] for s in scenes}): print(b,*[cnt[(b,f)] for f in fams])
