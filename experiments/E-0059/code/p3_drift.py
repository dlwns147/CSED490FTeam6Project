# E-0059 p3 part 3: start states really used by the collections, with the reset drift of the harness before the 2026-12-02 fix (rt_eval_exp.py:463-466): episode k used init0 + k + (number of earlier episodes of the job that ended the env, i.e. succeeded).
# from the rows of the job-output files (p3_units_gs11.json: per episode ok flag in file order). Plain tasks 0-9 -> bases in the LIBERO-Spatial order.
import json,collections
P='experiments/E-0059/results/probes/'; U=json.load(open(P+'inputs/p3_units_gs11.json')); V={v['task']:v for v in json.load(open(P+'inputs/universe.json'))['V']}
PLAIN=['between_the_plate_and_the_ramekin','next_to_the_ramekin','from_table_center','on_the_cookie_box','in_the_top_drawer_of_the_wooden_cabinet','on_the_ramekin','next_to_the_cookie_box','on_the_stove','next_to_the_plate','on_the_wooden_cabinet']
bases=sorted({v['base'] for v in V.values()}); assert set(PLAIN)==set(bases),(set(PLAIN)^set(bases))
used=collections.defaultdict(lambda:collections.defaultdict(set)); out=[]
for d in ('dagger_r1','dagger_r2','dagger_bcall_Sp','dagger_sp_para','raw_bcall_Sp','dagger_sp_canon'):
    byfile=collections.defaultdict(list)
    for u in U[d]['units']: byfile[u['file']].append(u)
    for f,us in byfile.items():
        us=sorted(us,key=lambda u:u['ep']); s=0
        for u in us:
            init=u['init']-u['ep']+u['ep']+s if False else (u['init']-u['ep'])+u['ep']+s
            t=u['task']; base=PLAIN[t] if d in ('dagger_r1','dagger_r2') else V[t]['base']
            used[d][base].add(init); u['init_drift']=init; s+=int(u['ok'])
    out.append((d,sorted({u['init_drift'] for u in U[d]['units']}),sorted({u['init'] for u in U[d]['units']})))
for d,a,b in out: print(d,'inits with drift rule',a,'nominal',b)
r=collections.defaultdict(set)
for d in used:
    for b,s in used[d].items(): r[b]|=s
c=json.load(open('experiments/E-0059/results/cells_d1.json'))
tot=set(); print('| base | inits by drift rule (r1/r2 plain) | panel/dev cells with those inits |')
for b in bases:
    pl=used['dagger_r1'][b]|used['dagger_r2'][b]
    hit=[(x['task'],x['init']) for k in ('panel210','dev70') for x in c[k] if x['base']==b and x['family']!='Objec' and x['init'] in pl]
    print('|',b[-24:],'|',sorted(pl),'|',len(hit),hit[:4],'|')
json.dump({b:{d:sorted(used[d][b]) for d in used} for b in bases},open(P+'p3/inits_drift.json','w'))
print('collection inits (all bases):',{d:sorted(set().union(*[used[d][b] for b in bases])) for d in ('dagger_bcall_Sp','dagger_sp_para','raw_bcall_Sp','dagger_sp_canon')})
