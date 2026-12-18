# E-0046 p2: development cells = 3 lowest eligible Plus ids per task (vid=id-1, task by name stem as E-0032/board_manifest.py), outside eval_plus_ids.txt and train_plus_ids.txt
import json,os
R='/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0032/code/'
C=json.load(open('/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'))['libero_10']
EV={int(x) for x in open(R+'eval_plus_ids.txt').read().split()}; TR={int(x) for x in open(R+'train_plus_ids.txt').read().split()}
ST=['KITCHEN_SCENE3_turn_on','KITCHEN_SCENE4_put_the_black_bowl','KITCHEN_SCENE6_put_the_yellow','KITCHEN_SCENE8_put_both','LIVING_ROOM_SCENE1_put_both','LIVING_ROOM_SCENE2_put_both_the_alphabet','LIVING_ROOM_SCENE2_put_both_the_cream','LIVING_ROOM_SCENE5','LIVING_ROOM_SCENE6','STUDY_SCENE1']
by={i:[] for i in range(10)}
for e in C:
    v=e['id']-1
    for i,s in enumerate(ST):
        if e['name'].startswith(s):
            if v not in EV and v not in TR: by[i].append((v,e['category'],e['name']))
            break
out=[dict(task=i,vid=v,category=c,name=n) for i in range(10) for v,c,n in sorted(by[i])[:3]]
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/dev_cells.json','w'),indent=0)
print(len(out),[o['vid'] for o in out]); 
# check mapping on eval ids
for v in (100,1012): print(v,[i for i,s in enumerate(ST) if C[v]['name'].startswith(s)])
