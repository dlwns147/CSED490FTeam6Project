# E-0032 rev 3 recovery planner. python recover_plan.py POOL_DIR OUT_DIR [--W /SSD/dl_imp_vla/work/E-0032] [--gpus 0,1,2,3] [--port0 10950] [--ckpt CK]
# POOL_DIR holds c_t{task}_i{init0}.json/.npz from the collection (job args in json['args']). For every failed student episode: trigger = first gripper close
# (tr col 7 goes <=0 -> >0) after which the target object does not rise > 2 cm (over its z at the close) within the next 40 control steps; takeover step = max(trigger-20, 0).
# Failures without such a close are ineligible (counted). Output: OUT_DIR/fails.json (per failed episode), OUT_DIR/recover.jobs (one replay job per eligible failure:
# seed S+k, init0 I+k, 1 episode == episode k of the collection job (replay keeps the student prefix bit-identical), --takeover s,s), OUT_DIR/recover_table.md.
import json,glob,os,sys,argparse,collections
p=argparse.ArgumentParser(); p.add_argument('pool'); p.add_argument('out'); p.add_argument('--W',default='/SSD/dl_imp_vla/work/E-0032'); p.add_argument('--gpus',default='0,1,2,3'); p.add_argument('--port0',type=int,default=10950)
p.add_argument('--ckpt',default='t2_l10_dagger3bcall.pt'); p.add_argument('--tag',default='rec'); p.add_argument('--mod',type=int,default=1); p.add_argument('--keep',default='0'); p.add_argument('--name',default='recover'); a=p.parse_args()
G=[int(x) for x in a.gpus.split(',')]; os.makedirs(a.out,exist_ok=True)
def trigger(tr,ok_end=False,close_thr=0.0,win=40,rise=0.02):
    # tr rows: [t, objx,objy,objz, eefx,eefy,eefz, grip_cmd, ...]; returns (close_step, kind) of the first no-lift close, or (None, reason)
    g=[r[7]>close_thr for r in tr]; z=[r[3] for r in tr]; n=len(tr); closes=[i for i in range(n) if g[i] and (i==0 or not g[i-1])]
    if not closes: return None,'no_close'
    for c in closes:
        w=z[c+1:c+1+win]
        if not w or max(w)-z[c]<=rise: return c,'nolift_close'
    return None,'all_closes_lift'
rows=[]; ine=collections.Counter(); per=collections.defaultdict(lambda:collections.Counter())
for f in sorted(glob.glob(a.pool+'/c_*.json')):
    d=json.load(open(f)); A=d['args']; 
    if isinstance(A,dict): g=lambda k:A[k]
    else: g=lambda k:getattr(A,k)
    task,S,I=int(g('task')),int(g('seed')),int(g('init0')); name=os.path.basename(f)[:-5]
    for r in d['rows']:
        k=r['ep']; per[task]['episodes']+=1
        if r['ok']: per[task]['ok']+=1; continue
        per[task]['failures']+=1; c,kind=trigger(r['tr'])
        e=dict(file=name,task=task,seed=S,init0=I,ep=k,t=r['t'],trigger=c,kind=kind)
        if c is None: ine[kind]+=1; e['eligible']=False
        else: e['eligible']=True; e['takeover']=max(c-20,0); per[task]['eligible']+=1
        rows.append(e)
json.dump(rows,open(a.out+'/fails.json','w'),indent=0)
base='--policy sp --ckpt %s --suite libero_10 --v 0 --E 8 --d 2 --mode async --nfe 4'%a.ckpt
L=[]; i=0; keep={int(x) for x in a.keep.split(',')}; j=0
for e in rows:
    if not e['eligible']: continue
    i+=1
    if (i-1)%a.mod not in keep: continue
    gg=G[j%len(G)]; port=a.port0+G.index(gg); j+=1
    o=f"{a.W}/new/{a.tag}/r_t{e['task']}_i{e['init0']+e['ep']}_s{e['seed']+e['ep']}"
    L.append(f"{base} --task {e['task']} --eps 1 --seed {e['seed']+e['ep']} --init0 {e['init0']+e['ep']} --dev cuda:{gg} --rec {o}.npz --label_rport {port} --takeover {e['takeover']},{e['takeover']} --trace 1 --out {o}.json")
open(a.out+'/'+a.name+'.jobs','w').write('\n'.join(L)+('\n' if L else ''))
with open(a.out+'/recover_table.md','w') as f:
    f.write('| task | episodes | ok | failures | eligible |\n|--|--|--|--|--|\n')
    for t in sorted(per): c=per[t]; f.write(f"| {t} | {c['episodes']} | {c['ok']} | {c['failures']} | {c['eligible']} |\n")
    f.write(f"\nineligible failures by reason: {dict(ine)}\n")
print(len(rows),'failures;',sum(e['eligible'] for e in rows),'eligible;',dict(ine),';',len(L),'jobs in',a.name)
