# A2 / A3 tables: before (original runner + server, 1 job at a time) vs after (seeded threaded server, lazy render, 8 parallel clients), same 30 cells.
import json,glob,sys,os,numpy as np
B,Aft,out=sys.argv[1:4]
def load(d):
    R={}
    for f in sorted(glob.glob(d+'/*.json')):
        j=json.load(open(f)); r=j['rows'][0]; k=os.path.basename(f).split('Sp_')[1].split('_sc')[0]+'_'+f.split('_t')[-1][:-5]
        dec=j.get('prof_dec') or []; ms=j['pi_ms']
        tt=None
        try: s,e,rc=open(f.replace('.json','.log.t')).read().split(); tt=float(e)-float(s)
        except Exception: pass
        R[k]=dict(ok=bool(r['ok']),t=r['t'],dd=r['dd'],pi=ms,wall=tt,prof=j.get('prof'),kind=k.split('_')[0])
    return R
b,a=load(B),load(Aft); cells=sorted(set(b)&set(a)); L=[]
def q(x,p): return float(np.percentile(x,p))
L.append(f'cells: before {len(b)}, after {len(a)}, common {len(cells)}\n')
L.append('## A2 success (panel of 30)\n\n| group | n | before success | after success | cells that flip (b->a) | steps median b/a |\n|---|---|---|---|---|---|')
for g in ['Robot','Langu','all']:
    cs=[c for c in cells if g=='all' or b[c]['kind']==g]
    sb=sum(b[c]['ok'] for c in cs); sa=sum(a[c]['ok'] for c in cs); fl=[c for c in cs if b[c]['ok']!=a[c]['ok']]
    L.append(f"| {g} | {len(cs)} | {sb}/{len(cs)} | {sa}/{len(cs)} | {len(fl)} ({sum(b[c]['ok'] and not a[c]['ok'] for c in cs)} lost, {sum(a[c]['ok'] and not b[c]['ok'] for c in cs)} gained) | {np.median([b[c]['t'] for c in cs]):.0f}/{np.median([a[c]['t'] for c in cs]):.0f} |")
L.append('\n## A2 per-decision delay (steps of 50 ms = ceil(NPU-encode + head ms / 50)) and Pi compute ms\n\n| group | arm | decisions | delay mean | delay median | delay p95 | share delay=1 | Pi enc+head ms median | p95 |\n|---|---|---|---|---|---|---|---|---|')
for g in ['Robot','Langu','all']:
    for n,D in (('before',b),('after',a)):
        cs=[c for c in cells if g=='all' or D[c]['kind']==g]; dd=np.array([x for c in cs for x in D[c]['dd']]); ms=np.array([p[0]+p[2] for c in cs for p in D[c]['pi']])
        L.append(f"| {g} | {n} | {len(dd)} | {dd.mean():.3f} | {np.median(dd):.0f} | {q(dd,95):.0f} | {(dd==1).mean():.3f} | {np.median(ms):.1f} | {q(ms,95):.1f} |")
L.append('\nPi pieces per decision (ms, median over all decisions): npu_now / npu_prev / head, and client round trip')
for n,D in (('before',b),('after',a)):
    P=np.array([p for c in cells for p in D[c]['pi']]); L.append(f"- {n}: npu_now {np.median(P[:,0]):.1f}, npu_prev {np.median(P[:,1]):.1f}, head {np.median(P[:,2]):.1f}, rtt {np.median(P[:,3]):.1f} (p95 {q(P[:,3],95):.1f})")
L.append('\n## A3 throughput (30 cells, one episode each)\n')
for n,D,d in (('before',b,B),('after',a,Aft)):
    cw=float(open(d+'/chain_wall.txt').read().split()[1]); p=[D[c]['prof']['t_end']-D[c]['prof']['t_proc'] for c in cells if D[c]['prof']]
    L.append(f"- {n}: chain wall {cw:.1f} s for {len(cells)} cells = {cw/len(cells):.1f} s per episode (throughput); "+(f"in-process time per episode mean {np.mean(p):.1f} s (median {np.median(p):.1f}, max {max(p):.1f})" if p else "original runner: no in-process stamps"))
json.dump({n:{c:{k:v for k,v in D[c].items() if k not in ('pi','prof')} for c in cells} for n,D in (('before',b),('after',a))},open(out+'.json','w'))
open(out,'w').write('\n'.join(L)+'\n'); print('\n'.join(L))
