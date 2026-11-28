# Q19: build the keep list for grip-filtered self-imitation. Keeps every success at <= 7.5 cm/s, and 10 cm/s successes whose hand-bowl
# xy distance at the lift (first step 3 cm up) is 3.6-5.0 cm (a rim grip). Rule in QUEUE.md Q19.
#   python q19_keep.py '/SSD/dl_imp_vla/si/r4q_x4dn3/c_*.json' out.json
import json,glob,sys,collections,numpy as np
K=[]; C=collections.Counter()
for f in sorted(glob.glob(sys.argv[1])):
    for r in json.load(open(f))['rows']:
        if not r['ok']: continue
        v=r['v']
        if v<=7.5: K.append([f.replace('.json','.npz'),r['ep']]); C[f'v{v} kept']+=1; continue
        T=np.array(r['tr'],float); o=T[:,1:4]; h=T[:,4:7]; L=np.where(o[:,2]-o[0,2]>=0.03)[0]
        if not len(L): C['v10 no lift']+=1; continue
        d=100*np.linalg.norm((h-o)[int(L[0]),:2])
        if 3.6<=d<=5.0: K.append([f.replace('.json','.npz'),r['ep']]); C['v10 rim grip kept']+=1
        else: C['v10 off-rim dropped']+=1
json.dump(K,open(sys.argv[2],'w')); print(len(K),dict(sorted(C.items())))
