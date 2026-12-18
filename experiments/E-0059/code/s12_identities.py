# E-0059 p1 steps 1-2: identity marks for every LIBERO-Plus Spatial variant x init, and the disjoint panel sizes. Pure json/py; no policy, no simulator.
import json,re,os,glob,collections,sys
S='/login-scratch/claude-9112/s/112756390373/scratchpad'; B='/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero'
OUT='experiments/E-0059/results/probes'
cls=json.load(open(f'{B}/benchmark/task_classification.json'))['libero_spatial']
bases=sorted(os.path.basename(f)[:-len('.pruned_init')] for f in glob.glob(f'{B}/init_files/libero_spatial/*.pruned_init'))
short={'Background Textures':'Backg','Camera Viewpoints':'Camer','Language Instructions':'Langu','Light Conditions':'Light','Objects Layout':'Objec','Robot Initial States':'Robot','Sensor Noise':'Senso'}
def base_of(n): return max([b for b in bases if n.startswith(b)],key=len).replace('pick_up_the_black_bowl_','').replace('_and_place_it_on_the_plate','')
V=[dict(task=i,family=short[v['category']],base=base_of(v['name']),level=v['difficulty_level'],name=v['name']) for i,v in enumerate(cls)]
rows=json.load(open(S+'/rec/ledger_rows.json')); jex=json.load(open(S+'/rec/job_exps.json'))
# marks: (task,init)-> set of strings
M=collections.defaultdict(set)
TRAIN_HEAD={'g297c':'train:dagger_bcall_Sp (g297c, π0.5 rollouts, student t2_ours_dagger2)','g375':'train:dagger_sp_para (g375, text table bcall_text_para)'}
TRAIN_CTL={'g376':'train(control head only):dagger_sp_canon (g376)'}
for r in rows:
    if r['task']<10: continue          # ids 0-9 are ambiguous between plain Spatial and Plus: handled separately
    g=r['job'].replace('.run','')
    drift=1 if r['rec'] else 0
    inits=range(r['init0'],r['init0']+r['eps']+(3 if (r['rec'] and r['eps']>1) else 0))  # collections before 2026-12-02: reset drift (inferred up to +3)
    if r['rec']:
        k=TRAIN_HEAD.get(g) or TRAIN_CTL.get(g) or f'collect(other head):{g}'
        for i in inits: M[(r['task'],i)].add(k+(' [init inferred, reset drift]' if r['eps']>1 else ''))
    else:
        ex=','.join(e for e in jex.get(r['job'],jex.get(g,[]))[:3]) or '?'
        for i in range(r['init0'],r['init0']+r['eps']): M[(r['task'],i)].add(f'eval:{g}({ex})')
# E-0049 panel and E-0038 dev init 40 (panel tasks)
pan=json.load(open('experiments/E-0049/manifest/panel.json'))
for s in pan['scenes']: M[(s['task'],s['init'])].add('eval:E-0049 panel (HEF vs float, board)')
g339=[int(re.search(r'--task (\d+)',l).group(1)) for l in open(S+'/jobs/g339.jobs') if l.strip()]
for t in g339: M[(t,40)].add('dev:E-0038 dev cells (init 40, per E-0049 p1)')
json.dump({f'{t}_{i}':sorted(m) for (t,i),m in M.items()},open(S+'/rec/marks.json','w'))
head_used=lambda m:any(x.startswith('train:') or 'other head' in x for x in m)
def cat(t,i):
    m=M.get((t,i),set())
    if any(x.startswith('train:') for x in m): return 'train(head in use)'
    if any(x.startswith('train(control') for x in m): return 'train(control head)'
    if any('other head' in x for x in m): return 'collect(other head)'
    if any(x.startswith('dev:') for x in m): return 'dev'
    if any(x.startswith('eval:') for x in m): return 'eval'
    return 'never'
fam=sorted(short.values()); BT=sorted({v['base'] for v in V})
# variant-level status (any init) and per (variant) set of used inits
vstat={}
for v in V:
    t=v['task']; used={i for (tt,i) in M if tt==t}
    c=collections.Counter(cat(t,i) for i in used)
    vstat[t]=dict(used_inits=sorted(used),cats=sorted(set(cat(t,i) for i in used)))
tab=collections.Counter(); free=collections.defaultdict(list)
for v in V:
    cs=vstat[v['task']]['cats']; key=('never' if not cs else '+'.join(cs)); tab[(v['family'],key)]+=1
    if v['task']>=10 and not cs: free[(v['family'],v['base'])].append(v['task'])
# plain ids 0-9 ambiguity
amb=[v['task'] for v in V if v['task']<10]
with open(OUT+'/p1_identities.md','w') as f:
    f.write('# identities (step 1): Spatial variants by family and the marks of any init\n\n| family | n variants | never used | used marks (variants) |\n|---|---|---|---|\n')
    for fm in fam:
        n=sum(1 for v in V if v['family']==fm); nv=tab.get((fm,'never'),0)
        oth=', '.join(f'{k}: {c}' for (ff,k),c in sorted(tab.items()) if ff==fm and k!='never')
        f.write(f'| {fm} | {n} | {nv} | {oth} |\n')
    f.write(f'\nVariant ids 0-9 (first 10 Background variants) are ambiguous with plain LIBERO Spatial tasks 0-9 in job files; excluded from "never" counts ({len(amb)} variants).\n')
# base task x family free variants
with open(OUT+'/p1_unseen_by_cell.md','w') as f:
    f.write('# unseen variants (no mark of any kind, any init) per family x base task\n\n| base task | '+' | '.join(fam)+' | all |\n|---|'+'---|'*(len(fam)+1)+'\n')
    tot=collections.Counter()
    for b in BT:
        r=[len(free[(fm,b)]) for fm in fam]; f.write(f'| {b} | '+' | '.join(map(str,r))+f' | {sum(r)} |\n')
        for fm,x in zip(fam,r): tot[fm]+=x
    f.write('| all | '+' | '.join(str(tot[fm]) for fm in fam)+f' | {sum(tot.values())} |\n')
    # variants per cell total
    f.write('\n# all variants per family x base task\n\n| base task | '+' | '.join(fam)+' |\n|---|'+'---|'*len(fam)+'\n')
    for b in BT: f.write(f'| {b} | '+' | '.join(str(sum(1 for v in V if v['family']==fm and v['base']==b)) for fm in fam)+' |\n')
json.dump(dict(V=V,free={f'{a}|{b}':t for (a,b),t in free.items()}),open(S+'/rec/universe.json','w'))
print(open(OUT+'/p1_identities.md').read()); print(open(OUT+'/p1_unseen_by_cell.md').read())
