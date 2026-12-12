import json,os,math
R='experiments/E-0039/results/smoke/raw'; sc=[('Backg',15,49),('Robot',270,26)]
def L(tag,f):
    d=json.load(open(f'{R}/{tag}/{f}.json')); return d,d['rows'][0]
out=['## per execution (ours = E-0039 runner with DECL logging)','| scene | pair | arm | ok | t | cap | holds | decisions | request ticks 8k | applied = request+2 | first close | grip cmd last | desc (instruction) |','|---|---|---|---|---|---|---|---|---|---|---|---|---|']
X={}
for fam,t,i in sc:
  f=f'{fam}_t{t}_i{i}'
  for p in (1,2):
    for a in ('hef','float'):
      d,r=L(f's_{a}_r{p}',f); dl=r['decl']; X[(f,p,a)]=r
      out.append(f"| {f} | {p} | {a} | {int(r['ok'])} | {r['t']} | {int(r['cap'])} | {r['holds']} | {len(dl)} | {all(x[0]==8*k for k,x in enumerate(dl))} | {all(x[1]==x[0]+2 for x in dl)} | {r['first_close']['t']} | {r['tr'][-1][7]} | {str(d['desc'])[:70]} |")
out+=['','## applied-tick schedule across arms (same scene, pair)','| scene | pair | common decisions | applied ticks identical | request ticks identical | steps hef / float |','|---|---|---|---|---|---|']
for fam,t,i in sc:
  f=f'{fam}_t{t}_i{i}'
  for p in (1,2):
    h,fl=X[(f,p,'hef')]['decl'],X[(f,p,'float')]['decl']; n=min(len(h),len(fl))
    out.append(f"| {f} | {p} | {n} | {[x[1] for x in h[:n]]==[x[1] for x in fl[:n]]} | {[x[0] for x in h[:n]]==[x[0] for x in fl[:n]]} | {X[(f,p,'hef')]['t']} / {X[(f,p,'float')]['t']} |")
out+=['','## reference match: unmodified E-0038 runner (rt_eval_exp31.py, sha256[:16] 3df9335454519569) vs ours, pair 1, same chain scripts, server, seeds','| scene | arm | ref ok / t / acts / holds / first close | ours ok / t / acts / holds / first close | ref implied schedule (decisions = ceil((t-2)/8)) vs ours n decisions | identical |','|---|---|---|---|---|---|']
for fam,t,i in sc:
  f=f'{fam}_t{t}_i{i}'
  for a in ('hef','float'):
    _,rr=L(f'ref_{a}_r1',f); o=X[(f,1,a)]
    rk=(rr['ok'],rr['t'],rr['acts'],rr['holds'],rr['first_close']['t']); ok_=(o['ok'],o['t'],o['acts'],o['holds'],o['first_close']['t'])
    out.append(f"| {f} | {a} | {rk} | {ok_} | {math.ceil((rr['t']-2)/8)} vs {len(o['decl'])} | {rk==ok_} |")
# actions / traces: compare last tr rows and rise
out+=['','## final state ref vs ours (gripper cmd, object positions of lifted bowl)']
for fam,t,i in sc:
  f=f'{fam}_t{t}_i{i}'
  for a in ('hef','float'):
    _,rr=L(f'ref_{a}_r1',f); o=X[(f,1,a)]; out.append(f"- {f} {a}: trace identical = {rr['tr']==o['tr']}; fin_all identical = {rr['fin_all']==o['fin_all']}")
open('experiments/E-0039/results/smoke/analysis.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
