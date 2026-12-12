# E-0035: counts of the collected dynamic set per family and task from the rec npz (in-container: python collect_stats.py NPZ_DIR OUT_PREFIX)
# per task: episodes, student successes, recorded states, labelled states (= teacher queries, wm=1), label wall time (s, sum of per-query ms), init states used
import sys,glob,re,json,numpy as np,collections
d,out=sys.argv[1:3]; C=collections.defaultdict(lambda:dict(eps=0,succ=0,states=0,queries=0,label_s=0.0,files=0))
for f in sorted(glob.glob(d+'/*.npz')):
    m=re.match(r'(F\d)_(.+)_t(\d+)_c\d+\.npz',f.split('/')[-1]); z=np.load(f,allow_pickle=True); c=C[(m.group(1),int(m.group(3)))]
    c['files']+=1; c['eps']+=len(z['ok']); c['succ']+=int(np.sum(z['ok'])); c['states']+=len(z['st']); c['queries']+=int(z['wm'].sum()); c['label_s']+=float(z['qt'].sum())/1e3
L=['| family | task | files | episodes | student successes | recorded states | labelled states (= queries) | label wall s |','|---|---|---|---|---|---|---|---|']
for k,v in sorted(C.items()): L.append(f"| {k[0]} | {k[1]} | {v['files']} | {v['eps']} | {v['succ']} | {v['states']} | {v['queries']} | {v['label_s']:.0f} |")
for fam in ('F2','F3'):
    v={q:sum(x[q] for k,x in C.items() if k[0]==fam) for q in ('files','eps','succ','states','queries','label_s')}; L.append(f"| {fam} total | all | {v['files']} | {v['eps']} | {v['succ']} | {v['states']} | {v['queries']} | {v['label_s']:.0f} |")
open(out+'.md','w').write('\n'.join(L)+'\n'); json.dump({f'{k[0]}_t{k[1]}':v for k,v in C.items()},open(out+'.json','w')); print('\n'.join(L))
