# E-0046 p3 step 1: strata counts n_tf of the 105 evaluation ids and 2 dev ids per occupied stratum (sha256 order of "e46-p3|task|family|Plus ID")
import json,os,hashlib,collections
R='/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0032/code/'; here=os.path.dirname(os.path.abspath(__file__))
C=json.load(open('/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'))['libero_10']
EV=[int(x) for x in open(R+'eval_plus_ids.txt').read().split()]; TR={int(x) for x in open(R+'train_plus_ids.txt').read().split()}
P2={d['vid'] for d in json.load(open(here+'/dev_cells.json'))}
ST=['KITCHEN_SCENE3_turn_on','KITCHEN_SCENE4_put_the_black_bowl','KITCHEN_SCENE6_put_the_yellow','KITCHEN_SCENE8_put_both','LIVING_ROOM_SCENE1_put_both','LIVING_ROOM_SCENE2_put_both_the_alphabet','LIVING_ROOM_SCENE2_put_both_the_cream','LIVING_ROOM_SCENE5','LIVING_ROOM_SCENE6','STUDY_SCENE1']
def task(n):
    for i,s in enumerate(ST):
        if n.startswith(s): return i
info={e['id']-1:(task(e['name']),e['category'],e['name']) for e in C}
n=collections.Counter((info[v][0],info[v][1]) for v in EV); assert len(EV)==105==sum(n.values())
cand=collections.defaultdict(list)
for v,(t,c,nm) in info.items():
    if v not in set(EV) and v not in TR and v not in P2 and t is not None: cand[(t,c)].append(v)
sel=[]; short=[]
for (t,c),k in sorted(n.items()):
    h=sorted(cand[(t,c)],key=lambda v:hashlib.sha256(f'e46-p3|{t}|{c}|{v}'.encode()).hexdigest())
    if len(h)<2: short.append((t,c,len(h)))
    for v in h[:2]: sel.append(dict(task=t,category=c,vid=v,name=info[v][2],n_tf=k,eligible=len(h)))
ids=[s['vid'] for s in sel]
chk=dict(n_strata=len(n),n_dev=len(sel),unique=len(set(ids))==len(ids),disjoint_eval=not set(ids)&set(EV),disjoint_train=not set(ids)&TR,disjoint_p2=not set(ids)&P2,shortage=short,coverage_ok=not short and len(sel)==2*len(n))
json.dump(dict(strata=[dict(task=t,category=c,n_tf=k) for (t,c),k in sorted(n.items())],cells=sel,checks=chk),open(here+'/p3_cells.json','w'),indent=1)
print(chk); print(sorted(n.items()))
