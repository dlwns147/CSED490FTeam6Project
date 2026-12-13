import sys,json,gzip,numpy as np
A,B=sys.argv[1],sys.argv[2]; out=[]
for t in open('experiments/E-0044/code/fid.cells').read().split():
    a=json.load(gzip.open(f'{A}/e_p{t}.pt.json.gz','rt')); b=json.load(gzip.open(f'{B}/e_p{t}.pt.json.gz','rt'))
    pa,pb=np.array(a['pose']),np.array(b['pose']); same=pa.shape==pb.shape
    out.append(dict(cell='p'+t,ticks=(len(a['ticks']),len(b['ticks'])),ok=(a['rows'][0]['ok'],b['rows'][0]['ok']),max_pose_diff=float(np.abs(pa-pb).max()) if same else None,pred_equal=a['pred']==b['pred'],contacts_equal=a['cev']==b['cev']))
    print(out[-1])
json.dump(out,open(sys.argv[3],'w'))
