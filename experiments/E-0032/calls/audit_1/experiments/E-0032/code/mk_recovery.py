# E-0032: build recovery-segment files from takeover replays. python mk_recovery.py REPLAY_DIR OUT_DIR
# Keeps, from each replay episode that SUCCEEDED after the teacher took over, only the frames from the takeover step on (tk true). Output npz files
# carry F, st, act, lbl, ep (renumbered from 0), ok (all True), tk (all True) in the format train_t2.py --dagger reads (task, desc, copied).
import numpy as np,glob,os,sys,json
src,dst=sys.argv[1:3]; os.makedirs(dst,exist_ok=True); stat=[]
for f in sorted(glob.glob(src+'/r_*.npz')):
    z=np.load(f,allow_pickle=True); e=z['ep']; ok=z['ok']; tk=z['tk'] if 'tk' in z.files else np.zeros(len(e),bool); j=json.load(open(f[:-4]+'.json'))['rows']
    eps=np.unique(e); tried=[x for x in eps if tk[e==x].any()]; succ=[x for x in tried if ok[x-eps.min()]]
    stat.append(dict(file=os.path.basename(f),task=int(z['task']),eps=len(eps),tried=len(tried),succ=len(succ),n_frames=int(sum((tk&(e==x)).sum() for x in succ))))
    if not succ: continue
    m=np.isin(e,succ)&tk; ne=np.searchsorted(np.array(succ),e[m])
    kw={k:z[k][m] for k in ('F','st','act','lbl')}
    np.savez(os.path.join(dst,os.path.basename(f)),ep=ne,ok=np.ones(len(succ),bool),tk=np.ones(m.sum(),bool),task=z['task'],desc=z['desc'],xinst=z['xinst'],**kw)
json.dump(stat,open(os.path.join(dst,'_stat.json'),'w')); print(len(stat),'files;',sum(s['tried'] for s in stat),'attempts;',sum(s['succ'] for s in stat),'successes;',sum(s['n_frames'] for s in stat),'frames')
