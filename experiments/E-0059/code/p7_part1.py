# E-0059 p7 part 1: exposure of the 210 panel cells (and, for the table, the rebuilt dev70) against both policies' training units, every stored selection / development set and every recorded run (p3's inventories, not redone: marks.json, p3_units_gs11.json, inits_drift.json; E-0058's inventory of the plain-task runs).
import json,collections,re
E='experiments/E-0059/results/'; I=E+'probes/inputs/'; P=E+'probes/'; c=json.load(open(E+'cells_d1.json')); marks=json.load(open(I+'marks.json')); U=json.load(open(I+'p3_units_gs11.json')); drift=json.load(open(P+'p3/inits_drift.json'))
V={v['task']:v for v in json.load(open(I+'universe.json'))['V']}; L=json.load(open(I+'langs.json')); names=set(json.load(open(I+'g339_names.json'))); inv=json.load(open('experiments/E-0058/results/inventory.json'))
old=json.load(open(P+'p3/cells_d1_p2_version.json'))
PLAIN=['between_the_plate_and_the_ramekin','next_to_the_ramekin','from_table_center','on_the_cookie_box','in_the_top_drawer_of_the_wooden_cabinet','on_the_ramekin','next_to_the_cookie_box','on_the_stove','next_to_the_plate','on_the_wooden_cabinet']  # LIBERO-Spatial plain task order 0-9
OURS=('dagger_bcall_Sp','dagger_sp_para','dagger_sp_canon','dagger_r1','dagger_r2'); RIV=('raw_bcall_Sp',)
tk=lambda ds:{u['task'] for d in ds for u in U[d]['units']}; tr_o,tr_r=tk(OURS),tk(RIV)
str_o={L[str(t)] for t in tr_o}; str_r={L[str(t)] for t in tr_r}
lay_o={(b,i) for b,dd in drift.items() for d in OURS for i in dd.get(d,[])}; lay_r={(b,i) for b,dd in drift.items() for d in RIV for i in dd.get(d,[])}
mk_task=collections.defaultdict(dict)   # task -> init -> kinds
mk_lay=collections.defaultdict(set)     # (base, init) -> kinds seen on any variant of the base
for k,v in marks.items():
    t,i=map(int,k.split('_')); mk_task[t][i]=v
    if t in V:
        for x in v: mk_lay[(V[t]['base'],i)].add(x.split(':')[0].split('(')[0])
mk_str={L[str(t)] for t in mk_task if str(t) in L}
inv_lay={(PLAIN[int(j)],int(i)) for j,d in inv.items() for i in d['used']}
oldcells={(x['task'],x['init']) for k in ('panel210','half140','dev70') for x in old.get(k,[])} if isinstance(old,dict) else set()
devc={(x['task'],x['init']) for x in c['dev70']}; dev_lay={(x['base'],x['init']) for x in c['dev70']}
def exposure(x):
    t,i,b=x['task'],x['init'],x['base']; s=L[str(t)]; seen_other=sorted(j for j in mk_task.get(t,{}) if j!=i)
    return dict(task=t,init=i,family=x['family'],base=b,objects=x['family']=='Objec',
      trained_ours_variant=t in tr_o,trained_rival_variant=t in tr_r,variant_start_in_marks=i in mk_task.get(t,{}),variant_other_starts_in_marks=seen_other,variant_any_record=bool(mk_task.get(t)),
      layout_in_training_ours=(b,i) in lay_o,layout_in_training_rival=(b,i) in lay_r,layout_kinds_any_variant=sorted(mk_lay.get((b,i),[])),layout_in_E0058_plain_inventory=(b,i) in inv_lay,
      layout_in_dev70=(b,i) in dev_lay,cell_in_dev70=(t,i) in devc,cell_in_p2_version_lists=(t,i) in oldcells,
      instr_in_training_ours=s in str_o,instr_in_training_rival=s in str_r,instr_in_ours_head_table250=s in names,instr_in_any_recorded_run=s in mk_str)
def summarize(cells,name):
    R=[exposure(x) for x in cells]; fam=sorted({r['family'] for r in R}); T=[]
    fresh_var=lambda r: not r['trained_ours_variant'] and not r['trained_rival_variant'] and not r['variant_any_record']
    fresh_start=lambda r: (not r['layout_in_training_ours'] and not r['layout_in_training_rival'] and not r['layout_kinds_any_variant'] and not r['layout_in_E0058_plain_inventory'] and not r['layout_in_dev70']) if not r['objects'] else None
    reused=lambda r: r['instr_in_training_ours'] or r['instr_in_training_rival'] or r['instr_in_ours_head_table250'] or r['instr_in_any_recorded_run']
    for f in fam+['all']:
        S=[r for r in R if f=='all' or r['family']==f]
        T.append(dict(family=f,n=len(S),fresh_variant=sum(fresh_var(r) for r in S),variant_trained_ours=sum(r['trained_ours_variant'] for r in S),variant_trained_rival=sum(r['trained_rival_variant'] for r in S),variant_with_any_recorded_run=sum(r['variant_any_record'] for r in S),
          variant_seen_at_another_start=sum(bool(r['variant_other_starts_in_marks']) for r in S),start_applicable=sum(not r['objects'] for r in S),fresh_start=sum(bool(fresh_start(r)) for r in S if not r['objects']),
          start_in_training_ours=sum(r['layout_in_training_ours'] for r in S if not r['objects']),start_in_training_rival=sum(r['layout_in_training_rival'] for r in S if not r['objects']),start_used_by_any_variant_record=sum(bool(r['layout_kinds_any_variant']) for r in S if not r['objects']),
          start_in_E0058_plain_inventory=sum(r['layout_in_E0058_plain_inventory'] for r in S if not r['objects']),start_in_dev70=sum(r['layout_in_dev70'] for r in S if not r['objects']),cell_in_dev70=sum(r['cell_in_dev70'] for r in S),cell_in_p2_version_lists=sum(r['cell_in_p2_version_lists'] for r in S),
          instr_reused_any=sum(reused(r) for r in S),instr_in_training_ours=sum(r['instr_in_training_ours'] for r in S),instr_in_training_rival=sum(r['instr_in_training_rival'] for r in S),instr_in_ours_head_table250=sum(r['instr_in_ours_head_table250'] for r in S),instr_in_any_recorded_run=sum(r['instr_in_any_recorded_run'] for r in S)))
    return R,T
out={}
for name in ('panel210','dev70'):
    R,T=summarize(c[name],name); out[name]=dict(cells=R,table=T)
json.dump(out,open(P+'p7/part1.json','w'),indent=1)
md=[]
for name in ('panel210','dev70'):
    T=out[name]['table']; md.append(f'### {name}\n| family | cells | fresh variant (no training by either policy, no recorded run) | variant trained on: ours / rival | variant seen at another start | cells with a start to be fresh | fresh start (layout of base task and init unused by any variant, by either policy, by E-0058 plain runs, by dev70) | start in a training layout: ours / rival | start used by a recorded run of any variant | start in E-0058 inventory | start in dev70 | cell in p2-version lists | instruction reused (any of the four sources) | in training strings ours / rival | in ours head table (250) | in any recorded run |\n|'+'---|'*16)
    for t in T: md.append(f"| {t['family']} | {t['n']} | {t['fresh_variant']} | {t['variant_trained_ours']} / {t['variant_trained_rival']} | {t['variant_seen_at_another_start']} | {t['start_applicable']} | {t['fresh_start']} | {t['start_in_training_ours']} / {t['start_in_training_rival']} | {t['start_used_by_any_variant_record']} | {t['start_in_E0058_plain_inventory']} | {t['start_in_dev70']} | {t['cell_in_p2_version_lists']} | {t['instr_reused_any']} | {t['instr_in_training_ours']} / {t['instr_in_training_rival']} | {t['instr_in_ours_head_table250']} | {t['instr_in_any_recorded_run']} |")
    md.append('')
ob=[r for r in out['panel210']['cells'] if r['objects']]; md.append(f"Objects cells (one start, init 0): {len(ob)}; tasks {sorted(r['task'] for r in ob)}; with a recorded run of the variant: {sum(r['variant_any_record'] for r in ob)}; variant trained on: {sum(r['trained_ours_variant'] or r['trained_rival_variant'] for r in ob)}.")
open(P+'p7/part1_table.md','w').write('\n'.join(md)); print('\n'.join(md))
