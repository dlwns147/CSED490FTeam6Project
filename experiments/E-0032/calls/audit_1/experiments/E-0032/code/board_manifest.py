# E-0032: board cells (stage B) frozen BEFORE stage-S scoring. 10 LIBERO-10 tasks x 10 LIBERO-Plus L10 variant ids, not in the 105 eval panel, not in the 280 training ids
# (nor any collection id), ranked within a task by sha256("e0032-board|<task>|<id>"), first 10. variant id = task_classification id - 1 (recon_lib.py convention).
import json,hashlib,os,collections
here=os.path.dirname(os.path.abspath(__file__))
C=json.load(open('/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'))['libero_10']
EV={int(x) for x in open(here+'/eval_plus_ids.txt').read().split()}; TR={int(x) for x in open(here+'/train_plus_ids.txt').read().split()}
ST=['KITCHEN_SCENE3_turn_on','KITCHEN_SCENE4_put_the_black_bowl','KITCHEN_SCENE6_put_the_yellow','KITCHEN_SCENE8_put_both','LIVING_ROOM_SCENE1_put_both','LIVING_ROOM_SCENE2_put_both_the_alphabet','LIVING_ROOM_SCENE2_put_both_the_cream','LIVING_ROOM_SCENE5','LIVING_ROOM_SCENE6','STUDY_SCENE1']
by=collections.defaultdict(list)
for e in C:
    vid=e['id']-1
    for i,s in enumerate(ST):
        if e['name'].startswith(s): by[i].append((hashlib.sha256(f'e0032-board|{i}|{vid}'.encode()).hexdigest(),vid,e['category'],e['name'])); break
out=[]
for i in range(10):
    c=sorted(x for x in by[i] if x[1] not in EV and x[1] not in TR)[:10]; assert len(c)==10,(i,len(c))
    out+= [dict(stem=ST[i],stem_idx=i,variant_id=v,category=cat,name=n) for _,v,cat,n in c]
assert not {o['variant_id'] for o in out}&(EV|TR); assert len({o['variant_id'] for o in out})==100
json.dump(dict(rule="10 tasks x 10 Plus L10 variant ids not in eval panel (105) nor training ids (280); sha256(e0032-board|task|id) rank",cells=out),open(here+'/../results/board_manifest.json','w'),indent=0); print(len(out),collections.Counter(o['category'] for o in out))
