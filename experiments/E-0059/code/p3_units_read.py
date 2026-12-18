# E-0059 p3 part 3: read the units file (p3_units_gs11.json, from the job-output files of gs11 turbo_ft) -> units per policy, overlap with job lists, panel cells.
import json,re,collections
P='experiments/E-0059/results/'; I=P+'probes/inputs/'; U=json.load(open(I+'p3_units_gs11.json')); V={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
def tasks_of(f): return {int(re.search(r'--task (\d+)',l).group(1)) for l in open(I+f)}
J={n:tasks_of(n+'.jobs') for n in ('g297c','g375','g302c','g376','g134','g139')}
def tk(d): return {u['task'] for u in U[d]['units']}
out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
for d,jl in (('dagger_bcall_Sp','g297c'),('dagger_sp_para','g375'),('dagger_sp_canon','g376'),('raw_bcall_Sp','g302c'),('dagger_r1','g134'),('dagger_r2','g139')):
    us=U[d]['units']; t=tk(d); ok=sum(u['ok'] for u in us)
    pr(f'- {d}: {len(us)} episodes in {U[d]["n_json"]} job files, {len(t)} tasks, episodes ok {ok}, inits {sorted({u["init"] for u in us})[:12]}{"..." if len({u["init"] for u in us})>12 else ""}, init0 {sorted({u["init"]-u["ep"] for u in us})} seeds {sorted({u["seed"] for u in us})[:3]}, ckpt {sorted({u["ckpt"] for u in us})}, job list {jl}: {len(J[jl])} tasks, same task set: {t==J[jl]}; npz files {U[d]["ext"].get(".npz",0)}')
pr('- dagger_bcall_Sp tasks == raw_bcall_Sp tasks:',tk('dagger_bcall_Sp')==tk('raw_bcall_Sp'),'; g297c == g302c task sets:',J['g297c']==J['g302c'])
# per (task, ep) outcome agreement between our dagger run and the rival's raw run (same variants, same seeds?)
a={(u['task'],u['ep']):u for u in U['dagger_bcall_Sp']['units']}; b={(u['task'],u['ep']):u for u in U['raw_bcall_Sp']['units']}
pr('- same (task, ep) in both runs:',len(set(a)&set(b)),'; same seed:',sum(a[k]['seed']==b[k]['seed'] for k in set(a)&set(b)),'; outcome equal:',sum(a[k]['ok']==b[k]['ok'] for k in set(a)&set(b)),'; both ok:',sum(a[k]['ok'] and b[k]['ok'] for k in set(a)&set(b)),'; ok in raw (the 401 the rival trained on):',sum(u['ok'] for u in b.values()))
fam=collections.Counter(V[u['task']]['family'] for u in U['raw_bcall_Sp']['units'] if u['ok']); pr('- rival\'s 401 successful episodes by family:',dict(fam))
# which base layouts (base, init) do the training episodes cover
lay=collections.defaultdict(set)
for d in ('dagger_bcall_Sp','dagger_sp_para','raw_bcall_Sp'):
    for u in U[d]['units']: lay[d].add((V[u['task']]['base'],u['init']))
pr('- (base, init) layouts: ours-bcall',len(lay['dagger_bcall_Sp']),'sp_para',len(lay['dagger_sp_para']),'raw (rival)',len(lay['raw_bcall_Sp']),'; inits used',sorted({i for _,i in lay['dagger_bcall_Sp']|lay['dagger_sp_para']|lay['raw_bcall_Sp']}))
c=json.load(open(P+'cells_d1.json')); 
for k in ('panel210','half140','dev70'):
    L=c[k]; tr={u['task'] for d in ('dagger_bcall_Sp','dagger_sp_para','raw_bcall_Sp') for u in U[d]['units']}
    lays={(x['base'],x['init']) for x in L}; trl=set().union(*lay.values())
    r12={(V[u['task']]['base'],u['init']) for d in ('dagger_r1','dagger_r2') for u in U[d]['units']}
    pr(f'- {k}: variants trained on by either policy (files): {sum(x["task"] in tr for x in L)}; by ours (bcall+para) {sum(x["task"] in tk("dagger_bcall_Sp")|tk("dagger_sp_para") for x in L)}; by the rival {sum(x["task"] in tk("raw_bcall_Sp") for x in L)}; cells whose (base,init) layout is in a collection layout: {sum((x["base"],x["init"]) in trl for x in L)}, in the plain training layouts of dagger_r1/r2 (base task ids 0-9 mapped by plain order, all bases, inits 20-29): {sum(20<=x["init"]<30 for x in L)}')
pr('- plain training files dagger_r1/dagger_r2: task ids',sorted(tk('dagger_r1')|tk('dagger_r2')),'inits',sorted({u['init'] for d in ('dagger_r1','dagger_r2') for u in U[d]['units']}))
open(P+'probes/p3_units.md','w').write('\n'.join(out)); print('\n'.join(out))
