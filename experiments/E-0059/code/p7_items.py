# E-0059 p7: item list "TASK INIT ARM" of the 210 panel cells x 2 arms, shard k of n. usage: p7_items.py K N
import json,sys
k,n=int(sys.argv[1]),int(sys.argv[2]); c=json.load(open('experiments/E-0059/results/cells_d1.json'))['panel210']
it=[(x['task'],x['init'],a) for x in c for a in ('ours','rival')]
for j,(t,i,a) in enumerate(sorted(it)):
    if j%n==k: print(t,i,a)
