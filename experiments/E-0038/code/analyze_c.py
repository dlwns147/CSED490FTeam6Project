# E-0038 p1 (c): 10 paired cells x {HEF, float} x 2 noise seeds, fixed dispatch clock (--dauto 0 --d 2).
import json,glob,os,numpy as np,collections
O='results/raw/gs09/out'; std=np.array(json.load(open('results/raw/action_stats.json'))['std'],np.float32)
RUNS={'hef_s6201':'cHef','flt_s6201':'cFlt','hef_s6302':'cHef2','flt_s6302':'cFlt2'}; D={}; rows=[]; out=[]
for k,d in RUNS.items():
    for f in sorted(glob.glob(f'{O}/{d}/*.json')):
        j=json.load(open(f)); r=j['rows'][0]; cell=os.path.basename(f)[:-5]; a=np.load(f[:-5]+'.act.npy'); pd=j['prof_dec']; t=[float(x) for x in open(f[:-5]+'.log.t').read().split()]
        srv=[x['srv'][2] for x in pd]; comp=[x['npu_now']+x['npu_prev']+x['head'] for x in pd]
        D[(k,cell)]=dict(ok=bool(r['ok']),t=r['t'],ninf=r['ninf'],acts=a,pi_srv_ms=float(np.sum(srv)),n=len(pd),wall=t[1]-t[0],loop=j['prof'].get('t_loop1',0)-j['prof'].get('t_loop0',0) if 't_loop1' in j['prof'] else None,npu_now=float(np.median([x['npu_now'] for x in pd])),npu_prev=float(np.median([x['npu_prev'] for x in pd])),head=float(np.median([x['head'] for x in pd])),rtt=float(np.median([x['rtt_ms'] for x in pd])),qwait=float(np.median([x['srv'][3] for x in pd])))
cells=sorted({c for (_,c) in D}); fam=lambda c:c.split('_')[0]
out.append('## (c) per arm and seed (10 cells each; fixed dispatch clock d=2, dauto 0)\n| run | success | mean steps | mean decisions | chain wall s (5 clients) / 10 | in-process episode s (mean) | Pi busy s per episode (sum of server totals) | enc-now ms (median) | enc-prev ms | head ms | server queue wait ms (median) |\n|---|---|---|---|---|---|---|---|---|---|---|')
cw={'hef_s6201':'cHef','flt_s6201':'cFlt','hef_s6302':'cHef2','flt_s6302':'cFlt2'}
for k,d in RUNS.items():
    v=[D[(k,c)] for c in cells if (k,c) in D]; w=float(open(f'{O}/{d}/chain_wall.txt').read().split()[1])
    out.append(f"| {k} | {sum(x['ok'] for x in v)}/{len(v)} | {np.mean([x['t'] for x in v]):.1f} | {np.mean([x['n'] for x in v]):.1f} | {w:.1f} / 10 = {w/10:.1f} | {np.mean([x['wall'] for x in v]):.1f} | {np.mean([x['pi_srv_ms'] for x in v])/1e3:.2f} | {np.median([x['npu_now'] for x in v]):.1f} | {np.median([x['npu_prev'] for x in v]):.1f} | {np.median([x['head'] for x in v]):.1f} | {np.median([x['qwait'] for x in v]):.1f} |")
out.append('\n## per cell: success (steps, decisions) in each run\n| cell | hef_s6201 | flt_s6201 | hef_s6302 | flt_s6302 |\n|---|---|---|---|---|')
for c in cells: out.append(f'| {c} | '+' | '.join((lambda x:f"{int(x['ok'])} ({x['t']}, {x['n']})")(D[(k,c)]) for k in RUNS)+' |')
out.append('\n## noise streams: first chunk (decision 0; same reset, same frames in every run) and all common-index chunks; error in action-std units (mean abs over 16x7), median over the 10 cells [max]\n| comparison | what changes | chunk 0 median [max] | chunk 0 any exactly equal? | fraction of cells whose later chunks differ |\n|---|---|---|---|---|')
def cmp(a,b,what):
    e0=[];eq=0;dif=0;n=0
    for c in cells:
        A,B=D[(a,c)]['acts'],D[(b,c)]['acts']; e=np.abs(A[0]-B[0])/std; e0.append(float(e.mean())); eq+=bool(np.array_equal(A[0],B[0])); m=min(len(A),len(B)); dif+=bool(m>1 and not np.array_equal(A[1:m],B[1:m])); n+=1
    out.append(f'| {a} vs {b} | {what} | {np.median(e0):.4f} [{max(e0):.4f}] | {eq}/{n} | {dif}/{n} |')
cmp('hef_s6201','hef_s6302','head noise + client seed (HEF)'); cmp('flt_s6201','flt_s6302','head noise + client seed (float)'); cmp('hef_s6201','flt_s6201','encoder only (same seed)'); cmp('hef_s6302','flt_s6302','encoder only (same seed)'); cmp('hef_s6201','flt_s6302','encoder and seed')
# noise-only change at chunk 0 of one seed: head noise differs by seed in both arms -> chunk-0 difference between seeds of the same arm is noise only (frames identical, same encoder output)
out.append('\n## seed-to-seed outcome change (same arm), and arm-to-arm outcome change (same seed)')
for a,b in [('hef_s6201','hef_s6302'),('flt_s6201','flt_s6302'),('hef_s6201','flt_s6201'),('hef_s6302','flt_s6302')]:
    out.append(f"- {a} vs {b}: outcome differs in {sum(D[(a,c)]['ok']!=D[(b,c)]['ok'] for c in cells)}/10 cells; step count differs in {sum(D[(a,c)]['t']!=D[(b,c)]['t'] for c in cells)}/10")
open('results/c_table.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
